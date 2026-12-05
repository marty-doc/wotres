# -*- coding: utf-8 -*-
"""
Standalone Wavefront MTL material-library worker.
Python 2.7 / 3.x compatible. No GUI, logging, OBJ parser, or editor dependencies.
Unknown directives are retained verbatim and are never guessed.
"""
from __future__ import print_function
import os
import sys
import io
import json
import math
import traceback
import shlex

FORMAT_NAME = "BigWorldMTLLibrary"
FORMAT_VERSION = 1
EXPECTED_EXTENSION = ".mtl"
MAX_MATERIALS = 100000
MAX_LINE_LENGTH = 1024 * 1024

COLOR_KEYS = ("Ka", "Kd", "Ks", "Ke", "Tf")
SCALAR_KEYS = ("Ns", "Ni", "d", "Tr")
MAP_KEYS = ("map_Ka", "map_Kd", "map_Ks", "map_Ke", "map_Ns",
            "map_d", "map_Tr", "map_Bump", "bump", "disp", "decal",
            "norm", "refl")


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


def read_mtl(path):
    if not path or not os.path.isfile(path):
        raise ValueError("MTL input file does not exist")
    if os.path.splitext(path)[1].lower() != EXPECTED_EXTENSION:
        raise ValueError("MTL worker accepts only .mtl files")
    materials, warnings, unsupported = {}, [], []
    current = None
    handle = io.open(path, "r", encoding="utf-8-sig", errors="replace")
    try:
        for line_number, raw in enumerate(handle, 1):
            if len(raw) > MAX_LINE_LENGTH:
                raise ValueError("MTL line %d exceeds the safety limit" % line_number)
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            try:
                parts = shlex.split(line, comments=True, posix=True)
            except Exception as exc:
                raise ValueError("MTL line %d tokenization failed: %s" %
                                 (line_number, exc))
            if not parts:
                continue
            key = parts[0]
            if key == "newmtl":
                if len(parts) < 2:
                    raise ValueError("MTL line %d: newmtl requires a name" % line_number)
                if len(materials) >= MAX_MATERIALS:
                    raise ValueError("MTL exceeds %d materials" % MAX_MATERIALS)
                current = " ".join(parts[1:])
                if current in materials:
                    warnings.append("Duplicate material name '%s' at line %d; later block merged" %
                                    (current, line_number))
                else:
                    materials[current] = {"name": current, "properties": {},
                                          "unsupported_records": []}
                continue
            if current is None:
                warnings.append("Directive before first newmtl at line %d was preserved" %
                                line_number)
                unsupported.append({"line": line_number, "material": None, "text": line})
                continue
            target = materials[current]
            props = target["properties"]
            try:
                if key in COLOR_KEYS:
                    if len(parts) < 4:
                        raise ValueError("%s requires three components" % key)
                    props[key] = [_finite(v, "MTL %s" % key) for v in parts[1:4]]
                    if len(parts) > 4:
                        warnings.append("Extra components on %s at line %d were ignored" %
                                        (key, line_number))
                elif key in SCALAR_KEYS:
                    if len(parts) < 2:
                        raise ValueError("%s requires a numeric value" % key)
                    props[key] = _finite(parts[1], "MTL %s" % key)
                elif key == "illum":
                    if len(parts) < 2:
                        raise ValueError("illum requires an integer")
                    props[key] = int(parts[1])
                elif key in MAP_KEYS:
                    # Keep options and filename tokens intact; interpretation of
                    # vendor-specific map options is intentionally deferred.
                    props[key] = {"tokens": parts[1:], "raw": line}
                elif key in ("sharpness", "Pr", "Pm", "Ps", "Pc", "Pcr",
                             "aniso", "roughness", "metallic"):
                    values = parts[1:]
                    converted = []
                    for value in values:
                        try:
                            converted.append(_finite(value, "MTL %s" % key))
                        except Exception:
                            converted.append(value)
                    props[key] = converted[0] if len(converted) == 1 else converted
                else:
                    record = {"line": line_number, "directive": key, "text": line}
                    target["unsupported_records"].append(record)
                    unsupported.append(dict(record, material=current))
            except Exception as exc:
                raise ValueError("MTL line %d: %s" % (line_number, exc))
    finally:
        handle.close()
    if not materials:
        warnings.append("MTL contains no material definitions")
    return {
        "format": FORMAT_NAME,
        "format_version": FORMAT_VERSION,
        "resource_extension": EXPECTED_EXTENSION,
        "source_name": os.path.basename(path),
        "materials": materials,
        "unsupported_records": unsupported,
        "warnings": warnings
    }


def validate_document(doc):
    if not isinstance(doc, dict) or doc.get("format") != FORMAT_NAME:
        raise ValueError("JSON is not a %s document" % FORMAT_NAME)
    if int(doc.get("format_version", -1)) != FORMAT_VERSION:
        raise ValueError("Unsupported MTL JSON version")
    materials = doc.get("materials", {})
    if not isinstance(materials, dict) or len(materials) > MAX_MATERIALS:
        raise ValueError("Invalid or oversized material dictionary")
    for name, material in materials.items():
        if not _text(name).strip():
            raise ValueError("Material name cannot be empty")
        if not isinstance(material, dict):
            raise ValueError("Material '%s' must be an object" % name)
        props = material.get("properties", {})
        if not isinstance(props, dict):
            raise ValueError("Material '%s' properties must be an object" % name)
        for key in COLOR_KEYS:
            if key in props:
                values = props[key]
                if not isinstance(values, (list, tuple)) or len(values) != 3:
                    raise ValueError("%s in '%s' must have three components" % (key, name))
                for value in values:
                    _finite(value, "MTL %s" % key)
        for key in SCALAR_KEYS:
            if key in props:
                _finite(props[key], "MTL %s" % key)
        if "illum" in props:
            int(props["illum"])
        for key in MAP_KEYS:
            if key in props and not isinstance(props[key], (dict, list, tuple, str)):
                raise ValueError("%s in '%s' has an invalid representation" % (key, name))
    return {"valid": True, "material_count": len(materials),
            "unsupported_record_count": len(doc.get("unsupported_records", []))}


def _quote(value):
    value = _text(value)
    if not value:
        return '""'
    if any(ch.isspace() for ch in value) or "#" in value:
        return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'
    return value


def write_mtl(doc, path):
    validate_document(doc)
    if not path:
        raise ValueError("MTL output path was not supplied")
    if os.path.splitext(path)[1].lower() != EXPECTED_EXTENSION:
        path += EXPECTED_EXTENSION
    folder = os.path.dirname(os.path.abspath(path))
    if not os.path.isdir(folder):
        os.makedirs(folder)
    handle = io.open(path, "w", encoding="utf-8", newline="\n")
    try:
        handle.write(u"# Wavefront MTL exported by BigWorld Model Editor\n")
        for name, material in doc.get("materials", {}).items():
            handle.write(u"newmtl %s\n" % _quote(name))
            props = material.get("properties", {})
            for key in COLOR_KEYS:
                if key in props:
                    vals = tuple(float(v) for v in props[key])
                    handle.write(u"%s %.9g %.9g %.9g\n" % ((key,) + vals))
            for key in SCALAR_KEYS:
                if key in props:
                    handle.write(u"%s %.9g\n" % (key, float(props[key])))
            if "illum" in props:
                handle.write(u"illum %d\n" % int(props["illum"]))
            for key in MAP_KEYS:
                if key in props:
                    value = props[key]
                    if isinstance(value, dict):
                        tokens = value.get("tokens", [])
                        # A parsed original line is preferred for fidelity.
                        raw = value.get("raw")
                        if raw:
                            handle.write(_text(raw) + u"\n")
                        else:
                            handle.write(u"%s %s\n" % (key, u" ".join(
                                _quote(token) for token in tokens)))
                    else:
                        tokens = value if isinstance(value, (list, tuple)) else [value]
                        handle.write(u"%s %s\n" % (key, u" ".join(
                            _quote(token) for token in tokens)))
            for key, value in props.items():
                if key in COLOR_KEYS + SCALAR_KEYS + MAP_KEYS + ("illum",):
                    continue
                vals = value if isinstance(value, (list, tuple)) else [value]
                handle.write(u"%s %s\n" % (key, u" ".join(_quote(v) for v in vals)))
            for record in material.get("unsupported_records", []):
                handle.write(_text(record.get("text", "")) + u"\n")
            handle.write(u"\n")
        for record in doc.get("unsupported_records", []):
            if record.get("material") is None:
                handle.write(_text(record.get("text", "")) + u"\n")
    finally:
        handle.close()
    return path


def _load_document(path):
    if os.path.splitext(path)[1].lower() == ".json":
        with io.open(path, "r", encoding="utf-8") as handle:
            return json.load(handle)
    return read_mtl(path)


def run_worker(request):
    operation = str(request.get("operation", "analyze")).lower()
    source = request.get("input_path") or request.get("source_path")
    output = request.get("output_path") or request.get("destination_path")
    result = {"status": "error", "operation": operation, "source_path": source,
              "result_path": None, "error_code": None, "message": "",
              "warnings": [], "details": {}}
    try:
        if operation in ("decode", "import"):
            doc = read_mtl(source)
            if output:
                folder = os.path.dirname(os.path.abspath(output))
                if not os.path.isdir(folder):
                    os.makedirs(folder)
                with io.open(output, "w", encoding="utf-8") as handle:
                    json.dump(doc, handle, ensure_ascii=True, indent=2, sort_keys=True)
                result["result_path"] = output
            result.update(status="success", error_code="OK",
                          message="MTL decoded to typed JSON",
                          warnings=doc.get("warnings", []),
                          details=validate_document(doc))
        elif operation in ("encode", "export"):
            if not source:
                raise ValueError("MTL JSON input path was not supplied")
            doc = _load_document(source)
            result["result_path"] = write_mtl(doc, output)
            result.update(status="success", error_code="OK",
                          message="MTL library written",
                          warnings=doc.get("warnings", []),
                          details=validate_document(doc))
        elif operation in ("check", "validate", "analyze", "roundtrip"):
            doc = _load_document(source)
            stats = validate_document(doc)
            if operation == "roundtrip":
                if not output:
                    raise ValueError("Round-trip output path was not supplied")
                written = write_mtl(doc, output)
                reread = read_mtl(written)
                reread_stats = validate_document(reread)
                same = True
                for material_name, material in doc.get("materials", {}).items():
                    other = reread.get("materials", {}).get(material_name)
                    if other is None:
                        same = False
                        break
                    if material.get("properties", {}) != other.get("properties", {}):
                        same = False
                        break
                    original_records = [(r.get("directive"), r.get("text"))
                                        for r in material.get("unsupported_records", [])]
                    output_records = [(r.get("directive"), r.get("text"))
                                      for r in other.get("unsupported_records", [])]
                    if original_records != output_records:
                        same = False
                        break
                if set(doc.get("materials", {}).keys()) != set(reread.get("materials", {}).keys()):
                    same = False
                result["result_path"] = written
                result.update(status="success", error_code="OK",
                              message="MTL semantic round-trip completed" if same else
                                      "MTL round-trip changed supported material data",
                              warnings=doc.get("warnings", []),
                              details=dict(stats, semantic_equal=same,
                                           reread_material_count=reread_stats["material_count"]))
            else:
                result.update(status="success", error_code="OK",
                              message="MTL analysis completed" if operation == "analyze"
                                      else "MTL validation passed",
                              warnings=doc.get("warnings", []), details=stats)
        else:
            raise ValueError("Unsupported MTL operation: %s" % operation)
    except Exception as exc:
        result.update(status="error", error_code="MTL_WORKER_ERROR",
                      message=_text(exc), details={"traceback": traceback.format_exc()})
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
    result = run_worker({"operation": argv[0], "input_path": argv[1],
                         "output_path": argv[2] if len(argv) > 2 else None})
    print(json.dumps(result, ensure_ascii=True, indent=2))
    return 0 if result.get("status") == "success" else 2


if __name__ == "__main__":
    sys.exit(main())
