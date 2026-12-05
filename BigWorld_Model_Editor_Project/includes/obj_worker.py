# -*- coding: utf-8 -*-
"""
Wavefront OBJ reader/writer worker.
All OBJ parsing, validation, analysis and file writing live here.
Compatible with Python 2.7 and Python 3.x; no GUI or logging dependencies.

Typed interchange format: BigWorldOBJScene JSON. It stores polygon mesh data,
UVs, explicit normals, face assignments and MTL properties independently from
the editor's GUI Mesh class.
"""
from __future__ import print_function
import os
import sys
import io
import json
import math
import tempfile
import traceback
import shutil
import shlex

FORMAT_NAME = "BigWorldOBJScene"
FORMAT_VERSION = 1
EXPECTED_EXTENSION = ".obj"
MAX_VERTICES = 250000
MAX_FACES = 500000
MAX_UVS = 500000
MAX_NORMALS = 500000
MAX_FACE_CORNERS = 4096
MAX_LINE_LENGTH = 1024 * 1024


def _text(value):
    try:
        if isinstance(value, bytes):
            return value.decode("utf-8", "replace")
    except Exception:
        pass
    try:
        return unicode(value)
    except NameError:
        return str(value)


def _finite(value, label):
    number = float(value)
    if math.isnan(number) or math.isinf(number):
        raise ValueError("%s contains NaN or Infinity" % label)
    return number


def _obj_index(token, count, label):
    index = int(token)
    if index == 0:
        raise ValueError("OBJ %s index cannot be zero" % label)
    if index < 0:
        index = count + index
    else:
        index -= 1
    if index < 0 or index >= count:
        raise ValueError("OBJ %s index out of range: %s" % (label, token))
    return index


def _cross2(a, b, c):
    return ((b[0] - a[0]) * (c[1] - a[1]) -
            (b[1] - a[1]) * (c[0] - a[0]))


def _triangulate(points):
    """Ear-clipping triangulation for simple planar polygons."""
    count = len(points)
    if count < 3:
        raise ValueError("OBJ face has fewer than three corners")
    if count == 3:
        return [(0, 1, 2)]
    normal = [0.0, 0.0, 0.0]
    for i in range(count):
        p, q = points[i], points[(i + 1) % count]
        normal[0] += (p[1] - q[1]) * (p[2] + q[2])
        normal[1] += (p[2] - q[2]) * (p[0] + q[0])
        normal[2] += (p[0] - q[0]) * (p[1] + q[1])
    axis = max(range(3), key=lambda item: abs(normal[item]))
    projected = [tuple(p[k] for k in range(3) if k != axis) for p in points]
    area = 0.0
    for i in range(count):
        x1, y1 = projected[i]
        x2, y2 = projected[(i + 1) % count]
        area += x1 * y2 - x2 * y1
    if abs(area) < 1e-12:
        raise ValueError("OBJ polygon is degenerate and cannot be triangulated")
    orient = 1.0 if area > 0 else -1.0

    def inside(point, a, b, c):
        return (orient * _cross2(a, b, point) >= -1e-10 and
                orient * _cross2(b, c, point) >= -1e-10 and
                orient * _cross2(c, a, point) >= -1e-10)

    remaining = list(range(count))
    triangles = []
    guard = 0
    while len(remaining) > 3 and guard < count * count:
        guard += 1
        found = False
        for j in range(len(remaining)):
            ia = remaining[j - 1]
            ib = remaining[j]
            ic = remaining[(j + 1) % len(remaining)]
            a, b, c = projected[ia], projected[ib], projected[ic]
            if orient * _cross2(a, b, c) <= 1e-12:
                continue
            blocked = False
            for candidate in remaining:
                if candidate not in (ia, ib, ic) and inside(
                        projected[candidate], a, b, c):
                    blocked = True
                    break
            if blocked:
                continue
            triangles.append((ia, ib, ic))
            del remaining[j]
            found = True
            break
        if not found:
            raise ValueError("OBJ polygon is self-intersecting or too degenerate")
    if len(remaining) == 3:
        triangles.append(tuple(remaining))
    if len(triangles) != count - 2:
        raise ValueError("OBJ polygon triangulation did not complete")
    return triangles


def _read_mtl(path, warnings):
    materials = {}
    if not os.path.isfile(path):
        warnings.append("Referenced MTL file was not found: %s" % path)
        return materials
    current = None
    handle = io.open(path, "r", encoding="utf-8", errors="replace")
    try:
        for raw in handle:
            parts = shlex.split(raw, comments=True, posix=True)
            if not parts or parts[0].startswith("#"):
                continue
            key = parts[0]
            if key == "newmtl" and len(parts) > 1:
                current = " ".join(parts[1:])
                materials[current] = {}
            elif current is not None and key in ("Ka", "Kd", "Ks") and len(parts) >= 4:
                materials[current][key] = tuple(
                    _finite(v, "MTL %s" % key) for v in parts[1:4])
            elif current is not None and key in ("Ns", "d", "Tr") and len(parts) > 1:
                materials[current][key] = _finite(parts[1], "MTL %s" % key)
            elif current is not None and key == "map_Kd" and len(parts) > 1:
                texture = " ".join(parts[1:])
                if not os.path.isabs(texture):
                    texture = os.path.normpath(os.path.join(
                        os.path.dirname(os.path.abspath(path)), texture))
                materials[current][key] = texture
    finally:
        handle.close()
    return materials


def read_obj(path):
    """Parse polygonal Wavefront OBJ and return a typed scene document."""
    if not path or not os.path.isfile(path):
        raise ValueError("OBJ input file does not exist")
    if os.path.splitext(path)[1].lower() != EXPECTED_EXTENSION:
        raise ValueError("OBJ worker accepts only .obj files")
    vertices, uvs, normals, faces = [], [], [], []
    face_uvs, face_normal_indices = [], []
    face_materials, face_groups, face_smoothing = [], [], []
    material_libraries, warnings, unsupported = [], [], []
    object_name = os.path.splitext(os.path.basename(path))[0]
    current_group = None
    current_material = None
    current_smoothing = None

    handle = io.open(path, "r", encoding="utf-8-sig", errors="replace")
    try:
        for line_number, raw in enumerate(handle, 1):
            if len(raw) > MAX_LINE_LENGTH:
                raise ValueError("OBJ line %d exceeds the safety limit" % line_number)
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = shlex.split(line, comments=True, posix=True)
            if not parts:
                continue
            key = parts[0]
            try:
                if key == "v":
                    if len(parts) < 4:
                        raise ValueError("vertex requires at least three coordinates")
                    if len(vertices) >= MAX_VERTICES:
                        raise ValueError("OBJ exceeds %d vertices" % MAX_VERTICES)
                    xyz = [_finite(v, "OBJ vertex") for v in parts[1:4]]
                    if len(parts) > 4:
                        weight = _finite(parts[4], "OBJ vertex weight")
                        if abs(weight) < 1e-20:
                            raise ValueError("OBJ homogeneous vertex weight cannot be zero")
                        xyz = [value / weight for value in xyz]
                    vertices.append(tuple(xyz))
                elif key == "vt":
                    if len(parts) < 2:
                        raise ValueError("texture coordinate requires at least one value")
                    if len(uvs) >= MAX_UVS:
                        raise ValueError("OBJ exceeds %d texture coordinates" % MAX_UVS)
                    u = _finite(parts[1], "OBJ texture coordinate")
                    v = _finite(parts[2], "OBJ texture coordinate") if len(parts) > 2 else 0.0
                    uvs.append((u, v))
                elif key == "vn":
                    if len(parts) < 4:
                        raise ValueError("normal requires three coordinates")
                    if len(normals) >= MAX_NORMALS:
                        raise ValueError("OBJ exceeds %d normals" % MAX_NORMALS)
                    normals.append(tuple(_finite(v, "OBJ normal") for v in parts[1:4]))
                elif key == "o":
                    object_name = " ".join(parts[1:]) if len(parts) > 1 else "Object"
                elif key == "g":
                    current_group = " ".join(parts[1:]) if len(parts) > 1 else None
                elif key == "s":
                    current_smoothing = None if len(parts) < 2 or parts[1].lower() in ("off", "0") else parts[1]
                elif key == "mtllib":
                    material_libraries.extend(parts[1:])
                elif key == "usemtl":
                    current_material = " ".join(parts[1:]) if len(parts) > 1 else None
                elif key == "f":
                    tokens = parts[1:]
                    if len(tokens) < 3:
                        raise ValueError("face requires at least three corners")
                    if len(tokens) > MAX_FACE_CORNERS:
                        raise ValueError("face exceeds %d corners" % MAX_FACE_CORNERS)
                    corners = []
                    for token in tokens:
                        fields = token.split("/")
                        if len(fields) > 3 or not fields[0]:
                            raise ValueError("invalid face corner: %s" % token)
                        vi = _obj_index(fields[0], len(vertices), "vertex")
                        ti = (_obj_index(fields[1], len(uvs), "texture")
                              if len(fields) > 1 and fields[1] else None)
                        ni = (_obj_index(fields[2], len(normals), "normal")
                              if len(fields) > 2 and fields[2] else None)
                        corners.append((vi, ti, ni))
                    triangles = _triangulate([vertices[c[0]] for c in corners])
                    for tri in triangles:
                        if len(faces) >= MAX_FACES:
                            raise ValueError("OBJ exceeds %d triangles" % MAX_FACES)
                        selected = [corners[i] for i in tri]
                        faces.append(tuple(c[0] for c in selected))
                        face_uvs.append(tuple(c[1] for c in selected))
                        face_normal_indices.append(tuple(c[2] for c in selected))
                        face_materials.append(current_material)
                        face_groups.append(current_group or object_name)
                        face_smoothing.append(current_smoothing)
                elif key in ("l", "p", "curv", "curv2", "surf", "parm",
                             "trim", "hole", "scrv", "sp", "end", "con"):
                    unsupported.append({"line": line_number, "directive": key,
                                         "text": line})
                else:
                    # Preserve a record of directives outside the polygon-mesh subset.
                    unsupported.append({"line": line_number, "directive": key,
                                         "text": line})
            except Exception as exc:
                raise ValueError("OBJ line %d: %s" % (line_number, exc))
    finally:
        handle.close()

    directory = os.path.dirname(os.path.abspath(path))
    materials = {}
    for library in material_libraries:
        library_path = library
        if not os.path.isabs(library_path):
            library_path = os.path.join(directory, library_path)
        materials.update(_read_mtl(library_path, warnings))

    if not vertices:
        raise ValueError("OBJ file contains no vertices")
    if not faces:
        warnings.append("OBJ contains vertices but no polygon faces")
    if unsupported:
        warnings.append("%d non-mesh or unsupported OBJ records were not interpreted" %
                        len(unsupported))

    return {
        "format": FORMAT_NAME,
        "format_version": FORMAT_VERSION,
        "resource_extension": EXPECTED_EXTENSION,
        "name": object_name,
        "vertices": vertices,
        "uvs": uvs,
        "normals": normals,
        "faces": faces,
        "face_uvs": face_uvs,
        "face_normal_indices": face_normal_indices,
        "face_materials": face_materials,
        "face_groups": face_groups,
        "face_smoothing": face_smoothing,
        "materials": materials,
        "material_libraries": material_libraries,
        "unsupported_records": unsupported,
        "warnings": warnings
    }


def validate_document(doc):
    if doc.get("format") != FORMAT_NAME:
        raise ValueError("JSON is not a %s document" % FORMAT_NAME)
    if int(doc.get("format_version", -1)) != FORMAT_VERSION:
        raise ValueError("Unsupported OBJ scene JSON version")
    if doc.get("resource_extension") not in (None, EXPECTED_EXTENSION):
        raise ValueError("Typed JSON belongs to another resource type")
    vertices = doc.get("vertices", [])
    faces = doc.get("faces", [])
    if not isinstance(vertices, list) or len(vertices) > MAX_VERTICES:
        raise ValueError("Invalid or oversized vertex array")
    if not isinstance(faces, list) or len(faces) > MAX_FACES:
        raise ValueError("Invalid or oversized face array")
    for i, vertex in enumerate(vertices):
        if len(vertex) < 3:
            raise ValueError("Vertex %d does not contain three coordinates" % i)
        for value in vertex[:3]:
            _finite(value, "vertex %d" % i)
    uvs = doc.get("uvs", [])
    normals = doc.get("normals", [])
    if len(uvs) > MAX_UVS or len(normals) > MAX_NORMALS:
        raise ValueError("UV or normal array exceeds safety limit")
    for i, face in enumerate(faces):
        if len(face) != 3:
            raise ValueError("Face %d is not a triangle" % i)
        for index in face:
            if int(index) < 0 or int(index) >= len(vertices):
                raise ValueError("Face %d contains an invalid vertex index" % i)
    for key, count in (("face_uvs", len(uvs)),
                       ("face_normal_indices", len(normals))):
        for i, face in enumerate(doc.get(key, [])):
            for index in face:
                if index is not None and (int(index) < 0 or int(index) >= count):
                    raise ValueError("%s[%d] contains an invalid index" % (key, i))
    return {
        "valid": True,
        "vertex_count": len(vertices),
        "triangle_count": len(faces),
        "uv_count": len(uvs),
        "normal_count": len(normals),
        "material_count": len(doc.get("materials", {})),
        "group_count": len(set(x for x in doc.get("face_groups", []) if x)),
        "unsupported_record_count": len(doc.get("unsupported_records", []))
    }


def _write_mtl(path, doc):
    materials = doc.get("materials", {}) or {}
    face_materials = doc.get("face_materials", [])
    names = list(materials.keys())
    for name in face_materials:
        if name and name not in names:
            names.append(name)
    if not names:
        return None
    handle = io.open(path, "w", encoding="utf-8", newline="\n")
    try:
        for name in names:
            props = materials.get(name, {}) or {}
            handle.write(u"newmtl %s\n" % _text(name))
            for key in ("Ka", "Kd", "Ks"):
                if key in props:
                    values = tuple(float(v) for v in props[key][:3])
                    if len(values) == 3:
                        handle.write(u"%s %.6f %.6f %.6f\n" % ((key,) + values))
            for key in ("Ns", "d", "Tr"):
                if key in props:
                    handle.write(u"%s %.6f\n" % (key, float(props[key])))
            if "map_Kd" in props:
                texture = _text(props["map_Kd"])
                if os.path.isabs(texture):
                    texture = os.path.relpath(texture, os.path.dirname(os.path.abspath(path)))
                texture_value = texture.replace("\\", "/")
                if any(character.isspace() for character in texture_value):
                    texture_value = u'"' + texture_value + u'"'
                handle.write(u"map_Kd %s\n" % texture_value)
            handle.write(u"\n")
    finally:
        handle.close()
    return path


def write_obj(doc, path):
    """Write OBJ and its optional MTL sidecar from a validated scene document."""
    validate_document(doc)
    if not path:
        raise ValueError("OBJ output path was not supplied")
    if os.path.splitext(path)[1].lower() != EXPECTED_EXTENSION:
        path += EXPECTED_EXTENSION
    folder = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(folder):
        os.makedirs(folder)
    base = os.path.splitext(path)[0]
    mtl_path = base + ".mtl"
    mtl_name = os.path.basename(mtl_path)
    materials = doc.get("materials", {}) or {}
    has_materials = bool(materials or any(doc.get("face_materials", [])))
    handle = io.open(path, "w", encoding="utf-8", newline="\n")
    try:
        handle.write(u"# Wavefront OBJ exported by BigWorld Model Editor\n")
        if has_materials:
            handle.write(u"mtllib \"%s\"\n" % mtl_name.replace(u"\"", u"\\\""))
        name = _text(doc.get("name") or "Mesh")
        handle.write(u"o %s\n" % name)
        for vertex in doc.get("vertices", []):
            handle.write(u"v %.9f %.9f %.9f\n" %
                         tuple(float(v) for v in vertex[:3]))
        for uv in doc.get("uvs", []):
            handle.write(u"vt %.9f %.9f\n" %
                         (float(uv[0]), float(uv[1])))
        normals = doc.get("normals", [])
        if not normals:
            normals = []
            vertices = doc.get("vertices", [])
            for face in doc.get("faces", []):
                a, b, c = [vertices[int(index)] for index in face]
                ab = (b[0]-a[0], b[1]-a[1], b[2]-a[2])
                ac = (c[0]-a[0], c[1]-a[1], c[2]-a[2])
                n = (ab[1]*ac[2]-ab[2]*ac[1],
                     ab[2]*ac[0]-ab[0]*ac[2],
                     ab[0]*ac[1]-ab[1]*ac[0])
                length = math.sqrt(sum(value*value for value in n))
                normals.append(tuple(value/length for value in n)
                               if length > 1e-12 else (0.0, 1.0, 0.0))
        for normal in normals:
            handle.write(u"vn %.9f %.9f %.9f\n" %
                         tuple(float(v) for v in normal[:3]))

        current_group = None
        current_material = None
        current_smoothing = object()
        uv_faces = doc.get("face_uvs", [])
        normal_faces = doc.get("face_normal_indices", [])
        face_materials = doc.get("face_materials", [])
        face_groups = doc.get("face_groups", [])
        smoothing = doc.get("face_smoothing", [])
        for face_index, face in enumerate(doc.get("faces", [])):
            group = face_groups[face_index] if face_index < len(face_groups) else None
            if group != current_group:
                handle.write(u"g %s\n" % (_text(group) if group else "default"))
                current_group = group
            smooth = smoothing[face_index] if face_index < len(smoothing) else None
            if smooth != current_smoothing:
                handle.write(u"s %s\n" % (_text(smooth) if smooth else "off"))
                current_smoothing = smooth
            material = face_materials[face_index] if face_index < len(face_materials) else None
            if material != current_material:
                if material:
                    handle.write(u"usemtl %s\n" % _text(material))
                current_material = material
            uv_face = uv_faces[face_index] if face_index < len(uv_faces) else (None, None, None)
            normal_face = normal_faces[face_index] if face_index < len(normal_faces) else (None, None, None)
            if not normal_face or all(value is None for value in normal_face):
                if len(normals) == len(doc.get("faces", [])):
                    normal_face = (face_index, face_index, face_index)
            corners = []
            for corner in range(3):
                vi = int(face[corner]) + 1
                ti = (int(uv_face[corner]) + 1
                      if corner < len(uv_face) and uv_face[corner] is not None else None)
                ni = (int(normal_face[corner]) + 1
                      if corner < len(normal_face) and normal_face[corner] is not None else None)
                if ti is not None and ni is not None:
                    corners.append(u"%d/%d/%d" % (vi, ti, ni))
                elif ti is not None:
                    corners.append(u"%d/%d" % (vi, ti))
                elif ni is not None:
                    corners.append(u"%d//%d" % (vi, ni))
                else:
                    corners.append(u"%d" % vi)
            handle.write(u"f %s\\n" % u" ".join(corners))
        # Keep unsupported OBJ directives in the interchange document and
        # write them back unchanged; vertex and attribute indices stay stable.
        for record in doc.get("unsupported_records", []):
            raw_record = record.get("text", "") if isinstance(record, dict) else record
            if raw_record:
                handle.write(_text(raw_record).rstrip(u"\\r\\n") + u"\\n")
    finally:
        handle.close()

    texture_warnings = []
    if has_materials:
        export_doc = dict(doc)
        export_materials = {}
        texture_dir = os.path.join(folder, "textures")
        for material_name, properties in (doc.get("materials", {}) or {}).items():
            props = dict(properties or {})
            texture = props.get("map_Kd")
            if texture:
                texture = _text(texture)
                texture_source = texture
                if not os.path.isabs(texture_source):
                    texture_source = os.path.normpath(os.path.join(folder, texture_source))
                if os.path.isfile(texture_source):
                    if not os.path.isdir(texture_dir):
                        os.makedirs(texture_dir)
                    texture_name = os.path.basename(texture_source)
                    texture_target = os.path.join(texture_dir, texture_name)
                    if os.path.abspath(texture_source) != os.path.abspath(texture_target):
                        shutil.copy2(texture_source, texture_target)
                    props["map_Kd"] = "textures/" + texture_name
                else:
                    texture_warnings.append("Diffuse texture was not found and was not copied: %s" % texture)
            export_materials[material_name] = props
        export_doc["materials"] = export_materials
        _write_mtl(mtl_path, export_doc)
    return {"obj_path": path, "mtl_path": mtl_path if has_materials else None,
            "warnings": texture_warnings}


def _load_document(path):
    handle = io.open(path, "r", encoding="utf-8")
    try:
        return json.load(handle)
    finally:
        handle.close()


def _save_document(path, doc):
    folder = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(folder):
        os.makedirs(folder)
    handle = io.open(path, "w", encoding="utf-8", newline="\n")
    try:
        json.dump(doc, handle, ensure_ascii=True, indent=2, sort_keys=True)
        handle.write(u"\n")
    finally:
        handle.close()


def run_worker(request):
    operation = _text(request.get("operation", "")).lower()
    source = request.get("input_path") or request.get("source_path")
    destination = request.get("output_path") or request.get("destination_path")
    result = {
        "status": "error", "operation": operation, "input_path": source,
        "output_path": destination, "code": "OBJ_WORKER_ERROR",
        "message": "", "warnings": [], "details": {}
    }
    try:
        aliases = {"read": "decode", "import": "decode",
                   "write": "encode", "export": "encode",
                   "validate": "check"}
        operation = aliases.get(operation, operation)
        if operation not in ("decode", "encode", "check", "analyze", "roundtrip"):
            raise ValueError("Unsupported OBJ operation: %s" % operation)
        if not source or not os.path.isfile(source):
            raise ValueError("Input file does not exist")
        source_ext = os.path.splitext(source)[1].lower()
        if operation == "encode":
            if source_ext != ".json":
                raise ValueError("OBJ encode requires a typed scene JSON input")
            doc = _load_document(source)
            validate_document(doc)
            if not destination:
                destination = os.path.splitext(source)[0] + "_export.obj"
            paths = write_obj(doc, destination)
            stats = validate_document(doc)
            result.update({"status": "success", "code": "OK",
                           "message": "OBJ export completed",
                           "output_path": paths["obj_path"],
                           "warnings": paths.get("warnings", []),
                           "details": dict(stats, mtl_path=paths["mtl_path"])})
        else:
            if source_ext == ".obj":
                doc = read_obj(source)
            elif source_ext == ".json":
                doc = _load_document(source)
                validate_document(doc)
            else:
                raise ValueError("OBJ worker accepts .obj or BigWorldOBJScene .json input")
            stats = validate_document(doc)
            warnings = list(doc.get("warnings", []))
            if operation == "decode":
                if source_ext != ".obj":
                    raise ValueError("Decode expects a .obj source file")
                if not destination:
                    destination = source + ".json"
                if os.path.abspath(destination) == os.path.abspath(source):
                    raise ValueError("Output JSON must not overwrite the OBJ source")
                _save_document(destination, doc)
                result.update({"status": "success", "code": "OK",
                               "message": "OBJ imported into typed scene JSON",
                               "output_path": destination,
                               "details": dict(stats, json_path=destination)})
            elif operation == "roundtrip":
                if source_ext != ".obj":
                    raise ValueError("Round-trip expects a .obj source file")
                if not destination:
                    destination = os.path.splitext(source)[0] + ".roundtrip.obj"
                if os.path.abspath(destination) == os.path.abspath(source):
                    raise ValueError("Round-trip output must not overwrite source OBJ")
                paths = write_obj(doc, destination)
                again = read_obj(paths["obj_path"])
                same = (doc.get("vertices") == again.get("vertices") and
                        doc.get("faces") == again.get("faces") and
                        doc.get("uvs") == again.get("uvs") and
                        doc.get("face_uvs") == again.get("face_uvs") and
                        doc.get("face_materials") == again.get("face_materials"))
                result.update({"status": "success" if same else "error",
                               "code": "OK" if same else "ROUNDTRIP_MISMATCH",
                               "message": "OBJ semantic round-trip completed" if same else "OBJ round-trip changed supported scene data",
                               "output_path": paths["obj_path"],
                               "warnings": warnings + paths.get("warnings", []),
                               "details": dict(stats, semantic_equal=same,
                                               mtl_path=paths["mtl_path"])})
            else:
                result.update({"status": "success", "code": "OK",
                               "message": "OBJ analysis completed" if operation == "analyze" else "OBJ validation passed",
                               "warnings": warnings, "details": stats})
        result["warnings"] = result.get("warnings") or []
    except Exception as exc:
        result.update({"status": "error", "code": "OBJ_WORKER_ERROR",
                       "message": _text(exc),
                       "details": {"traceback": traceback.format_exc()}})
    return result


def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv == ["--stdio"]:
        try:
            request = json.loads(sys.stdin.read() or "{}")
        except Exception:
            request = {"operation": "invalid"}
        result = run_worker(request)
        sys.stdout.write(json.dumps(result, ensure_ascii=True) + "\n")
        return 0 if result.get("status") == "success" else 2
    if len(argv) < 2:
        print("Usage: %s decode|encode|check|analyze|roundtrip INPUT [OUTPUT]" %
              os.path.basename(__file__))
        return 1
    result = run_worker({
        "operation": argv[0], "input_path": argv[1],
        "output_path": argv[2] if len(argv) > 2 else None
    })
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if result.get("status") == "success" else 2


if __name__ == "__main__":
    sys.exit(main())
