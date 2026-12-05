# -*- coding: utf-8 -*-
from __future__ import print_function

import os
import io
import sys
import logging
import math
import struct
import shutil
import traceback
import json
import time
import xml.dom.minidom

try:
    import Tkinter as tk
    import tkFileDialog as filedialog
    import tkMessageBox as messagebox
    import tkColorChooser as colorchooser
    import ttk
    import tkFont
except ImportError:
    import tkinter as tk
    from tkinter import filedialog, messagebox, colorchooser, ttk
    from tkinter import font as tkFont

try:
    from OpenGL.GL import *
    from OpenGL.GLU import *
    from pyopengltk import OpenGLFrame
    OPENGL_AVAILABLE = True
except Exception:
    OPENGL_AVAILABLE = False
    OpenGLFrame = object


try:
    text_type = unicode
except NameError:
    text_type = str


def obj_unicode(value):
    if isinstance(value, text_type):
        return value
    if sys.version_info[0] < 3 and isinstance(value, str):
        try:
            return value.decode("utf-8")
        except Exception:
            try:
                return value.decode("cp1251")
            except Exception:
                return value.decode("latin-1")
    return text_type(value)


APP_TITLE = "BigWorld Model Editor"


# ============================================================
# Logging and exception handling
# ============================================================

LOGGER = logging.getLogger("BigWorldModelEditor")


class UTF8FileHandler(logging.FileHandler):
    # В Python 2 стандартный FileHandler может пытаться записывать UTF-8
    # как ASCII. Открываем файл в бинарном режиме и кодируем строку сами.
    def __init__(self, filename):
        logging.FileHandler.__init__(self, filename, mode="ab")

    def emit(self, record):
        try:
            message = self.format(record)
            if not isinstance(message, text_type):
                try:
                    message = message.decode("utf-8")
                except Exception:
                    message = message.decode("cp1251", "replace")
            data = message.encode("utf-8") + b"\n"
            self.stream.write(data)
            self.flush()
        except Exception:
            self.handleError(record)


def setup_logging(temp_dir):
    # Журнал дополняется при каждом запуске; существующая папка TEMP не очищается.
    log_path = os.path.join(temp_dir, "editor.log")
    LOGGER.setLevel(logging.DEBUG)
    LOGGER.propagate = False

    # Keep exactly one UTF-8 handler for this log file.
    # Replace an older standard FileHandler, which can fail on Python 2.7
    # when a log message contains non-ASCII characters.
    for existing_handler in list(LOGGER.handlers):
        if getattr(existing_handler, "baseFilename", None) == os.path.abspath(log_path):
            if isinstance(existing_handler, UTF8FileHandler):
                break
            LOGGER.removeHandler(existing_handler)
            try:
                existing_handler.close()
            except Exception:
                pass
    else:
        existing_handler = None

    if not isinstance(existing_handler, UTF8FileHandler):
        handler = UTF8FileHandler(log_path)
        handler.setLevel(logging.DEBUG)
        formatter = logging.Formatter(
            "%(asctime)s [%(levelname)s] %(message)s",
            "%Y-%m-%d %H:%M:%S"
        )
        handler.setFormatter(formatter)
        LOGGER.addHandler(handler)

    # Перехватываем необработанные ошибки основного потока Python.
    sys.excepthook = log_uncaught_exception

    # В Python 3.8+ отдельно перехватываем необработанные ошибки потоков.
    try:
        import threading
        if hasattr(threading, "excepthook"):
            threading.excepthook = log_thread_exception
    except Exception:
        LOGGER.exception("Failed to install the thread exception handler")

    LOGGER.info("=" * 72)
    LOGGER.info("Starting %s", APP_TITLE)
    LOGGER.info("Python: %s", sys.version.replace("\n", " "))
    LOGGER.info("Log file: %s", log_path)
    return log_path


def log_uncaught_exception(exc_type, exc_value, exc_traceback):
    # Сохраняем полный traceback любой необработанной ошибки.
    LOGGER.critical(
        "Unhandled Python exception",
        exc_info=(exc_type, exc_value, exc_traceback)
    )


def log_thread_exception(args):
    LOGGER.critical(
        "Unhandled exception in thread %s",
        getattr(args.thread, "name", "unknown"),
        exc_info=(args.exc_type, args.exc_value, args.exc_traceback)
    )


def log_tk_callback_exception(exc_type, exc_value, exc_traceback):
    # Tkinter передаёт сюда исключения из команд кнопок и событий интерфейса.
    LOGGER.error(
        "Tkinter event handler error",
        exc_info=(exc_type, exc_value, exc_traceback)
    )

BW_MAGIC = 0x62A14E45
PRIMITIVES_MAGIC = 0x42A14E65

DEFAULT_BG = "#20242a"


# ============================================================
# Compatibility helpers
# ============================================================

def to_bytes(value):
    if value is None:
        return b""

    if isinstance(value, bytes):
        return value

    if isinstance(value, bytearray):
        return bytes(value)

    if isinstance(value, str):
        try:
            return value.encode("latin-1")
        except Exception:
            return value.encode("utf-8")

    return bytes(value)


def to_text(value):
    if value is None:
        return ""

    if isinstance(value, str):
        return value

    try:
        return value.decode("utf-8")
    except Exception:
        try:
            return value.decode("latin-1")
        except Exception:
            return str(value)


def read_u32(data, offset):
    if offset + 4 > len(data):
        raise ValueError("Unexpected end of file at offset %d" % offset)

    return struct.unpack_from("<I", data, offset)[0]


def read_i32(data, offset):
    if offset + 4 > len(data):
        raise ValueError("Unexpected end of file at offset %d" % offset)

    return struct.unpack_from("<i", data, offset)[0]


def read_f32(data, offset):
    if offset + 4 > len(data):
        raise ValueError("Unexpected end of file at offset %d" % offset)

    return struct.unpack_from("<f", data, offset)[0]


def safe_float(value, default=0.0):
    try:
        return float(value)
    except Exception:
        return default


def clamp(value, minimum, maximum):
    return max(minimum, min(maximum, value))


# ============================================================
# BigWorld PackedSection decoder
# ============================================================

class PackedSectionDecoder(object):

    def __init__(self, data):
        self.data = to_bytes(data)
        self.offset = 0

    def require(self, size):
        if self.offset + size > len(self.data):
            raise ValueError(
                "PackedSection: unexpected end of data at %d" %
                self.offset
            )

    def read(self, size):
        self.require(size)
        result = self.data[self.offset:self.offset + size]
        self.offset += size
        return result

    def read_byte(self):
        return struct.unpack("<B", self.read(1))[0]

    def read_uint16(self):
        return struct.unpack("<H", self.read(2))[0]

    def read_uint32(self):
        return struct.unpack("<I", self.read(4))[0]

    def read_int32(self):
        return struct.unpack("<i", self.read(4))[0]

    def read_string(self):
        length = self.read_uint32()

        if length > 1024 * 1024 * 32:
            raise ValueError("PackedSection string is too large")

        return to_text(self.read(length))

    def decode(self):
        if len(self.data) < 8:
            raise ValueError("File is too small for PackedSection")

        magic = self.read_uint32()

        if magic != BW_MAGIC:
            raise ValueError(
                "Invalid PackedSection magic: 0x%08X" % magic
            )

        version = self.read_uint32()

        result = {
            "magic": magic,
            "version": version,
            "size": len(self.data),
            "hex": self.data[:32].encode("hex")
            if sys.version_info[0] == 2
            else self.data[:32].hex()
        }

        result["payload"] = self.data[self.offset:]
        return result


def decode_packed_section(path):
    handle = open(path, "rb")

    try:
        data = handle.read()
    finally:
        handle.close()

    decoder = PackedSectionDecoder(data)
    return decoder.decode()


def packed_section_to_xml(info):
    root = xml.dom.minidom.Document()

    section = root.createElement("PackedSection")
    section.setAttribute("magic", "0x%08X" % info["magic"])
    section.setAttribute("version", str(info["version"]))
    section.setAttribute("size", str(info["size"]))
    root.appendChild(section)

    payload = root.createElement("Payload")
    payload.setAttribute("encoding", "hex")

    raw = info.get("payload", b"")

    if sys.version_info[0] == 2:
        hex_data = raw.encode("hex")
    else:
        hex_data = raw.hex()

    payload.appendChild(root.createTextNode(hex_data))
    section.appendChild(payload)

    return root.toprettyxml(indent="    ")


# ============================================================
# BigWorld primitives_processed decoder
# ============================================================

class PrimitiveSectionDecoder(object):

    """
    Базовый безопасный разбор заголовка .primitives_processed.

    Формат BigWorld содержит дополнительные таблицы и структуры.
    Поэтому этот класс не пытается угадать неизвестные поля.
    Он проверяет заголовок и сохраняет исходные данные.
    """

    def __init__(self, data):
        self.data = to_bytes(data)

    def decode_header(self):
        if len(self.data) < 8:
            raise ValueError("Primitive file is too small")

        magic = read_u32(self.data, 0)

        if magic != PRIMITIVES_MAGIC:
            raise ValueError(
                "Invalid primitives magic: 0x%08X" % magic
            )

        version = read_u32(self.data, 4)

        return {
            "magic": magic,
            "version": version,
            "size": len(self.data),
            "data": self.data
        }


def load_primitive_file(path):
    handle = open(path, "rb")

    try:
        data = handle.read()
    finally:
        handle.close()

    decoder = PrimitiveSectionDecoder(data)
    return decoder.decode_header()


# ============================================================
# OBJ geometry data
# ============================================================

class Mesh(object):

    def __init__(self, name="Mesh"):
        self.name = name
        self.vertices = []
        self.faces = []
        self.normals = []
        self.uvs = []
        self.face_uvs = []
        self.face_normal_indices = []
        self.obj_normals = []
        self.materials = {}
        self.face_materials = []
        self.face_groups = []
        self.face_smoothing = []
        self._bounds_cache = None

    def add_vertex(self, x, y, z):
        values = (float(x), float(y), float(z))
        if any(math.isnan(v) or math.isinf(v) for v in values):
            raise ValueError("Geometry contains NaN or Infinity")
        if any(abs(v) > 1000000.0 for v in values):
            raise ValueError("Geometry coordinate exceeds the 1,000,000 metre safety limit")
        if len(self.vertices) >= 250000:
            raise ValueError("Geometry exceeds the 250,000 vertex safety limit")
        self.vertices.append(values)
        self._bounds_cache = None

    def add_face(self, a, b, c):
        face = (int(a), int(b), int(c))
        if any(index < 0 or index >= len(self.vertices) for index in face):
            raise ValueError("Face index is outside the vertex array")
        if len(self.faces) >= 500000:
            raise ValueError("Geometry exceeds the 500,000 triangle safety limit")
        self.faces.append(face)
        self.normals = []

    def calculate_normals(self):
        self.normals = []

        for face in self.faces:
            a = self.vertices[face[0]]
            b = self.vertices[face[1]]
            c = self.vertices[face[2]]

            ab = (
                b[0] - a[0],
                b[1] - a[1],
                b[2] - a[2]
            )

            ac = (
                c[0] - a[0],
                c[1] - a[1],
                c[2] - a[2]
            )

            normal = (
                ab[1] * ac[2] - ab[2] * ac[1],
                ab[2] * ac[0] - ab[0] * ac[2],
                ab[0] * ac[1] - ab[1] * ac[0]
            )

            length = math.sqrt(
                normal[0] * normal[0] +
                normal[1] * normal[1] +
                normal[2] * normal[2]
            )

            if length > 0.000001:
                normal = (
                    normal[0] / length,
                    normal[1] / length,
                    normal[2] / length
                )
            else:
                normal = (0.0, 1.0, 0.0)

            self.normals.append(normal)

    def bounds(self):
        if not self.vertices:
            return (
                (0.0, 0.0, 0.0),
                (0.0, 0.0, 0.0)
            )

        if self._bounds_cache is None:
            min_x = min_y = min_z = float("inf")
            max_x = max_y = max_z = float("-inf")
            for x, y, z in self.vertices:
                if x < min_x: min_x = x
                if y < min_y: min_y = y
                if z < min_z: min_z = z
                if x > max_x: max_x = x
                if y > max_y: max_y = y
                if z > max_z: max_z = z
            self._bounds_cache = (
                (min_x, min_y, min_z),
                (max_x, max_y, max_z)
            )
        return self._bounds_cache

    def dimensions(self):
        minimum, maximum = self.bounds()

        return (
            maximum[0] - minimum[0],
            maximum[1] - minimum[1],
            maximum[2] - minimum[2]
        )

    def center(self):
        minimum, maximum = self.bounds()

        return (
            (minimum[0] + maximum[0]) / 2.0,
            (minimum[1] + maximum[1]) / 2.0,
            (minimum[2] + maximum[2]) / 2.0
        )

    def vertex_count(self):
        return len(self.vertices)

    def triangle_count(self):
        return len(self.faces)
        
# ============================================================
# Geometry generators
# ============================================================

def orient_mesh_outward(mesh, torus_major_radius=None):
    """Orient triangles toward the outside of a closed generated primitive."""
    if mesh is None or not mesh.vertices:
        return mesh
    center = mesh.center()
    fixed = []
    for face in mesh.faces:
        if len(face) != 3 or any(i < 0 or i >= len(mesh.vertices) for i in face):
            continue
        a, b, c = [mesh.vertices[i] for i in face]
        ab = (b[0]-a[0], b[1]-a[1], b[2]-a[2])
        ac = (c[0]-a[0], c[1]-a[1], c[2]-a[2])
        n = (ab[1]*ac[2]-ab[2]*ac[1], ab[2]*ac[0]-ab[0]*ac[2], ab[0]*ac[1]-ab[1]*ac[0])
        p = ((a[0]+b[0]+c[0])/3.0, (a[1]+b[1]+c[1])/3.0, (a[2]+b[2]+c[2])/3.0)
        if torus_major_radius is None:
            out = (p[0]-center[0], p[1]-center[1], p[2]-center[2])
        else:
            radial = math.sqrt(p[0]*p[0] + p[2]*p[2])
            out = (p[0]-torus_major_radius*p[0]/radial, p[1], p[2]-torus_major_radius*p[2]/radial) if radial > 1e-9 else (0.0, p[1], 0.0)
        if n[0]*out[0] + n[1]*out[1] + n[2]*out[2] < 0.0:
            face = (face[0], face[2], face[1])
        fixed.append(face)
    mesh.faces = fixed
    mesh.calculate_normals()
    return mesh


def validate_mesh_geometry(mesh, repair_winding=False):
    report = {"vertices": len(mesh.vertices), "triangles": len(mesh.faces),
              "invalid_indices": 0, "degenerate_faces": 0, "non_finite_vertices": 0}
    for vertex in mesh.vertices:
        if any(math.isnan(v) or math.isinf(v) for v in vertex):
            report["non_finite_vertices"] += 1
    for face in mesh.faces:
        if len(face) != 3 or any(i < 0 or i >= len(mesh.vertices) for i in face):
            report["invalid_indices"] += 1
            continue
        if len(set(face)) != 3:
            report["degenerate_faces"] += 1
            continue
        a, b, c = [mesh.vertices[i] for i in face]
        ab = (b[0]-a[0], b[1]-a[1], b[2]-a[2])
        ac = (c[0]-a[0], c[1]-a[1], c[2]-a[2])
        n = (ab[1]*ac[2]-ab[2]*ac[1], ab[2]*ac[0]-ab[0]*ac[2], ab[0]*ac[1]-ab[1]*ac[0])
        if sum(v*v for v in n) <= 1e-20:
            report["degenerate_faces"] += 1
    if repair_winding and not report["invalid_indices"] and not report["degenerate_faces"]:
        orient_mesh_outward(mesh)
    report["valid"] = not (report["invalid_indices"] or report["degenerate_faces"] or report["non_finite_vertices"])
    return report


def make_cube(width=1.0, height=1.0, depth=1.0):
    mesh = Mesh("Cube")

    x = width / 2.0
    y = height / 2.0
    z = depth / 2.0

    vertices = [
        (-x, -y, -z),
        ( x, -y, -z),
        ( x,  y, -z),
        (-x,  y, -z),
        (-x, -y,  z),
        ( x, -y,  z),
        ( x,  y,  z),
        (-x,  y,  z)
    ]

    for vertex in vertices:
        mesh.add_vertex(*vertex)

    faces = [
        (0, 2, 1), (0, 3, 2),
        (4, 5, 6), (4, 6, 7),
        (0, 1, 5), (0, 5, 4),
        (3, 7, 6), (3, 6, 2),
        (0, 4, 7), (0, 7, 3),
        (1, 2, 6), (1, 6, 5)
    ]

    for face in faces:
        mesh.add_face(*face)

    return orient_mesh_outward(mesh)


def make_box(width=1.0, height=1.0, depth=1.0):
    mesh = make_cube(width, height, depth)
    mesh.name = "Box"
    return mesh


def make_sphere(radius=0.5, segments=24, rings=16):
    mesh = Mesh("Sphere")
    radius = abs(safe_float(radius, 0.5))
    segments = int(clamp(int(segments), 3, 512))
    rings = int(clamp(int(rings), 2, 512))
    top = len(mesh.vertices)
    mesh.add_vertex(0.0, radius, 0.0)
    rows = []
    for ring in range(1, rings):
        phi = math.pi * float(ring) / float(rings)
        row = []
        for segment in range(segments):
            theta = 2.0 * math.pi * float(segment) / float(segments)
            row.append(len(mesh.vertices))
            mesh.add_vertex(radius*math.sin(phi)*math.cos(theta), radius*math.cos(phi), radius*math.sin(phi)*math.sin(theta))
        rows.append(row)
    bottom = len(mesh.vertices)
    mesh.add_vertex(0.0, -radius, 0.0)
    for segment in range(segments):
        nxt = (segment + 1) % segments
        mesh.add_face(top, rows[0][segment], rows[0][nxt])
    for ring in range(len(rows)-1):
        upper, lower = rows[ring], rows[ring+1]
        for segment in range(segments):
            nxt = (segment + 1) % segments
            mesh.add_face(upper[segment], lower[segment], upper[nxt])
            mesh.add_face(upper[nxt], lower[segment], lower[nxt])
    for segment in range(segments):
        nxt = (segment + 1) % segments
        mesh.add_face(rows[-1][segment], bottom, rows[-1][nxt])
    return orient_mesh_outward(mesh)



def make_cylinder(radius=0.5, height=1.0, segments=32):
    mesh = Mesh("Cylinder")

    segments = int(clamp(int(segments), 3, 512))
    half = height / 2.0

    for y in (-half, half):
        for i in range(segments):
            angle = 2.0 * math.pi * float(i) / float(segments)

            x = radius * math.cos(angle)
            z = radius * math.sin(angle)

            mesh.add_vertex(x, y, z)

    bottom_center = len(mesh.vertices)
    mesh.add_vertex(0.0, -half, 0.0)

    top_center = len(mesh.vertices)
    mesh.add_vertex(0.0, half, 0.0)

    for i in range(segments):
        nxt = (i + 1) % segments

        # Side
        mesh.add_face(i, nxt, segments + nxt)
        mesh.add_face(i, segments + nxt, segments + i)

        # Bottom
        mesh.add_face(bottom_center, nxt, i)

        # Top
        mesh.add_face(top_center, segments + i, segments + nxt)

    return orient_mesh_outward(mesh)


def make_cone(radius=0.5, height=1.0, segments=32):
    mesh = Mesh("Cone")

    segments = int(clamp(int(segments), 3, 512))
    half = height / 2.0

    for i in range(segments):
        angle = 2.0 * math.pi * float(i) / float(segments)

        x = radius * math.cos(angle)
        z = radius * math.sin(angle)

        mesh.add_vertex(x, -half, z)

    tip = len(mesh.vertices)
    mesh.add_vertex(0.0, half, 0.0)

    center = len(mesh.vertices)
    mesh.add_vertex(0.0, -half, 0.0)

    for i in range(segments):
        nxt = (i + 1) % segments

        mesh.add_face(i, nxt, tip)
        mesh.add_face(center, nxt, i)

    return orient_mesh_outward(mesh)


def make_frustum(bottom_radius=0.5, top_radius=0.25,
                 height=1.0, segments=32):
    mesh = Mesh("Frustum")

    segments = int(clamp(int(segments), 3, 512))
    half = height / 2.0

    for radius, y in (
        (bottom_radius, -half),
        (top_radius, half)
    ):
        for i in range(segments):
            angle = 2.0 * math.pi * float(i) / float(segments)

            mesh.add_vertex(
                radius * math.cos(angle),
                y,
                radius * math.sin(angle)
            )

    bottom_center = len(mesh.vertices)
    mesh.add_vertex(0.0, -half, 0.0)

    top_center = len(mesh.vertices)
    mesh.add_vertex(0.0, half, 0.0)

    for i in range(segments):
        nxt = (i + 1) % segments

        mesh.add_face(i, nxt, segments + nxt)
        mesh.add_face(i, segments + nxt, segments + i)

        mesh.add_face(bottom_center, nxt, i)
        mesh.add_face(top_center, segments + i, segments + nxt)

    return orient_mesh_outward(mesh)


def make_prism(radius=0.5, height=1.0, sides=6):
    mesh = make_cylinder(radius, height, sides)
    mesh.name = "Prism"
    return mesh


def make_pyramid(radius=0.5, height=1.0, sides=4):
    mesh = Mesh("Pyramid")

    sides = int(clamp(int(sides), 3, 512))
    half = height / 2.0

    for i in range(sides):
        angle = 2.0 * math.pi * float(i) / float(sides)

        mesh.add_vertex(
            radius * math.cos(angle),
            -half,
            radius * math.sin(angle)
        )

    tip = len(mesh.vertices)
    mesh.add_vertex(0.0, half, 0.0)

    center = len(mesh.vertices)
    mesh.add_vertex(0.0, -half, 0.0)

    for i in range(sides):
        nxt = (i + 1) % sides

        mesh.add_face(i, nxt, tip)
        mesh.add_face(center, nxt, i)

    return orient_mesh_outward(mesh)


def make_torus(major_radius=0.5, minor_radius=0.15,
               segments=32, sides=12):
    mesh = Mesh("Torus")

    segments = int(clamp(int(segments), 3, 512))
    sides = int(clamp(int(sides), 3, 512))

    for i in range(segments):
        u = 2.0 * math.pi * float(i) / float(segments)

        for j in range(sides):
            v = 2.0 * math.pi * float(j) / float(sides)

            ring = major_radius + minor_radius * math.cos(v)

            x = ring * math.cos(u)
            y = minor_radius * math.sin(v)
            z = ring * math.sin(u)

            mesh.add_vertex(x, y, z)

    for i in range(segments):
        for j in range(sides):
            a = i * sides + j
            b = i * sides + (j + 1) % sides
            c = ((i + 1) % segments) * sides + j
            d = ((i + 1) % segments) * sides + (j + 1) % sides

            mesh.add_face(a, c, b)
            mesh.add_face(b, c, d)

    return orient_mesh_outward(mesh, major_radius)


# ============================================================
# Mesh transformations
# ============================================================

def clone_mesh(mesh):
    result = Mesh(mesh.name)
    for vertex in mesh.vertices:
        result.add_vertex(*vertex)
    for face in mesh.faces:
        result.add_face(*face)
    result.uvs = list(getattr(mesh, "uvs", []))
    result.face_uvs = list(getattr(mesh, "face_uvs", []))
    result.face_normal_indices = list(getattr(mesh, "face_normal_indices", []))
    result.obj_normals = list(getattr(mesh, "obj_normals", []))
    result.materials = dict(getattr(mesh, "materials", {}))
    result.face_materials = list(getattr(mesh, "face_materials", []))
    result.face_groups = list(getattr(mesh, "face_groups", []))
    result.face_smoothing = list(getattr(mesh, "face_smoothing", []))
    result.calculate_normals()
    return result


def transform_mesh(mesh, scale_x=1.0, scale_y=1.0,
                   scale_z=1.0, offset_x=0.0,
                   offset_y=0.0, offset_z=0.0):
    result = Mesh(mesh.name)

    for vertex in mesh.vertices:
        result.add_vertex(
            vertex[0] * scale_x + offset_x,
            vertex[1] * scale_y + offset_y,
            vertex[2] * scale_z + offset_z
        )

    for face in mesh.faces:
        result.add_face(*face)
    result.uvs = list(getattr(mesh, "uvs", []))
    result.face_uvs = list(getattr(mesh, "face_uvs", []))
    result.face_normal_indices = list(getattr(mesh, "face_normal_indices", []))
    result.obj_normals = list(getattr(mesh, "obj_normals", []))
    result.materials = dict(getattr(mesh, "materials", {}))
    result.face_materials = list(getattr(mesh, "face_materials", []))
    result.face_groups = list(getattr(mesh, "face_groups", []))
    result.face_smoothing = list(getattr(mesh, "face_smoothing", []))

    result.calculate_normals()
    return result


def apply_mesh_origin(mesh, mode):
    """Return a translated mesh whose selected origin is at (0, 0, 0).

    The mesh shape and dimensions are preserved. Reapplying the same mode
    produces no additional translation.
    """
    if mesh is None or not mesh.vertices:
        return mesh

    minimum, maximum = mesh.bounds()
    center_x = (minimum[0] + maximum[0]) / 2.0
    center_z = (minimum[2] + maximum[2]) / 2.0

    mode = str(mode).strip().lower()
    if mode == "middle center":
        origin_y = (minimum[1] + maximum[1]) / 2.0
    elif mode == "top center":
        origin_y = maximum[1]
    else:
        origin_y = minimum[1]

    return transform_mesh(
        mesh,
        offset_x=-center_x,
        offset_y=-origin_y,
        offset_z=-center_z
    )


def normalize_mesh(mesh):
    if not mesh.vertices:
        return mesh

    minimum, maximum = mesh.bounds()

    size_x = maximum[0] - minimum[0]
    size_y = maximum[1] - minimum[1]
    size_z = maximum[2] - minimum[2]

    max_size = max(size_x, size_y, size_z)

    if max_size <= 0.000001:
        return mesh

    center = mesh.center()

    return transform_mesh(
        mesh,
        scale_x=1.0 / max_size,
        scale_y=1.0 / max_size,
        scale_z=1.0 / max_size,
        offset_x=-center[0] / max_size,
        offset_y=-center[1] / max_size,
        offset_z=-center[2] / max_size
    )


# ============================================================
# OBJ file parsing and writing are implemented by includes/obj_worker.py.
# The GUI exchanges typed BigWorldOBJScene JSON with that worker.



# ============================================================
# Geometry factory
# ============================================================

def create_geometry(kind, values):
    kind = str(kind).lower()

    width = max(0.0001, safe_float(values.get("width"), 1.0))
    height = max(0.0001, safe_float(values.get("height"), 1.0))
    depth = max(0.0001, safe_float(values.get("depth"), 1.0))

    radius = max(0.0001, safe_float(values.get("radius"), 0.5))
    top_radius = max(0.0, safe_float(values.get("top_radius"), 0.25))

    segments = int(clamp(
        safe_float(values.get("segments"), 32),
        3,
        256
    ))

    rings = int(clamp(
        safe_float(values.get("rings"), 16),
        2,
        128
    ))

    sides = int(clamp(
        safe_float(values.get("sides"), 6),
        3,
        128
    ))

    if kind == "cube":
        return make_cube(width, height, depth)

    if kind == "box":
        return make_box(width, height, depth)

    if kind == "sphere":
        return make_sphere(radius, segments, rings)

    if kind == "cylinder":
        return make_cylinder(radius, height, segments)

    if kind == "cone":
        return make_cone(radius, height, segments)

    if kind == "frustum":
        return make_frustum(radius, top_radius, height, segments)

    if kind == "prism":
        return make_prism(radius, height, sides)

    if kind == "pyramid":
        return make_pyramid(radius, height, sides)

    if kind == "torus":
        return make_torus(radius, top_radius, segments, sides)

    raise ValueError("Unknown geometry type: %s" % kind)
    
    
# ============================================================
# OpenGL viewport
# ============================================================

class BigWorldViewport(OpenGLFrame):

    def __init__(self, master, **kwargs):
        if not OPENGL_AVAILABLE:
            raise RuntimeError(
                "OpenGL is unavailable. Install PyOpenGL and pyopengltk."
            )

        self.mesh = None

        self.width = 1
        self.height = 1

        self._gl_ready = False
        self._gl_failed = False

        self.rotation_x = 25.0
        self.rotation_y = -35.0
        self.model_rotation_x = 0.0
        self.model_rotation_y = 0.0
        self.pivot = (0.0, 0.0, 0.0)

        self.camera_distance = 8.0

        self.pan_x = 0.0
        self.pan_y = 0.0

        self.wireframe = False
        self.cull_backfaces = True
        self.show_grid = True
        self.show_axes = True

        self.object_color = (0.65, 0.75, 0.95)
        self.object_alpha = 1.0

        self.last_mouse_x = 0
        self.last_mouse_y = 0

        self._refresh_pending = False

        # Автоматическое вращение камеры вокруг центра сцены.
        # Таймер хранится отдельно, чтобы его можно было корректно остановить.
        self._orbiting = False
        self._orbit_after_id = None
        self._orbit_speed_degrees = 20.0
        self._orbit_interval_ms = 30

        OpenGLFrame.__init__(self, master, **kwargs)

        self.configure(background=DEFAULT_BG)

        self.bind("<Configure>", self._on_configure)

        self.bind("<ButtonPress-1>", self._mouse_down)
        self.bind("<B1-Motion>", self._mouse_rotate)

        self.bind("<ButtonPress-2>", self._mouse_down)
        self.bind("<B2-Motion>", self._mouse_pan)

        self.bind("<ButtonPress-3>", self._mouse_down)
        self.bind("<B3-Motion>", self._mouse_pan)

        # Bind to the containing window. Tk sends wheel events to the
        # toplevel bindtag of the widget under the pointer, even without focus.
        # The handlers ignore events unless the pointer is over this viewport.
        self._wheel_toplevel = self.winfo_toplevel()
        self._wheel_bindings = []
        for sequence, callback in (
            ("<MouseWheel>", self._mouse_wheel),
            ("<Button-4>", self._mouse_wheel_linux),
            ("<Button-5>", self._mouse_wheel_linux)
        ):
            binding_id = self._wheel_toplevel.bind(sequence, callback, add="+")
            self._wheel_bindings.append((sequence, binding_id))

    # --------------------------------------------------------
    # OpenGL initialization
    # --------------------------------------------------------

    def initgl(self):
        try:
            glClearColor(0.105, 0.12, 0.15, 1.0)

            glEnable(GL_DEPTH_TEST)
            glDepthFunc(GL_LEQUAL)

            glEnable(GL_BLEND)
            glBlendFunc(GL_SRC_ALPHA, GL_ONE_MINUS_SRC_ALPHA)

            glEnable(GL_COLOR_MATERIAL)
            glColorMaterial(GL_FRONT_AND_BACK, GL_AMBIENT_AND_DIFFUSE)

            glEnable(GL_NORMALIZE)

            glEnable(GL_LIGHTING)
            glEnable(GL_LIGHT0)

            glLightfv(
                GL_LIGHT0,
                GL_POSITION,
                (4.0, 6.0, 5.0, 1.0)
            )

            glLightfv(
                GL_LIGHT0,
                GL_DIFFUSE,
                (1.0, 1.0, 1.0, 1.0)
            )

            glLightfv(
                GL_LIGHT0,
                GL_AMBIENT,
                (0.30, 0.30, 0.30, 1.0)
            )

            glEnable(GL_CULL_FACE)
            glCullFace(GL_BACK)
            glFrontFace(GL_CCW)

            glShadeModel(GL_SMOOTH)

            self._gl_ready = True
            self._gl_failed = False

            self._schedule_refresh()

        except Exception:
            self._gl_failed = True
            LOGGER.exception("OpenGL operation failed")

    def cleanup(self):
        # Не оставляем запланированный таймер после уничтожения OpenGL-виджета.
        self.stop_orbit()
        self._gl_ready = False
        self._refresh_pending = False
        try:
            for sequence, binding_id in getattr(self, "_wheel_bindings", []):
                if binding_id:
                    self._wheel_toplevel.unbind(sequence, binding_id)
            self._wheel_bindings = []
        except Exception:
            pass
        for sequence in ("<ButtonPress-1>", "<B1-Motion>",
                         "<ButtonPress-2>", "<B2-Motion>",
                         "<ButtonPress-3>", "<B3-Motion>"):
            try:
                self.unbind(sequence)
            except Exception:
                pass

    # --------------------------------------------------------
    # Safe refresh
    # --------------------------------------------------------

    def _schedule_refresh(self):
        if not self._gl_ready:
            return

        if self._refresh_pending:
            return

        self._refresh_pending = True

        try:
            self.after_idle(self._refresh_now)
        except Exception:
            self._refresh_pending = False

    def _refresh_now(self):
        self._refresh_pending = False

        if not self._gl_ready:
            return

        try:
            self.tkExpose(None)
        except Exception:
            # OpenGLFrame may not have created its context yet.
            pass

    def _on_configure(self, event):
        self.width = max(1, int(event.width))
        self.height = max(1, int(event.height))

        self._schedule_refresh()

    # --------------------------------------------------------
    # Projection and camera
    # --------------------------------------------------------

    def _setup_projection(self):
        self.width = max(1, int(self.winfo_width()))
        self.height = max(1, int(self.winfo_height()))

        glViewport(0, 0, self.width, self.height)

        glMatrixMode(GL_PROJECTION)
        glLoadIdentity()

        aspect = float(self.width) / float(self.height)

        gluPerspective(
            45.0,
            aspect,
            0.01,
            10000.0
        )

        glMatrixMode(GL_MODELVIEW)

    def _setup_camera(self):
        glLoadIdentity()

        gluLookAt(
            0.0,
            0.0,
            self.camera_distance,
            0.0,
            0.0,
            0.0,
            0.0,
            1.0,
            0.0
        )

        glTranslatef(self.pan_x, self.pan_y, 0.0)

        glRotatef(self.rotation_x, 1.0, 0.0, 0.0)
        glRotatef(self.rotation_y, 0.0, 1.0, 0.0)

    # --------------------------------------------------------
    # Drawing
    # --------------------------------------------------------

    def redraw(self):
        if not self._gl_ready:
            return

        try:
            glClear(
                GL_COLOR_BUFFER_BIT |
                GL_DEPTH_BUFFER_BIT
            )

            self._setup_projection()
            self._setup_camera()

            if self.show_grid:
                self._draw_grid()

            if self.show_axes:
                self._draw_axes()

            if self.mesh is not None:
                self._draw_mesh(self.mesh)

        except Exception:
            LOGGER.exception("OpenGL operation failed")

    def set_orbit_speed(self, degrees_per_second):
        """Устанавливает скорость вращения в градусах в секунду."""
        self._orbit_speed_degrees = clamp(
            safe_float(degrees_per_second, 20.0),
            10.0,
            40.0
        )

    def start_orbit(self):
        """Запускает плавное вращение камеры вокруг модели."""
        if self._orbiting:
            return
        self._orbiting = True
        self._schedule_orbit_step()

    def stop_orbit(self):
        """Останавливает вращение и отменяет ожидающий таймер."""
        self._orbiting = False
        if self._orbit_after_id is not None:
            try:
                self.after_cancel(self._orbit_after_id)
            except Exception:
                pass
            self._orbit_after_id = None

    def _schedule_orbit_step(self):
        if self._orbiting:
            self._orbit_after_id = self.after(
                self._orbit_interval_ms,
                self._orbit_step
            )

    def _orbit_step(self):
        self._orbit_after_id = None
        if not self._orbiting:
            return

        # Меняем угол камеры, а не геометрию модели: вращение похоже
        # на поворотную платформу и не влияет на экспорт OBJ.
        # Пересчитываем шаг по текущей скорости на каждом тике,
        # поэтому ползунок действует сразу, даже во время вращения.
        step_degrees = self._orbit_speed_degrees * (
            float(self._orbit_interval_ms) / 1000.0
        )
        self.rotation_y = (self.rotation_y + step_degrees) % 360.0
        self._schedule_refresh()
        self._schedule_orbit_step()

    def _draw_grid(self):
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        try:
            glDisable(GL_LIGHTING)
            glDisable(GL_DEPTH_TEST)

            glLineWidth(1.0)

            glColor4f(0.35, 0.38, 0.42, 0.55)

            glBegin(GL_LINES)

            size = 10
            step = 1.0

            for i in range(-size, size + 1):
                position = float(i) * step

                glVertex3f(position, 0.0, -size * step)
                glVertex3f(position, 0.0, size * step)

                glVertex3f(-size * step, 0.0, position)
                glVertex3f(size * step, 0.0, position)

            glEnd()

            glEnable(GL_DEPTH_TEST)
            glEnable(GL_LIGHTING)
        finally:
            glPopAttrib()

    def _axis_length(self):
        if self.mesh is None or not self.mesh.vertices:
            return 2.0
        return max(1.0, max(self.mesh.dimensions()) * 1.6)

    def _draw_axis_label(self, letter, x, y, z, size):
        # Keep the label at its world position while cancelling model rotation.
        glPushMatrix()
        try:
            glTranslatef(x, y, z)
            glRotatef(-self.rotation_y, 0.0, 1.0, 0.0)
            glRotatef(-self.rotation_x, 1.0, 0.0, 0.0)

            w = size * 0.10
            h = size * 0.14
            if letter == "X":
                segments = [((-w, -h, 0), (w, h, 0)),
                            ((-w, h, 0), (w, -h, 0))]
            elif letter == "Y":
                segments = [((-w, h, 0), (0, 0, 0)),
                            ((w, h, 0), (0, 0, 0)),
                            ((0, 0, 0), (0, -h, 0))]
            else:
                segments = [((-w, h, 0), (w, h, 0)),
                            ((w, h, 0), (-w, -h, 0)),
                            ((-w, -h, 0), (w, -h, 0))]

            glBegin(GL_LINES)
            for a, b in segments:
                glVertex3f(a[0], a[1], a[2])
                glVertex3f(b[0], b[1], b[2])
            glEnd()
        finally:
            glPopMatrix()

    def _draw_axes(self):
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        try:
            glDisable(GL_LIGHTING)
            glLineWidth(2.5)
            length = self._axis_length()
            label_size = max(length * 0.10, 0.12)

            glBegin(GL_LINES)
            glColor3f(1.0, 0.2, 0.2)
            glVertex3f(0.0, 0.0, 0.0)
            glVertex3f(length, 0.0, 0.0)
            glColor3f(0.2, 1.0, 0.2)
            glVertex3f(0.0, 0.0, 0.0)
            glVertex3f(0.0, length, 0.0)
            glColor3f(0.2, 0.5, 1.0)
            glVertex3f(0.0, 0.0, 0.0)
            glVertex3f(0.0, 0.0, length)
            glEnd()

            glColor3f(1.0, 0.2, 0.2)
            self._draw_axis_label("X", length + label_size * 0.35, 0.0, 0.0, label_size)
            glColor3f(0.2, 1.0, 0.2)
            self._draw_axis_label("Y", 0.0, length + label_size * 0.35, 0.0, label_size)
            glColor3f(0.2, 0.5, 1.0)
            self._draw_axis_label("Z", 0.0, 0.0, length + label_size * 0.35, label_size)

            glLineWidth(1.0)
            glEnable(GL_LIGHTING)
        finally:
            glPopAttrib()

    def _draw_mesh(self, mesh):
        if not mesh.vertices or not mesh.faces:
            return
        glPushAttrib(GL_ALL_ATTRIB_BITS)
        try:
            glColor4f(self.object_color[0], self.object_color[1],
                      self.object_color[2], self.object_alpha)
            if self.cull_backfaces:
                glEnable(GL_CULL_FACE)
                glCullFace(GL_BACK)
            else:
                glDisable(GL_CULL_FACE)
            if self.wireframe:
                glDisable(GL_LIGHTING)
                glPolygonMode(GL_FRONT_AND_BACK, GL_LINE)
                glLineWidth(1.0)
            else:
                glEnable(GL_LIGHTING)
                glPolygonMode(GL_FRONT_AND_BACK, GL_FILL)
            glPushMatrix()
            try:
                cx, cy, cz = self.pivot
                glTranslatef(cx, cy, cz)
                glRotatef(self.model_rotation_x, 1.0, 0.0, 0.0)
                glRotatef(self.model_rotation_y, 0.0, 1.0, 0.0)
                glTranslatef(-cx, -cy, -cz)
                glBegin(GL_TRIANGLES)
                for face_index, face in enumerate(mesh.faces):
                    if len(face) != 3 or any(i < 0 or i >= len(mesh.vertices) for i in face):
                        continue
                    if face_index < len(mesh.normals):
                        normal = mesh.normals[face_index]
                        glNormal3f(normal[0], normal[1], normal[2])
                    for index in face:
                        vertex = mesh.vertices[index]
                        glVertex3f(vertex[0], vertex[1], vertex[2])
                glEnd()
            finally:
                glPopMatrix()
        finally:
            glPopAttrib()

    # --------------------------------------------------------
    # Mesh and display settings
    # --------------------------------------------------------

    def set_mesh(self, mesh, auto_center=True):
        # Keep geometry coordinates unchanged; camera fitting is opt-in.
        self.mesh = mesh
        self.pivot = mesh.center() if mesh is not None and mesh.vertices else (
            0.0, 0.0, 0.0
        )
        self._schedule_refresh()
        if auto_center and mesh is not None:
            self.fit_mesh()

    def rotate_model(self, axis, degrees):
        # Model orientation controls are intentionally limited to X.
        if axis == "x":
            self.model_rotation_x = (self.model_rotation_x + degrees) % 360.0
            self._schedule_refresh()

    def set_wireframe(self, enabled):
        self.wireframe = bool(enabled)
        self._schedule_refresh()

    def set_backface_culling(self, enabled):
        self.cull_backfaces = bool(enabled)
        self._schedule_refresh()

    def set_grid(self, enabled):
        self.show_grid = bool(enabled)
        self._schedule_refresh()

    def set_axes(self, enabled):
        self.show_axes = bool(enabled)
        self._schedule_refresh()

    def set_color(self, color):
        self.object_color = (
            float(color[0]),
            float(color[1]),
            float(color[2])
        )

        self._schedule_refresh()

    def set_alpha(self, alpha):
        self.object_alpha = clamp(
            safe_float(alpha, 1.0),
            0.0,
            1.0
        )

        self._schedule_refresh()

    # --------------------------------------------------------
    # Mouse controls
    # --------------------------------------------------------

    def _mouse_down(self, event):
        self.last_mouse_x = event.x
        self.last_mouse_y = event.y

    def _mouse_rotate(self, event):
        dx = event.x - self.last_mouse_x
        dy = event.y - self.last_mouse_y

        self.rotation_y += dx * 0.7
        self.rotation_x += dy * 0.7

        self.last_mouse_x = event.x
        self.last_mouse_y = event.y

        self._schedule_refresh()

    def _mouse_pan(self, event):
        dx = event.x - self.last_mouse_x
        dy = event.y - self.last_mouse_y

        scale = max(0.001, self.camera_distance * 0.002)

        self.pan_x += dx * scale
        self.pan_y -= dy * scale

        self.last_mouse_x = event.x
        self.last_mouse_y = event.y

        self._schedule_refresh()

    def _zoom(self, direction):
        factor = 0.85 if direction > 0 else 1.18

        self.camera_distance *= factor

        self.camera_distance = clamp(
            self.camera_distance,
            0.05,
            10000.0
        )

        self._schedule_refresh()

    def _pointer_is_over_viewport(self, event):
        try:
            x = event.x_root - self.winfo_rootx()
            y = event.y_root - self.winfo_rooty()
            return (
                0 <= x < self.winfo_width() and
                0 <= y < self.winfo_height()
            )
        except Exception:
            return False

    def _mouse_wheel(self, event):
        # Windows / macOS: zoom only while the pointer is over the 3D view.
        if not self._pointer_is_over_viewport(event):
            return None

        delta = getattr(event, "delta", 0)
        if delta > 0:
            self._zoom(1)
        elif delta < 0:
            self._zoom(-1)

        return "break"

    def _mouse_wheel_linux(self, event):
        # Linux Tk reports wheel-up/down as buttons 4 and 5.
        if not self._pointer_is_over_viewport(event):
            return None

        if event.num == 4:
            self._zoom(1)
        elif event.num == 5:
            self._zoom(-1)

        return "break"

    # --------------------------------------------------------
    # Camera presets
    # --------------------------------------------------------

    def reset_camera(self):
        self.rotation_x = 25.0
        self.rotation_y = -35.0
        # Reset camera only; preserve the model's independent orientation.
        self.pan_x = 0.0
        self.pan_y = 0.0
        self.fit_mesh()
        self._schedule_refresh()

    def view_front(self):
        self.rotation_x = 0.0
        self.rotation_y = 0.0
        self._schedule_refresh()

    def view_side(self):
        self.rotation_x = 0.0
        self.rotation_y = 90.0
        self._schedule_refresh()

    def view_top(self):
        self.rotation_x = 90.0
        self.rotation_y = 0.0
        self._schedule_refresh()

    def fit_mesh(self):
        if self.mesh is None or not self.mesh.vertices:
            self.camera_distance = 8.0
            self._schedule_refresh()
            return

        minimum, maximum = self.mesh.bounds()
        axis_length = self._axis_length()
        corner_radius = 0.0
        for x in (minimum[0], maximum[0]):
            for y in (minimum[1], maximum[1]):
                for z in (minimum[2], maximum[2]):
                    corner_radius = max(
                        corner_radius, math.sqrt(x*x + y*y + z*z)
                    )
        scene_radius = max(corner_radius, axis_length * 1.12, 0.5)

        aspect = float(max(1, self.width)) / float(max(1, self.height))
        vertical_half_fov = math.radians(22.5)
        horizontal_half_fov = math.atan(
            math.tan(vertical_half_fov) * max(0.01, aspect)
        )
        limiting_half_fov = min(vertical_half_fov, horizontal_half_fov)
        self.camera_distance = max(
            1.0, (scene_radius / math.sin(limiting_half_fov)) * 1.22
        )
        self.pan_x = 0.0
        self.pan_y = 0.0
        self._schedule_refresh()
        
# ============================================================
# DDS helpers
# ============================================================

class DDSFile(object):

    def __init__(self, path):
        self.path = path
        self.data = None
        self.width = 0
        self.height = 0
        self.mipmap_count = 1
        self.fourcc = ""
        self.pixel_format_flags = 0

    def load(self):
        handle = open(self.path, "rb")

        try:
            data = handle.read()
        finally:
            handle.close()

        if len(data) < 128:
            raise ValueError("DDS file is smaller than 128 bytes")

        if data[:4] != b"DDS ":
            raise ValueError("Invalid DDS signature")

        header_size = read_u32(data, 4)

        if header_size != 124:
            raise ValueError("Invalid DDS header size")

        self.height = read_u32(data, 12)
        self.width = read_u32(data, 16)

        self.mipmap_count = read_u32(data, 28)

        self.pixel_format_flags = read_u32(data, 80)
        self.fourcc = data[84:88]

        if self.width <= 0 or self.height <= 0:
            raise ValueError("Invalid DDS dimensions")

        self.data = data
        return self

    def save_copy(self, destination):
        if self.data is None:
            raise ValueError("No DDS data loaded")

        handle = open(destination, "wb")

        try:
            handle.write(self.data)
        finally:
            handle.close()

    def format_name(self):
        if self.fourcc == b"DXT1":
            return "BC1 / DXT1"

        if self.fourcc == b"DXT3":
            return "BC2 / DXT3"

        if self.fourcc == b"DXT5":
            return "BC3 / DXT5"

        if self.fourcc == b"DX10":
            return "DX10"

        return "Uncompressed / Other"


# ============================================================
# GUI appearance
# ============================================================

# Единый именованный шрифт GUI. Все элементы интерфейса должны ссылаться
# на GUI_FONT, чтобы изменение оформления выполнялось в одном месте.
GUI_FONT_FAMILY = "Lucida Console"
GUI_FONT_SIZE = 12
GUI_FONT = "TkDefaultFont"


def configure_gui_fonts(root):
    # Настраиваем системный именованный шрифт Tk вместо создания отдельных
    # шрифтов для кнопок, подписей, полей и текстовых областей.
    try:
        default_font = tkFont.nametofont(GUI_FONT, root=root)
        default_font.configure(
            family=GUI_FONT_FAMILY,
            size=GUI_FONT_SIZE,
            weight="normal",
            slant="roman"
        )
    except Exception:
        pass

    # Все обычные Tk-виджеты используют один именованный GUI-шрифт.
    root.option_add("*Font", GUI_FONT)
    root.option_add("*Foreground", "black")

    try:
        style = ttk.Style(root)
        # ttk также ссылается на тот же именованный шрифт, без смены темы и цветов фона.
        style.configure(".", font=GUI_FONT, foreground="black")
        style.configure(
            "TLabelframe.Label",
            font=GUI_FONT,
            foreground="black"
        )
    except Exception:
        pass

class BigWorldModelEditorWindow(tk.Toplevel):

    def __init__(self, master):
        tk.Toplevel.__init__(self, master)
        configure_gui_fonts(self)
        self.report_callback_exception = log_tk_callback_exception

        self.title("BigWorld 3D Model Editor")
        self.geometry("1360x860")
        self.minsize(1050, 650)

        self.mesh = None
        self.source_mesh = None
        self.source_dds = None
        self.source_path = None
        # Each opened asset gets an isolated working project under TEMP/Projects.
        self.current_project = None
        self.current_source_file = None

        self.variables = {}
        self.ai_manager = None
        self.ai_window = None
        self.ai_mode_var = tk.StringVar()
        self.ai_mode_var.set("Local")
        self.ai_toggle_button = None
        self.ai_mode_combo = None
        self.orchestrator = None
        self._pending_model_open = None
        self._pending_encode = None
        self._pending_test_decode = None
        self._pending_obj_import = None
        self._pending_obj_export = None
        self._orchestrator_poll_id = None
        self._orchestrator_dead_reported = False

        self._build_ui()
        self.protocol("WM_DELETE_WINDOW", self._on_editor_close)

        # Фоновый диспетчер не выполняет файловые операции в потоке Tk.
        try:
            from includes.task_orchestrator import TaskOrchestrator
            self.orchestrator = TaskOrchestrator(max_workers=4)
            self._orchestrator_poll_id = self.after(
                100, self._poll_orchestrator_events
            )
        except Exception:
            LOGGER.exception("Failed to start task orchestrator")
            messagebox.showerror(
                "Background Processing",
                "Task orchestrator could not be started. See TEMP/editor.log.",
                parent=self
            )

        self._create_initial_mesh()

    def _on_editor_close(self):
        # AI requests are isolated from the editor and are stopped without blocking Tk.
        try:
            if self.ai_manager is not None:
                self.ai_manager.stop()
        except Exception:
            LOGGER.exception("Failed to stop AI manager during editor shutdown")
        # Остановка оркестратора не должна блокировать закрытие окна.
        try:
            if self.orchestrator is not None:
                self.orchestrator.shutdown(wait=False)
        except Exception:
            LOGGER.exception("Failed to request orchestrator shutdown")
        try:
            if self._orchestrator_poll_id is not None:
                self.after_cancel(self._orchestrator_poll_id)
        except Exception:
            pass
        try:
            if self.viewport is not None:
                self.viewport.cleanup()
        except Exception:
            LOGGER.exception("Viewport cleanup failed")
        self.destroy()
        try:
            if self.master is not None and self.master.winfo_exists():
                self.master.destroy()
        except Exception:
            pass

    # --------------------------------------------------------
    # UI helpers
    # --------------------------------------------------------

    def _make_var(self, name, value):
        variable = tk.StringVar()
        variable.set(str(value))
        self.variables[name] = variable
        return variable

    def _open_assistant_window(self):
        try:
            EditorAssistantWindow(self)
        except Exception as error:
            LOGGER.exception("Could not open assistant window")
            messagebox.showerror(
                "Assistant",
                str(error),
                parent=self
            )

    def _active_ai_file(self):
        return self.current_source_file or self.source_path

    def _toggle_ai(self):
        if self.ai_manager is not None and self.ai_manager.is_running():
            self._stop_ai()
            return
        try:
            from includes.ai.manager import AIManager
            project_root = os.path.dirname(os.path.abspath(__file__))
            if self.ai_manager is None:
                self.ai_manager = AIManager(
                    project_root,
                    mode=self.ai_mode_var.get(),
                    active_file_callback=self._active_ai_file
                )
            self.ai_manager.set_mode(self.ai_mode_var.get())
            self.ai_manager.start()
            if self.ai_toggle_button is not None:
                self.ai_toggle_button.configure(text="Stop AI")
            if self.ai_window is None or not self.ai_window.winfo_exists():
                from includes.ai.assistant_window import AIAssistantWindow
                self.ai_window = AIAssistantWindow(self, self.ai_manager)
            else:
                self.ai_window.deiconify()
                self.ai_window.on_ai_started()
            LOGGER.info("BigWorld AI started; mode=%s", self.ai_mode_var.get())
        except Exception as error:
            LOGGER.exception("Could not start BigWorld AI")
            try:
                if self.ai_manager is not None:
                    self.ai_manager.stop()
            except Exception:
                LOGGER.exception("Could not clean up failed AI startup")
            if self.ai_toggle_button is not None:
                self.ai_toggle_button.configure(text="Start AI")
            messagebox.showerror(
                "BigWorld AI",
                "Could not start AI assistant. Check TEMP/editor.log.\n\n%s" % error,
                parent=self
            )

    def _stop_ai(self):
        try:
            if self.ai_manager is not None:
                self.ai_manager.stop()
            if self.ai_toggle_button is not None:
                self.ai_toggle_button.configure(text="Start AI")
            if self.ai_window is not None and self.ai_window.winfo_exists():
                self.ai_window.on_ai_stopped()
            LOGGER.info("BigWorld AI stopped")
        except Exception:
            LOGGER.exception("Failed to stop BigWorld AI")
            messagebox.showerror("BigWorld AI", "Could not stop AI cleanly. See TEMP/editor.log.", parent=self)

    def _on_ai_mode_change(self, event=None):
        mode = self.ai_mode_var.get()
        if self.ai_manager is not None:
            self.ai_manager.set_mode(mode)
        if self.ai_window is not None:
            try:
                self.ai_window.on_mode_changed()
            except Exception:
                LOGGER.exception("Could not update AI window mode")
        LOGGER.info("BigWorld AI mode changed to %s", mode)

    def _open_ai_window(self):
        if self.ai_manager is None or not self.ai_manager.is_running():
            self._toggle_ai()
            return
        if self.ai_window is None or not self.ai_window.winfo_exists():
            from includes.ai.assistant_window import AIAssistantWindow
            self.ai_window = AIAssistantWindow(self, self.ai_manager)
            return
        self.ai_window.deiconify()
        self.ai_window.lift()


    def _get_value(self, name, default=0.0):
        return safe_float(
            self.variables[name].get(),
            default
        )

    def _set_value(self, name, value):
        if name in self.variables:
            self.variables[name].set(str(value))

    def _build_ui(self):
        # Main command bar: keep the primary file actions in one row.
        main_toolbar = ttk.Frame(self)
        main_toolbar.pack(side=tk.TOP, fill=tk.X, padx=6, pady=(6, 2))

        ttk.Button(
            main_toolbar, text="Open", command=self._open_model_file
        ).pack(side=tk.LEFT, padx=(0, 4))
        ttk.Button(
            main_toolbar, text="Save", command=self._export_obj
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            main_toolbar, text="Test Encode", command=self._test_encode_xml
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            main_toolbar, text="Test Decode", command=self._test_decode_model
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            main_toolbar, text="Convert", command=self._export_bw_pack
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            main_toolbar, text="DDS", command=self._load_dds
        ).pack(side=tk.LEFT, padx=4)
        ttk.Button(
            main_toolbar, text="Resource Analysis", command=self._open_assistant_window
        ).pack(side=tk.LEFT, padx=4)

        # AI controls stay at the upper-right corner, separate from resource actions.
        ai_controls = ttk.Frame(main_toolbar)
        ai_controls.pack(side=tk.RIGHT, padx=(8, 0))
        self.ai_toggle_button = ttk.Button(
            ai_controls, text="Start AI", command=self._toggle_ai
        )
        self.ai_toggle_button.pack(side=tk.LEFT, padx=(0, 5))
        self.ai_mode_combo = ttk.Combobox(
            ai_controls, textvariable=self.ai_mode_var,
            values=("Local", "Local + Internet"),
            state="readonly", width=17
        )
        self.ai_mode_combo.pack(side=tk.LEFT, padx=(0, 5))
        self.ai_mode_combo.bind("<<ComboboxSelected>>", self._on_ai_mode_change)
        ttk.Button(
            ai_controls, text="AI Window", command=self._open_ai_window
        ).pack(side=tk.LEFT)

        ttk.Separator(self).pack(side=tk.TOP, fill=tk.X, padx=6, pady=(2, 0))

        # A fixed-width control column and a stretchable viewport column.
        # Grid prevents the OpenGL widget from stealing space from controls.
        root = ttk.Frame(self)
        root.pack(fill=tk.BOTH, expand=True)
        root.grid_rowconfigure(0, weight=1)
        root.grid_columnconfigure(0, weight=0, minsize=360)
        root.grid_columnconfigure(1, weight=1)

        left = ttk.Frame(root, width=360)
        left.grid(row=0, column=0, sticky="ns", padx=(6, 3), pady=6)
        left.grid_propagate(False)

        right = ttk.Frame(root)
        right.grid(row=0, column=1, sticky="nsew", padx=(3, 6), pady=6)
        right.grid_rowconfigure(1, weight=1)
        right.grid_columnconfigure(0, weight=1)

        self._build_controls(left)
        self._build_viewport(right)

    def _build_controls(self, parent):
        # Прокручиваемая область использует стандартный фон Tkinter.
        canvas = tk.Canvas(
            parent,
            highlightthickness=0,
            width=330,
            borderwidth=0
        )

        scrollbar = ttk.Scrollbar(
            parent,
            orient=tk.VERTICAL,
            command=canvas.yview
        )

        controls = ttk.Frame(canvas)

        controls.bind(
            "<Configure>",
            lambda event: canvas.configure(
                scrollregion=canvas.bbox("all")
            )
        )

        self.controls_canvas = canvas
        self.controls_parent = parent
        self.controls_window = canvas.create_window(
            (0, 0),
            window=controls,
            anchor="nw"
        )
        canvas.bind(
            "<Configure>",
            lambda event: canvas.itemconfigure(
                self.controls_window, width=max(1, event.width)
            )
        )

        canvas.configure(yscrollcommand=scrollbar.set)

        canvas.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

        # Scroll the left control column with the mouse wheel.
        # The viewport's own toplevel handler runs first and ignores this area.
        self.bind_all("<MouseWheel>", self._scroll_controls_wheel, add="+")
        self.bind_all("<Button-4>", self._scroll_controls_wheel_linux, add="+")
        self.bind_all("<Button-5>", self._scroll_controls_wheel_linux, add="+")

        self.controls_frame = controls

        self._build_geometry_controls(controls)
        self._build_origin_controls(controls)
        self._build_transform_controls(controls)
        self._build_display_controls(controls)
        self._build_export_controls(controls)
        self._build_dds_controls(controls)

    def _pointer_is_over_controls(self, event):
        try:
            parent = self.controls_parent
            x = event.x_root - parent.winfo_rootx()
            y = event.y_root - parent.winfo_rooty()
            return (
                0 <= x < parent.winfo_width() and
                0 <= y < parent.winfo_height()
            )
        except Exception:
            return False

    def _scroll_controls_wheel(self, event):
        if not self._pointer_is_over_controls(event):
            return None

        delta = getattr(event, "delta", 0)
        if delta:
            # Windows typically reports +/-120; macOS may report smaller steps.
            steps = int(abs(delta) / 120.0)
            if steps < 1:
                steps = 1
            self.controls_canvas.yview_scroll(
                -steps if delta > 0 else steps, "units"
            )
        return "break"

    def _scroll_controls_wheel_linux(self, event):
        if not self._pointer_is_over_controls(event):
            return None

        if event.num == 4:
            self.controls_canvas.yview_scroll(-3, "units")
        elif event.num == 5:
            self.controls_canvas.yview_scroll(3, "units")
        return "break"

    def _section(self, parent, title):
        frame = ttk.LabelFrame(
            parent,
            text=title,
            padding=4
        )

        frame.pack(fill=tk.X, padx=3, pady=2)
        return frame

    def _field(self, parent, label, name, value):
        row = ttk.Frame(parent)
        row.pack(fill=tk.X, pady=1)

        ttk.Label(
            row,
            text=label,
            width=13
        ).pack(side=tk.LEFT)

        variable = self._make_var(name, value)

        entry = ttk.Entry(
            row,
            textvariable=variable,
            width=12
        )

        entry.pack(side=tk.RIGHT, fill=tk.X, expand=True)

        return entry

    def _build_geometry_controls(self, parent):
        frame = self._section(parent, "Geometry")

        ttk.Label(frame, text="Primitive").pack(anchor=tk.W)

        self.geometry_type = tk.StringVar()
        self.geometry_type.set("Cube")

        choices = [
            "Cube",
            "Box",
            "Sphere",
            "Cylinder",
            "Cone",
            "Frustum",
            "Prism",
            "Pyramid",
            "Torus"
        ]

        self.geometry_combo = ttk.Combobox(
            frame,
            textvariable=self.geometry_type,
            values=choices,
            state="readonly"
        )

        self.geometry_combo.pack(fill=tk.X, pady=3)

        self.geometry_combo.bind(
            "<<ComboboxSelected>>",
            lambda event: self._geometry_changed()
        )

        self._field(frame, "Width (m)", "width", 1.0)
        self._field(frame, "Height (m)", "height", 1.0)
        self._field(frame, "Depth (m)", "depth", 1.0)

        ttk.Separator(frame).pack(fill=tk.X, pady=5)

        self._field(frame, "Bottom radius", "radius", 0.5)
        self._field(frame, "Top radius", "top_radius", 0.25)

        self.diameter_label = ttk.Label(
            frame,
            text="Bottom diameter: 1.000 m"
        )
        self.diameter_label.pack(anchor=tk.W, pady=2)

        self.top_diameter_label = ttk.Label(
            frame,
            text="Top diameter: 0.500 m"
        )
        self.top_diameter_label.pack(anchor=tk.W, pady=2)

        self._field(frame, "Segments", "segments", 32)
        self._field(frame, "Rings", "rings", 16)
        self._field(frame, "Polygon sides", "sides", 6)

        ttk.Button(
            frame,
            text="Update Geometry",
            command=self._update_geometry
        ).pack(fill=tk.X, pady=5)

        ttk.Button(
            frame,
            text="Calculate Dimensions",
            command=self._update_dimension_labels
        ).pack(fill=tk.X)

    def _geometry_changed(self):
        kind = self.geometry_type.get().lower()

        if kind in ("sphere", "cylinder", "cone", "frustum",
                    "prism", "pyramid", "torus"):
            self._set_value("radius", 0.5)

        if kind in ("cube", "box"):
            self._set_value("width", 1.0)
            self._set_value("height", 1.0)
            self._set_value("depth", 1.0)

        self._update_dimension_labels()

    def _update_dimension_labels(self):
        radius = self._get_value("radius", 0.5)
        top_radius = self._get_value("top_radius", 0.25)

        self.diameter_label.configure(
            text="Bottom diameter: %.3f m" % (radius * 2.0)
        )

        self.top_diameter_label.configure(
            text="Top diameter: %.3f m" % (top_radius * 2.0)
        )

    def _build_origin_controls(self, parent):
        frame = self._section(parent, "Origin Position (Coordinate Origin)")

        ttk.Label(frame, text="Coordinate origin").pack(anchor=tk.W)
        self.origin_var = tk.StringVar()
        self.origin_var.set("Middle Center")
        self.origin_combo = ttk.Combobox(
            frame,
            textvariable=self.origin_var,
            values=("Bottom Center", "Middle Center", "Top Center"),
            state="readonly"
        )
        self.origin_combo.pack(fill=tk.X, pady=3)

        ttk.Button(
            frame,
            text="Apply Origin",
            command=self._apply_origin
        ).pack(fill=tk.X, pady=2)

        ttk.Label(
            frame,
            text="X/Z: model centre; Y = 0: selected height",
            wraplength=270
        ).pack(anchor=tk.W, pady=(1, 2))

    def _build_transform_controls(self, parent):
        frame = self._section(parent, "Position (metres)")

        self._field(frame, "Position X", "pos_x", 0.0)
        self._field(frame, "Position Y", "pos_y", 0.0)
        self._field(frame, "Position Z", "pos_z", 0.0)

        ttk.Button(
            frame,
            text="Apply Position",
            command=self._apply_position
        ).pack(fill=tk.X, pady=4)

        ttk.Button(
            frame,
            text="Center Model",
            command=self._center_model
        ).pack(fill=tk.X)

        ttk.Label(frame, text="Rotate model (90 degrees)").pack(
            anchor=tk.W, pady=(7, 2)
        )
        rotation_row = ttk.Frame(frame)
        rotation_row.pack(fill=tk.X)
        for label, axis, degrees in (
            ("X -", "x", -90), ("X +", "x", 90)
        ):
            ttk.Button(
                rotation_row, text=label,
                command=lambda a=axis, d=degrees: self._rotate_model(a, d)
            ).pack(side=tk.LEFT, expand=True, fill=tk.X, padx=1)

    def _build_display_controls(self, parent):
        frame = self._section(parent, "Display")

        self.wireframe_var = tk.BooleanVar()
        self.wireframe_var.set(False)

        ttk.Checkbutton(
            frame,
            text="Wireframe",
            variable=self.wireframe_var,
            command=self._toggle_wireframe
        ).pack(anchor=tk.W)

        self.culling_var = tk.BooleanVar()
        self.culling_var.set(True)
        ttk.Checkbutton(
            frame,
            text="Backface Culling",
            variable=self.culling_var,
            command=self._toggle_backface_culling
        ).pack(anchor=tk.W)

        self.grid_var = tk.BooleanVar()
        self.grid_var.set(True)

        ttk.Checkbutton(
            frame,
            text="Grid",
            variable=self.grid_var,
            command=self._toggle_grid
        ).pack(anchor=tk.W)

        self.axes_var = tk.BooleanVar()
        self.axes_var.set(True)

        ttk.Checkbutton(
            frame,
            text="Axes",
            variable=self.axes_var,
            command=self._toggle_axes
        ).pack(anchor=tk.W)

        ttk.Button(
            frame,
            text="Validate Geometry",
            command=self._validate_geometry
        ).pack(fill=tk.X, pady=3)

        ttk.Button(
            frame,
            text="Choose Object Colour",
            command=self._choose_colour
        ).pack(fill=tk.X, pady=3)

        colour_frame = ttk.Frame(frame)
        colour_frame.pack(fill=tk.X, pady=3)
        ttk.Label(colour_frame, text="RGB").grid(row=0, column=0, sticky=tk.W)
        self.rgb_var = tk.StringVar()
        self.rgb_var.set("166, 191, 242")
        self.rgb_entry = ttk.Entry(colour_frame, textvariable=self.rgb_var)
        self.rgb_entry.grid(row=0, column=1, sticky=tk.EW, padx=3)
        ttk.Label(colour_frame, text="HEX").grid(row=1, column=0, sticky=tk.W)
        self.hex_var = tk.StringVar()
        self.hex_var.set("#A6BFF2")
        self.hex_entry = ttk.Entry(colour_frame, textvariable=self.hex_var)
        self.hex_entry.grid(row=1, column=1, sticky=tk.EW, padx=3)
        colour_frame.columnconfigure(1, weight=1)
        self.colour_swatch = tk.Label(
            colour_frame, text="      ", background="#A6BFF2",
            relief=tk.SUNKEN, borderwidth=1
        )
        self.colour_swatch.grid(row=0, column=2, rowspan=2, padx=4, sticky="ns")
        self.rgb_entry.bind("<Return>", self._rgb_entry_changed)
        self.rgb_entry.bind("<FocusOut>", self._rgb_entry_changed)
        self.hex_entry.bind("<Return>", self._hex_entry_changed)
        self.hex_entry.bind("<FocusOut>", self._hex_entry_changed)

        self._field(frame, "Alpha (0-1)", "alpha", 1.0)

        ttk.Button(
            frame,
            text="Apply Alpha",
            command=self._apply_alpha
        ).pack(fill=tk.X)

        ttk.Button(
            frame,
            text="Reset Camera",
            command=self._reset_camera
        ).pack(fill=tk.X, pady=3)

        ttk.Button(
            frame,
            text="Fit Model",
            command=self._fit_model
        ).pack(fill=tk.X)

        ttk.Button(
            frame,
            text="Front View",
            command=self._view_front
        ).pack(fill=tk.X, pady=2)

        ttk.Button(
            frame,
            text="Side View",
            command=self._view_side
        ).pack(fill=tk.X)

        ttk.Button(
            frame,
            text="Top View",
            command=self._view_top
        ).pack(fill=tk.X, pady=2)

    def _build_export_controls(self, parent):
        frame = self._section(parent, "Import / Export")

        ttk.Button(
            frame,
            text="Import OBJ",
            command=self._import_obj
        ).pack(fill=tk.X, pady=2)

        ttk.Button(
            frame,
            text="Export OBJ",
            command=self._export_obj
        ).pack(fill=tk.X, pady=2)

        ttk.Button(
            frame,
            text="Import primitives_processed",
            command=self._import_primitives
        ).pack(fill=tk.X, pady=2)

        ttk.Separator(frame).pack(fill=tk.X, pady=5)

        ttk.Button(
            frame,
            text="Export BW Pack",
            command=self._export_bw_pack
        ).pack(fill=tk.X, pady=2)

        ttk.Button(
            frame,
            text="Export BW/Core Pack",
            command=self._export_bw_core_pack
        ).pack(fill=tk.X, pady=2)

    def _build_dds_controls(self, parent):
        frame = self._section(parent, "Texture DDS")

        ttk.Button(
            frame,
            text="Load DDS",
            command=self._load_dds
        ).pack(fill=tk.X, pady=2)

        ttk.Button(
            frame,
            text="Export DDS",
            command=self._export_dds
        ).pack(fill=tk.X, pady=2)

        self.dds_info = ttk.Label(
            frame,
            text="No DDS loaded",
            wraplength=250
        )

        self.dds_info.pack(fill=tk.X, pady=3)

        ttk.Separator(frame).pack(fill=tk.X, pady=5)

        ttk.Label(
            frame,
            text="Batch optimization preserves source files and skips special/unknown maps.",
            wraplength=270,
            justify=tk.LEFT
        ).pack(fill=tk.X, pady=(2, 4))

        ttk.Button(
            frame,
            text="Optimize DDS Folder...",
            command=self._open_dds_batch_optimizer
        ).pack(fill=tk.X, pady=2)

    def _open_dds_batch_optimizer(self):
        try:
            from includes.dds_batch_dialog import DDSBatchOptimizerDialog
            includes_dir = os.path.join(
                os.path.dirname(os.path.abspath(__file__)), "includes"
            )
            DDSBatchOptimizerDialog(self, includes_dir, LOGGER)
        except Exception as error:
            LOGGER.exception("Could not open DDS batch optimizer")
            messagebox.showerror(
                "DDS Batch Optimization",
                "Could not open DDS optimizer. See TEMP/editor.log.\\n\\n%s" % error,
                parent=self
            )

    # --------------------------------------------------------
    # Viewport
    # --------------------------------------------------------

    def _build_viewport(self, parent):
        toolbar = ttk.Frame(parent)
        toolbar.pack(fill=tk.X)

        ttk.Label(
            toolbar,
            text="3D Preview"
        ).pack(side=tk.LEFT, padx=5)

        self.viewport_status = ttk.Label(
            toolbar,
            text="Waiting for model"
        )
        self.viewport_status.pack(side=tk.RIGHT, padx=5)

        # Кнопка вращения остаётся отдельной, а регулятор собран
        # в собственную панель, чтобы его ширина не зависела от соседних виджетов.
        self.orbit_button = ttk.Button(
            toolbar,
            text="Start Orbit",
            command=self._toggle_orbit
        )
        self.orbit_button.pack(side=tk.RIGHT, padx=5)

        # Скорость можно менять до запуска и прямо во время вращения.
        # ttk.Scale использует текущую тему Windows и заметнее стандартного tk.Scale.
        orbit_speed_panel = ttk.Frame(toolbar)
        orbit_speed_panel.pack(side=tk.RIGHT, padx=(2, 5))

        self.orbit_speed_var = tk.IntVar()
        self.orbit_speed_var.set(20)

        self.orbit_speed_scale = ttk.Scale(
            orbit_speed_panel,
            from_=10,
            to=40,
            orient=tk.HORIZONTAL,
            variable=self.orbit_speed_var,
            length=130,
            command=self._set_orbit_speed
        )
        self.orbit_speed_scale.pack(side=tk.LEFT, padx=(2, 5))

        self.orbit_speed_label = ttk.Label(
            orbit_speed_panel,
            text="20 deg/s",
            width=9,
            anchor=tk.W
        )
        self.orbit_speed_label.pack(side=tk.LEFT)

        if OPENGL_AVAILABLE:
            try:
                self.viewport = BigWorldViewport(
                    parent,
                    width=640,
                    height=480
                )

                self.viewport.pack(
                    fill=tk.BOTH,
                    expand=True,
                    pady=5
                )

            except Exception as error:

                LOGGER.exception("Editor operation failed")
                self.viewport = None

                ttk.Label(
                    parent,
                    text="OpenGL initialization failed: %s" % error
                ).pack(fill=tk.BOTH, expand=True)

        else:
            self.viewport = None

            ttk.Label(
                parent,
                text=(
                    "3D preview is unavailable.\n\n"
                    "Install PyOpenGL and pyopengltk."
                ),
                justify=tk.CENTER
            ).pack(fill=tk.BOTH, expand=True)

        self.model_info = ttk.Label(
            parent,
            text="No model",
            justify=tk.LEFT
        )

        self.model_info.pack(fill=tk.X, pady=5)

    # --------------------------------------------------------
    # Geometry operations
    # --------------------------------------------------------

    def _collect_geometry_values(self):
        values = {}

        for name in (
            "width",
            "height",
            "depth",
            "radius",
            "top_radius",
            "segments",
            "rings",
            "sides"
        ):
            values[name] = self._get_value(name)

        return values

    def _create_initial_mesh(self):
        self._update_geometry()

    def _update_geometry(self):
        try:
            kind = self.geometry_type.get()
            values = self._collect_geometry_values()

            mesh = create_geometry(kind, values)
            self.source_mesh = clone_mesh(mesh)
            self._rebuild_mesh_from_source()
            mesh = self.mesh

            if self.viewport is not None:
                self.viewport.set_mesh(mesh)

            self._update_dimension_labels()
            self._update_model_info()

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Geometry error",
                str(error),
                parent=self
            )

    def _apply_origin(self):
        if self.source_mesh is None:
            return

        try:
            self._rebuild_mesh_from_source()
            if self.viewport is not None:
                self.viewport.set_mesh(self.mesh, auto_center=False)
            self._update_model_info()
        except Exception as error:
            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Origin error",
                str(error),
                parent=self
            )

    def _rebuild_mesh_from_source(self):
        if self.source_mesh is None:
            self.mesh = None
            return
        base = apply_mesh_origin(clone_mesh(self.source_mesh), self.origin_var.get())
        self.mesh = transform_mesh(
            base,
            offset_x=self._get_value("pos_x"),
            offset_y=self._get_value("pos_y"),
            offset_z=self._get_value("pos_z")
        )
        if self.viewport is not None:
            self.viewport.set_mesh(self.mesh, auto_center=False)

    def _apply_position(self):
        if self.source_mesh is None:
            return
        self._rebuild_mesh_from_source()
        self._update_model_info()

    def _center_model(self):
        if self.source_mesh is None:
            return
        # Center means selected Origin at world (0, 0, 0), not geometric Y centre.
        self._set_value("pos_x", 0.0)
        self._set_value("pos_y", 0.0)
        self._set_value("pos_z", 0.0)
        self._rebuild_mesh_from_source()
        self._update_model_info()

    def _update_model_info(self):
        if self.mesh is None:
            self.model_info.configure(text="No model")
            return

        dimensions = self.mesh.dimensions()
        minimum, maximum = self.mesh.bounds()

        text = (
            "Object: %s | Vertices: %d | Triangles: %d\n"
            "Dimensions: X %.3f m | Y %.3f m | Z %.3f m\n"
            "Bounds: Min (%.3f, %.3f, %.3f) | "
            "Max (%.3f, %.3f, %.3f)"
        ) % (
            self.mesh.name,
            self.mesh.vertex_count(),
            self.mesh.triangle_count(),
            dimensions[0],
            dimensions[1],
            dimensions[2],
            minimum[0],
            minimum[1],
            minimum[2],
            maximum[0],
            maximum[1],
            maximum[2]
        )

        self.model_info.configure(text=text)

        if self.viewport is not None:
            self.viewport_status.configure(
                text="%d vertices / %d triangles" %
                (
                    self.mesh.vertex_count(),
                    self.mesh.triangle_count()
                )
            )

    # --------------------------------------------------------
    # Display operations
    # --------------------------------------------------------

    def _validate_geometry(self):
        if self.mesh is None:
            return
        report = validate_mesh_geometry(self.mesh, repair_winding=False)
        message = (
            "Vertices: %(vertices)d\nTriangles: %(triangles)d\n"
            "Invalid indices: %(invalid_indices)d\n"
            "Degenerate faces: %(degenerate_faces)d\n"
            "Non-finite vertices: %(non_finite_vertices)d\n\n"
            "Valid: %(valid)s"
        ) % report
        if report["valid"]:
            messagebox.showinfo("Geometry validation", message, parent=self)
        else:
            messagebox.showwarning("Geometry validation", message, parent=self)

    def _toggle_wireframe(self):
        if self.viewport is not None:
            self.viewport.set_wireframe(
                self.wireframe_var.get()
            )

    def _toggle_backface_culling(self):
        if self.viewport is not None:
            self.viewport.set_backface_culling(self.culling_var.get())

    def _toggle_grid(self):
        if self.viewport is not None:
            self.viewport.set_grid(
                self.grid_var.get()
            )

    def _toggle_axes(self):
        if self.viewport is not None:
            self.viewport.set_axes(
                self.axes_var.get()
            )

    def _choose_colour(self):
        if self.viewport is None:
            return

        result = colorchooser.askcolor(
            title="Object colour",
            parent=self
        )

        if not result or not result[0]:
            return

        rgb = result[0]

        self._apply_rgb_colour(
            int(round(rgb[0])), int(round(rgb[1])), int(round(rgb[2]))
        )

    def _apply_alpha(self):
        if self.viewport is not None:
            self.viewport.set_alpha(self._get_value("alpha", 1.0))

    def _apply_rgb_colour(self, red, green, blue):
        colour = "#%02X%02X%02X" % (red, green, blue)
        self.rgb_var.set("%d, %d, %d" % (red, green, blue))
        self.hex_var.set(colour)
        self.colour_swatch.configure(background=colour)
        if self.viewport is not None:
            self.viewport.set_color((
                red / 255.0, green / 255.0, blue / 255.0
            ))

    def _rgb_entry_changed(self, event=None):
        try:
            raw = self.rgb_var.get().strip().lower()
            if raw.startswith("rgb(") and raw.endswith(")"):
                raw = raw[4:-1]
            values = [int(part.strip()) for part in raw.split(",")]
            if len(values) != 3 or any(v < 0 or v > 255 for v in values):
                raise ValueError("RGB values must be between 0 and 255.")
            self._apply_rgb_colour(values[0], values[1], values[2])
        except Exception:
            self.bell()

    def _hex_entry_changed(self, event=None):
        try:
            raw = self.hex_var.get().strip().lstrip("#")
            if len(raw) != 6:
                raise ValueError("HEX must contain six digits.")
            int(raw, 16)
            self._apply_rgb_colour(
                int(raw[0:2], 16), int(raw[2:4], 16), int(raw[4:6], 16)
            )
        except Exception:
            self.bell()

    def _rotate_model(self, axis, degrees):
        if self.viewport is not None:
            self.viewport.rotate_model(axis, degrees)

    def _set_orbit_speed(self, value):
        speed = int(round(safe_float(value, 20.0)))
        self.orbit_speed_label.configure(text="%d deg/s" % speed)
        if self.viewport is not None:
            self.viewport.set_orbit_speed(speed)

    def _toggle_orbit(self):
        if self.viewport is None:
            return

        if self.viewport._orbiting:
            self.viewport.stop_orbit()
            self.orbit_button.configure(text="Start Orbit")
        else:
            # Перед запуском передаём актуальное значение ползунка.
            self._set_orbit_speed(self.orbit_speed_var.get())
            self.viewport.start_orbit()
            self.orbit_button.configure(text="Stop Orbit")

    def _reset_camera(self):
        if self.viewport is not None:
            self.viewport.reset_camera()

    def _fit_model(self):
        if self.viewport is not None:
            self.viewport.fit_mesh()

    def _view_front(self):
        if self.viewport is not None:
            self.viewport.view_front()

    def _view_side(self):
        if self.viewport is not None:
            self.viewport.view_side()

    def _view_top(self):
        if self.viewport is not None:
            self.viewport.view_top()

    # --------------------------------------------------------
    # Temporary working projects and resource opening
    # --------------------------------------------------------

    def _project_root(self):
        """Return the editor TEMP/Projects directory, creating it when needed."""
        base_dir = os.path.dirname(os.path.abspath(__file__))
        projects_dir = os.path.join(base_dir, "TEMP", "Projects")
        if not os.path.isdir(projects_dir):
            os.makedirs(projects_dir)
        return projects_dir

    def _create_working_project(self, source_path, asset_type):
        """
        Create an isolated project and copy only the selected source file.
        Dependencies are staged later after their references are discovered.
        """
        source_path = os.path.abspath(source_path)
        source_dir = os.path.dirname(source_path)
        source_name = os.path.basename(source_path)
        stamp = time.strftime("%Y%m%d_%H%M%S")
        project_name = os.path.splitext(source_name)[0]
        project_name = project_name.replace(" ", "_")
        root = self._project_root()
        project_dir = os.path.join(
            root, "%s_%s" % (project_name, stamp)
        )
        suffix = 1
        while os.path.exists(project_dir):
            project_dir = os.path.join(
                root, "%s_%s_%d" % (project_name, stamp, suffix)
            )
            suffix += 1

        original_dir = os.path.join(project_dir, "Original")
        decoded_dir = os.path.join(project_dir, "Decoded")
        resources_dir = os.path.join(project_dir, "Resources")
        modified_dir = os.path.join(project_dir, "Modified")
        cache_dir = os.path.join(project_dir, "Cache")

        os.makedirs(project_dir)
        for folder in (decoded_dir, resources_dir, modified_dir, cache_dir):
            os.makedirs(folder)

        # Copy only the file explicitly selected by the user. Other resources
        # are staged later, one at a time, when dependency analysis discovers
        # an actual reference to them. Never mirror the whole source directory.
        os.makedirs(original_dir)
        staged_entry = os.path.join(original_dir, source_name)
        shutil.copy2(source_path, staged_entry)

        manifest = {
            "project_name": project_name,
            "asset_type": asset_type,
            "source_file": source_path,
            "created": stamp,
            "working_entry": staged_entry,
            "staged_resources": [
                {
                    "source": source_path,
                    "working_copy": staged_entry,
                    "resource_type": os.path.splitext(source_name)[1].lower(),
                    "status": "copied",
                    "decode_status": "not_started",
                    "discovery": "user_selected"
                }
            ],
            "dependency_scan_status": "pending",
            "folders": {
                "original": original_dir,
                "decoded": decoded_dir,
                "resources": resources_dir,
                "modified": modified_dir,
                "cache": cache_dir
            },
            "decode_status": "pending",
            "notes": [
                "Original game files are never edited by the working project.",
                "Only the selected file is copied initially; dependencies are staged on demand.",
                "Decoded and modified resources are stored separately.",
                "Dependency discovery and decoding are performed incrementally."
            ]
        }
        manifest_path = os.path.join(project_dir, "project_manifest.json")
        handle = open(manifest_path, "wb")
        try:
            handle.write(json.dumps(
                manifest, indent=4, sort_keys=True
            ).encode("utf-8"))
        finally:
            handle.close()

        LOGGER.info(
            "Working project created: %s (source: %s)",
            project_dir, source_path
        )
        return project_dir, staged_entry

    def _decode_project_entry(self, project_dir, staged_entry):
        """Queue decoding; the GUI thread never decodes resources itself."""
        if os.path.splitext(staged_entry)[1].lower() != ".model":
            return {"status": "UNSUPPORTED"}
        if self.orchestrator is None or not self.orchestrator.is_alive():
            raise RuntimeError("Task orchestrator is not available")
        decoded_path = os.path.join(
            project_dir, "Decoded",
            os.path.basename(staged_entry) + ".json"
        )
        task_id = self.orchestrator.submit({
            "operation": "DECODE",
            "source_path": staged_entry,
            "destination_path": decoded_path
        })
        self._pending_model_open = {
            "project_dir": project_dir,
            "source_path": staged_entry,
            "original_path": None,
            "decoded_path": decoded_path,
            "task_id": task_id
        }
        return {"status": "QUEUED", "task_id": task_id, "path": decoded_path}

    def _write_decode_manifest(self, pending, result):
        manifest_path = os.path.join(
            pending["project_dir"], "project_manifest.json"
        )
        with open(manifest_path, "rb") as handle:
            manifest = json.loads(handle.read().decode("utf-8"))
        for resource in manifest.get("staged_resources", []):
            if resource.get("working_copy") == pending["source_path"]:
                resource["decode_status"] = (
                    "success" if result.get("status") == "SUCCESS" else "error"
                )
                if result.get("status") == "SUCCESS":
                    resource["decoded_file"] = pending["decoded_path"]
                    details = result.get("details") or {}
                    resource["decoded_format"] = details.get("format")
                    resource["decoded_size"] = details.get("decoded_size")
                else:
                    resource["decode_error"] = result.get("message")
                break
        manifest["decode_status"] = (
            "success" if result.get("status") == "SUCCESS" else "error"
        )
        manifest["dependency_scan_status"] = "not_started"
        temporary_manifest = manifest_path + ".tmp"
        with open(temporary_manifest, "wb") as handle:
            handle.write(json.dumps(
                manifest, indent=4, sort_keys=True
            ).encode("utf-8"))
        if os.path.exists(manifest_path):
            os.remove(manifest_path)
        os.rename(temporary_manifest, manifest_path)

    def _log_worker_result(self, result):
        status = result.get("status", "ERROR")
        operation = result.get("operation", "UNKNOWN")
        source_file = result.get("source_file", "<unknown>")
        if status == "SUCCESS":
            LOGGER.info(
                "Worker %s succeeded for %s: %s",
                operation, source_file, result.get("message", "")
            )
        elif status == "WARNING":
            LOGGER.warning(
                "Worker %s warning for %s: %s",
                operation, source_file, result.get("message", "")
            )
        else:
            LOGGER.error(
                "Worker %s %s for %s | code=%s | type=%s | message=%s\n%s",
                operation, status, source_file,
                result.get("error_code"), result.get("error_type"),
                result.get("message"), result.get("traceback") or result.get("details") or ""
            )

    def _poll_orchestrator_events(self):
        """Read background events on the Tk main thread and own all logging."""
        try:
            if self.orchestrator is None:
                return
            events = self.orchestrator.get_events()
            for event in events:
                event_type = event.get("event")
                if event_type == "TASK_QUEUED":
                    LOGGER.info(
                        "Task queued: %s (%s)",
                        event.get("task_id"), event.get("operation")
                    )
                elif event_type == "TASK_STARTED":
                    LOGGER.info(
                        "Task started: %s (%s)",
                        event.get("task_id"), event.get("operation")
                    )
                    if self._pending_model_open and self._pending_model_open.get("task_id") == event.get("task_id"):
                        self.viewport_status.configure(text="Decoding model resource...")
                    if self._pending_obj_import and self._pending_obj_import.get("task_id") == event.get("task_id"):
                        self.viewport_status.configure(text="Reading OBJ geometry...")
                    if self._pending_obj_export and self._pending_obj_export.get("task_id") == event.get("task_id"):
                        self.viewport_status.configure(text="Writing OBJ geometry...")
                elif event_type == "TASK_RESULT":
                    result = event.get("result") or {}
                    self._log_worker_result(result)

                    obj_import_pending = self._pending_obj_import
                    if obj_import_pending and obj_import_pending.get("task_id") == event.get("task_id"):
                        self._pending_obj_import = None
                        if result.get("status") == "SUCCESS":
                            try:
                                with io.open(obj_import_pending["decoded_path"], "r", encoding="utf-8") as handle:
                                    obj_document = json.load(handle)
                                staged_dependencies = self._stage_obj_dependencies(
                                    obj_document, obj_import_pending["original_path"],
                                    obj_import_pending["project_dir"]
                                )
                                LOGGER.info("Staged %d OBJ dependencies", len(staged_dependencies))
                                loaded_mesh = clone_mesh(self._obj_document_to_mesh(obj_document))
                                self.current_project = obj_import_pending["project_dir"]
                                self.current_source_file = obj_import_pending["original_path"]
                                self.source_path = obj_import_pending["source_path"]
                                self.source_mesh = loaded_mesh
                                self._rebuild_mesh_from_source()
                                if self.viewport is not None:
                                    self.viewport.set_mesh(self.mesh, auto_center=False)
                                self._update_model_info()
                                self.viewport_status.configure(text="OBJ import complete")
                                messagebox.showinfo(
                                    "OBJ Import",
                                    "OBJ model imported successfully.\n\nProject:\n%s\n\nDecoded scene:\n%s"
                                    % (obj_import_pending["project_dir"], obj_import_pending["decoded_path"]),
                                    parent=self
                                )
                            except Exception as error:
                                LOGGER.exception("Could not load OBJ worker scene data")
                                self.viewport_status.configure(text="OBJ import failed")
                                messagebox.showerror(
                                    "OBJ Import Error", str(error), parent=self
                                )
                        else:
                            self.viewport_status.configure(text="OBJ import failed")
                            messagebox.showerror(
                                "OBJ Import Error",
                                "The OBJ worker could not import the selected file.\n\n"
                                "Status: %s\nCode: %s\nError: %s\n\nSee TEMP/editor.log for details."
                                % (result.get("status"), result.get("error_code"), result.get("message")),
                                parent=self
                            )

                    obj_export_pending = self._pending_obj_export
                    if obj_export_pending and obj_export_pending.get("task_id") == event.get("task_id"):
                        self._pending_obj_export = None
                        if result.get("status") == "SUCCESS":
                            details = result.get("details") or {}
                            mtl_path = details.get("mtl_path")
                            message = "OBJ file saved:\n%s" % obj_export_pending["destination_path"]
                            if mtl_path:
                                message += "\n\nMaterial library:\n%s" % mtl_path
                            self.viewport_status.configure(text="OBJ export complete")
                            messagebox.showinfo("Export OBJ", message, parent=self)
                        else:
                            self.viewport_status.configure(text="OBJ export failed")
                            messagebox.showerror(
                                "Export OBJ Error",
                                "The OBJ worker could not export the current scene.\n\n"
                                "Status: %s\nCode: %s\nError: %s\n\nSee TEMP/editor.log for details."
                                % (result.get("status"), result.get("error_code"), result.get("message")),
                                parent=self
                            )

                    encode_pending = self._pending_encode
                    if encode_pending and encode_pending.get("task_id") == event.get("task_id"):
                        self._pending_encode = None
                        if result.get("status") == "SUCCESS":
                            self.viewport_status.configure(text="PackedSection test encode complete")
                            messagebox.showinfo(
                                "Test Encode",
                                "PackedSection file created and XML round-trip check passed.\n\n"
                                "Output:\n%s\n\n"
                                "Note: this experimental encoder has only passed its own "
                                "round-trip check; it has not yet been verified in the game client."
                                % encode_pending["destination_path"],
                                parent=self
                            )
                        else:
                            self.viewport_status.configure(text="PackedSection test encode failed")
                            messagebox.showerror(
                                "Test Encode Error",
                                "The XML file could not be encoded.\n\n"
                                "Status: %s\nCode: %s\nError: %s\n\n"
                                "See TEMP/editor.log for details."
                                % (
                                    result.get("status"),
                                    result.get("error_code"),
                                    result.get("message")
                                ),
                                parent=self
                            )
                    decode_test_pending = self._pending_test_decode
                    if decode_test_pending and decode_test_pending.get("task_id") == event.get("task_id"):
                        self._pending_test_decode = None
                        if result.get("status") == "SUCCESS":
                            self.viewport_status.configure(text="Test decode complete")
                            messagebox.showinfo(
                                "Test Decode",
                                "Binary resource decoded to typed JSON and validated.\n\n"
                                "Source:\n%s\n\nDecoded typed JSON:\n%s\n\n"
                                "The JSON preserves typed values and original bytes for unknown fields."
                                % (
                                    decode_test_pending["source_path"],
                                    decode_test_pending["destination_path"]
                                ),
                                parent=self
                            )
                        else:
                            self.viewport_status.configure(text="Test decode failed")
                            messagebox.showerror(
                                "Test Decode Error",
                                "The selected binary file could not be decoded.\n\n"
                                "Status: %s\nCode: %s\nError: %s\n\n"
                                "See TEMP/editor.log for details."
                                % (
                                    result.get("status"),
                                    result.get("error_code"),
                                    result.get("message")
                                ),
                                parent=self
                            )
                    pending = self._pending_model_open
                    if pending and pending.get("task_id") == event.get("task_id"):
                        try:
                            self._write_decode_manifest(pending, result)
                        except Exception:
                            LOGGER.exception("Failed to update project manifest")
                        if result.get("status") == "SUCCESS":
                            self.current_project = pending["project_dir"]
                            self.current_source_file = pending.get("original_path")
                            self.source_path = pending["source_path"]
                            self.mesh = None
                            self.source_mesh = None
                            if self.viewport is not None:
                                self.viewport.set_mesh(None)
                            self._update_model_info()
                            self.viewport_status.configure(text="BigWorld resource decoded")
                            messagebox.showinfo(
                                "BigWorld Model",
                                "Temporary project created and selected .model decoded.\n\n"
                                "Project:\n%s\n\nDecoded file:\n%s\n\n"
                                "Dependency discovery and geometry loading are not implemented yet."
                                % (pending["project_dir"], pending["decoded_path"]),
                                parent=self
                            )
                        else:
                            self.viewport_status.configure(text="Model decoding failed")
                            messagebox.showerror(
                                "Model Processing Error",
                                "The selected resource could not be decoded.\n\n"
                                "File: %s\nStatus: %s\nCode: %s\nError: %s\n\n"
                                "Full details were written to TEMP/editor.log."
                                % (
                                    result.get("source_file"),
                                    result.get("status"),
                                    result.get("error_code"),
                                    result.get("message")
                                ),
                                parent=self
                            )
                        self._pending_model_open = None
                elif event_type == "ORCHESTRATOR_FATAL":
                    LOGGER.critical(
                        "Orchestrator fatal error | %s | %s\n%s",
                        event.get("error_type"),
                        event.get("message"),
                        event.get("traceback", "")
                    )
                    self.viewport_status.configure(text="Background manager failed")
                    messagebox.showerror(
                        "Background Processing Failure",
                        "The task orchestrator encountered an internal error.\n"
                        "The editor will remain open. See TEMP/editor.log.",
                        parent=self
                    )
            if not self.orchestrator.is_alive():
                if not self._orchestrator_dead_reported:
                    LOGGER.critical(
                        "Task orchestrator thread stopped unexpectedly"
                    )
                    self._orchestrator_dead_reported = True
                    self.viewport_status.configure(text="Background manager stopped")
                # Keep draining worker results even if the manager thread died.
                if self.orchestrator.is_idle():
                    self.orchestrator = None
                    return
        except Exception:
            LOGGER.exception("Error while receiving orchestrator events")
        try:
            if self.winfo_exists():
                self._orchestrator_poll_id = self.after(
                    100, self._poll_orchestrator_events
                )
        except Exception:
            LOGGER.exception("Could not reschedule orchestrator event polling")

    def _test_encode_xml(self):
        """Select a decoded XML resource and create a neighbouring .model test file."""
        if (self._pending_encode is not None or
                self._pending_test_decode is not None or
                self._pending_model_open is not None):
            messagebox.showwarning(
                "Background Processing",
                "Wait for the current background task to finish before starting Test Encode.",
                parent=self
            )
            return
        if self.orchestrator is None or not self.orchestrator.is_alive():
            messagebox.showerror(
                "Test Encode",
                "The background task manager is not available.",
                parent=self
            )
            return

        source_path = filedialog.askopenfilename(
            parent=self,
            title="Select decoded XML for test encoding",
            filetypes=[
                ("Decoded XML files", "*.xml"),
                ("All files", "*.*")
            ]
        )
        if not source_path:
            return

        source_name = os.path.basename(source_path)
        if source_name.lower().endswith(".model.xml"):
            output_name = source_name[:-4]
        else:
            output_name = os.path.splitext(source_name)[0] + ".model"
        destination_path = os.path.join(
            os.path.dirname(os.path.abspath(source_path)), output_name
        )

        if os.path.abspath(source_path) == os.path.abspath(destination_path):
            messagebox.showerror(
                "Test Encode",
                "The output path would overwrite the selected XML source.",
                parent=self
            )
            return
        if os.path.exists(destination_path):
            overwrite = messagebox.askyesno(
                "Overwrite test file?",
                "The output file already exists:\n\n%s\n\nReplace it?"
                % destination_path,
                parent=self
            )
            if not overwrite:
                return

        try:
            task_id = self.orchestrator.submit({
                "operation": "ENCODE",
                "source_path": os.path.abspath(source_path),
                "destination_path": destination_path
            })
            self._pending_encode = {
                "task_id": task_id,
                "source_path": os.path.abspath(source_path),
                "destination_path": destination_path
            }
            self.viewport_status.configure(text="Encoding PackedSection test file...")
            LOGGER.info(
                "Test encode queued: %s | output: %s | task: %s",
                source_path, destination_path, task_id
            )
        except Exception as error:
            LOGGER.exception("Could not queue PackedSection test encode")
            messagebox.showerror(
                "Test Encode",
                str(error),
                parent=self
            )

    def _test_decode_model(self):
        """Select a binary .model file and create its decoded .model.xml beside it."""
        if (self._pending_encode is not None or
                self._pending_test_decode is not None or
                self._pending_model_open is not None):
            messagebox.showwarning(
                "Background Processing",
                "Wait for the current background task to finish before starting Test Decode.",
                parent=self
            )
            return
        if self.orchestrator is None or not self.orchestrator.is_alive():
            messagebox.showerror(
                "Test Decode",
                "The background task manager is not available.",
                parent=self
            )
            return

        source_path = filedialog.askopenfilename(
            parent=self,
            title="Select binary .model file for decoding",
            filetypes=[
                ("BigWorld model files", "*.model"),
                ("All files", "*.*")
            ]
        )
        if not source_path:
            return

        source_path = os.path.abspath(source_path)
        destination_path = source_path + ".json"
        if os.path.exists(destination_path):
            overwrite = messagebox.askyesno(
                "Overwrite decoded XML?",
                "The decoded XML file already exists:\n\n%s\n\nReplace it?"
                % destination_path,
                parent=self
            )
            if not overwrite:
                return

        try:
            task_id = self.orchestrator.submit({
                "operation": "DECODE",
                "source_path": source_path,
                "destination_path": destination_path
            })
            self._pending_test_decode = {
                "task_id": task_id,
                "source_path": source_path,
                "destination_path": destination_path
            }
            self.viewport_status.configure(text="Decoding test .model file...")
            LOGGER.info(
                "Test decode queued: %s | output: %s | task: %s",
                source_path, destination_path, task_id
            )
        except Exception as error:
            LOGGER.exception("Could not queue Test Decode")
            messagebox.showerror(
                "Test Decode",
                str(error),
                parent=self
            )

    def _open_model_file(self):
        """Open a BigWorld .model asset or import an auxiliary OBJ file."""
        if self._pending_model_open is not None:
            messagebox.showwarning(
                "Background Processing",
                "The previous model is still being processed. Please wait for its result.",
                parent=self
            )
            return
        path = filedialog.askopenfilename(
            parent=self,
            title="Open Model",
            filetypes=[
                ("Supported model files", "*.model *.obj"),
                ("BigWorld Model", "*.model"),
                ("Wavefront OBJ", "*.obj"),
                ("All files", "*.*")
            ]
        )
        if not path:
            return

        extension = os.path.splitext(path)[1].lower()
        if extension == ".obj":
            self._import_obj(path)
            return
        if extension != ".model":
            messagebox.showwarning(
                "Open Model",
                "Select a .model or .obj file.",
                parent=self
            )
            return

        try:
            project_dir, staged_entry = self._create_working_project(
                path, "bigworld"
            )
            queued = self._decode_project_entry(project_dir, staged_entry)
            self._pending_model_open["original_path"] = path
            self.viewport_status.configure(
                text="Queued model decoding: %s" % queued.get("task_id")
            )
            LOGGER.info(
                "Model open queued: %s | project: %s | task: %s",
                path, project_dir, queued.get("task_id")
            )
        except Exception as error:
            LOGGER.exception("Failed to queue BigWorld model processing")
            messagebox.showerror(
                "Open Model Error",
                "%s\n\nSee TEMP/editor.log for details." % error,
                parent=self
            )

    # --------------------------------------------------------
    # OBJ operations
    # --------------------------------------------------------

    def _obj_document_to_mesh(self, document):
        """Convert worker-owned typed OBJ data into the editor's scene Mesh."""
        if document.get("format") != "BigWorldOBJScene":
            raise ValueError("Worker returned an invalid OBJ scene document")
        mesh = Mesh(document.get("name") or "OBJ")
        for vertex in document.get("vertices", []):
            mesh.add_vertex(float(vertex[0]), float(vertex[1]), float(vertex[2]))
        for face in document.get("faces", []):
            mesh.add_face(int(face[0]), int(face[1]), int(face[2]))
        mesh.uvs = [tuple(value) for value in document.get("uvs", [])]
        mesh.obj_normals = [tuple(value) for value in document.get("normals", [])]
        mesh.face_uvs = [tuple(value) for value in document.get("face_uvs", [])]
        mesh.face_normal_indices = [
            tuple(value) for value in document.get("face_normal_indices", [])
        ]
        mesh.materials = dict(document.get("materials", {}))
        mesh.face_materials = list(document.get("face_materials", []))
        mesh.face_groups = list(document.get("face_groups", []))
        mesh.face_smoothing = list(document.get("face_smoothing", []))
        mesh.calculate_normals()
        return mesh

    def _mesh_to_obj_document(self, mesh):
        """Create the JSON interchange document consumed by obj_worker.py."""
        return {
            "format": "BigWorldOBJScene",
            "format_version": 1,
            "resource_extension": ".obj",
            "name": obj_unicode(mesh.name),
            "vertices": [list(vertex) for vertex in mesh.vertices],
            "uvs": [list(value) for value in getattr(mesh, "uvs", [])],
            "normals": [list(value) for value in getattr(mesh, "obj_normals", [])],
            "faces": [list(face) for face in mesh.faces],
            "face_uvs": [
                list(value) for value in getattr(mesh, "face_uvs", [])
            ],
            "face_normal_indices": [
                list(value) for value in getattr(mesh, "face_normal_indices", [])
            ],
            "face_materials": list(getattr(mesh, "face_materials", [])),
            "face_groups": list(getattr(mesh, "face_groups", [])),
            "face_smoothing": list(getattr(mesh, "face_smoothing", [])),
            "materials": dict(getattr(mesh, "materials", {})),
            "unsupported_records": [],
            "warnings": []
        }

    def _stage_obj_dependencies(self, document, original_obj_path, project_dir):
        """Copy MTL and texture dependencies after the OBJ worker discovers them."""
        source_dir = os.path.dirname(os.path.abspath(original_obj_path))
        dependency_dir = os.path.join(project_dir, "Dependencies")
        copied = []
        for library in document.get("material_libraries", []):
            library_path = library
            if not os.path.isabs(library_path):
                library_path = os.path.join(source_dir, library_path)
            if os.path.isfile(library_path):
                if not os.path.isdir(dependency_dir):
                    os.makedirs(dependency_dir)
                target = os.path.join(dependency_dir, os.path.basename(library_path))
                if os.path.abspath(library_path) != os.path.abspath(target):
                    shutil.copy2(library_path, target)
                copied.append(target)
            else:
                LOGGER.warning("OBJ dependency not found: %s", library_path)
        for properties in (document.get("materials", {}) or {}).values():
            texture_path = (properties or {}).get("map_Kd")
            if not texture_path:
                continue
            if not os.path.isabs(texture_path):
                texture_path = os.path.join(source_dir, texture_path)
            if os.path.isfile(texture_path):
                if not os.path.isdir(dependency_dir):
                    os.makedirs(dependency_dir)
                target = os.path.join(dependency_dir, os.path.basename(texture_path))
                if os.path.abspath(texture_path) != os.path.abspath(target):
                    shutil.copy2(texture_path, target)
                copied.append(target)
            else:
                LOGGER.warning("OBJ texture dependency not found: %s", texture_path)
        return copied

    def _import_obj(self, selected_path=None):
        """Stage an OBJ project and decode it asynchronously with obj_worker.py."""
        path = selected_path
        if not path:
            path = filedialog.askopenfilename(
                parent=self,
                title="Import OBJ",
                filetypes=[
                    ("Wavefront OBJ", "*.obj"),
                    ("All files", "*.*")
                ]
            )
        if not path:
            return
        if self.orchestrator is None or not self.orchestrator.is_alive():
            messagebox.showerror(
                "OBJ Import",
                "The background task manager is not available.",
                parent=self
            )
            return
        if self._pending_obj_import is not None or self._pending_obj_export is not None:
            messagebox.showwarning(
                "Background Processing",
                "Wait for the current OBJ operation to finish.",
                parent=self
            )
            return
        if os.path.splitext(path)[1].lower() != ".obj":
            messagebox.showwarning(
                "OBJ Import", "Select a .obj file.", parent=self
            )
            return
        try:
            project_dir, staged_entry = self._create_working_project(path, "obj")
            decoded_dir = os.path.join(project_dir, "Decoded")
            if not os.path.isdir(decoded_dir):
                os.makedirs(decoded_dir)
            decoded_path = os.path.join(
                decoded_dir, os.path.basename(staged_entry) + ".json"
            )
            task_id = self.orchestrator.submit({
                "operation": "DECODE",
                "source_path": os.path.abspath(path),
                "destination_path": decoded_path
            })
            self._pending_obj_import = {
                "task_id": task_id,
                "project_dir": project_dir,
                "original_path": os.path.abspath(path),
                "source_path": staged_entry,
                "worker_source_path": os.path.abspath(path),
                "decoded_path": decoded_path
            }
            self.viewport_status.configure(text="Importing OBJ in background...")
            LOGGER.info("Queued OBJ import: %s -> %s", staged_entry, decoded_path)
        except Exception as error:
            LOGGER.exception("Failed to queue OBJ import")
            messagebox.showerror("OBJ Import Error", str(error), parent=self)

    def _mesh_with_model_rotation(self):
        if self.mesh is None or self.viewport is None:
            return self.mesh
        rx = self.viewport.model_rotation_x % 360.0
        ry = self.viewport.model_rotation_y % 360.0
        if abs(rx) < 0.000001 and abs(ry) < 0.000001:
            return self.mesh
        cx, cy, cz = self.mesh.center()
        sx, cxr = math.sin(math.radians(rx)), math.cos(math.radians(rx))
        sy, cyr = math.sin(math.radians(ry)), math.cos(math.radians(ry))
        result = Mesh(self.mesh.name)
        for vertex in self.mesh.vertices:
            x, y, z = vertex[0] - cx, vertex[1] - cy, vertex[2] - cz
            y, z = y * cxr - z * sx, y * sx + z * cxr
            x, z = x * cyr + z * sy, -x * sy + z * cyr
            result.add_vertex(x + cx, y + cy, z + cz)
        for face in self.mesh.faces:
            result.add_face(face[0], face[1], face[2])
        result.uvs = list(getattr(self.mesh, "uvs", []))
        result.face_uvs = list(getattr(self.mesh, "face_uvs", []))
        result.face_normal_indices = list(getattr(self.mesh, "face_normal_indices", []))
        result.materials = dict(getattr(self.mesh, "materials", {}))
        result.face_materials = list(getattr(self.mesh, "face_materials", []))
        result.face_groups = list(getattr(self.mesh, "face_groups", []))
        result.face_smoothing = list(getattr(self.mesh, "face_smoothing", []))
        result.obj_normals = []
        for normal in getattr(self.mesh, "obj_normals", []):
            nx, ny, nz = normal
            ny, nz = ny * cxr - nz * sx, ny * sx + nz * cxr
            nx, nz = nx * cyr + nz * sy, -nx * sy + nz * cyr
            result.obj_normals.append((nx, ny, nz))
        result.calculate_normals()
        return result

    def _export_obj(self):
        """Export the current scene through the dedicated OBJ worker."""
        if self.mesh is None:
            messagebox.showwarning(
                "Export OBJ",
                "There is no model to export.",
                parent=self
            )
            return
        path = filedialog.asksaveasfilename(
            parent=self,
            title="Export OBJ",
            defaultextension=".obj",
            filetypes=[("Wavefront OBJ", "*.obj")]
        )
        if not path:
            return
        if os.path.splitext(path)[1].lower() != ".obj":
            path += ".obj"
        if self.orchestrator is None or not self.orchestrator.is_alive():
            messagebox.showerror(
                "Export OBJ",
                "The background task manager is not available.",
                parent=self
            )
            return
        if self._pending_obj_import is not None or self._pending_obj_export is not None:
            messagebox.showwarning(
                "Background Processing",
                "Wait for the current OBJ operation to finish.",
                parent=self
            )
            return
        scene_path = os.path.join(
            self._project_root(),
            "obj_export_scene_%d_%d.json" % (int(time.time() * 1000), os.getpid())
        )
        try:
            document = self._mesh_to_obj_document(
                self._mesh_with_model_rotation()
            )
            with io.open(scene_path, "w", encoding="utf-8") as handle:
                json.dump(document, handle, ensure_ascii=True, indent=2)
                handle.write(u"\n")
            task_id = self.orchestrator.submit({
                "operation": "ENCODE",
                "source_path": scene_path,
                "destination_path": os.path.abspath(path)
            })
            self._pending_obj_export = {
                "task_id": task_id,
                "scene_path": scene_path,
                "destination_path": os.path.abspath(path)
            }
            self.viewport_status.configure(text="Exporting OBJ in background...")
            LOGGER.info(
                "Queued OBJ export: %s -> %s", scene_path, os.path.abspath(path)
            )
        except Exception as error:
            LOGGER.exception("Failed to queue OBJ export")
            messagebox.showerror("Export OBJ Error", str(error), parent=self)

    # --------------------------------------------------------
    # BigWorld primitive import
    # --------------------------------------------------------

    def _import_primitives(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Import BigWorld primitives",
            filetypes=[
                ("BigWorld primitives", "*.primitives *.primitives_processed"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            info = load_primitive_file(path)

            messagebox.showinfo(
                "Primitive file",
                (
                    "Header recognized.\n\n"
                    "Version: %d\n"
                    "File size: %d bytes\n\n"
                    "This version validates the header only. "
                    "It does not yet reconstruct mesh buffers."
                ) % (
                    info["version"],
                    info["size"]
                ),
                parent=self
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Primitive Import Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------------
    # DDS operations
    # --------------------------------------------------------

    def _load_dds(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Load DDS texture",
            filetypes=[
                ("DDS textures", "*.dds"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            texture = DDSFile(path)
            texture.load()

            self.source_dds = texture
            self.source_path = path

            self.dds_info.configure(
                text=(
                    "%s\n"
                    "%d x %d\n"
                    "Format: %s\n"
                    "Mipmaps: %d"
                ) % (
                    os.path.basename(path),
                    texture.width,
                    texture.height,
                    texture.format_name(),
                    texture.mipmap_count
                )
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "DDS Load Error",
                str(error),
                parent=self
            )

    def _export_dds(self):
        if self.source_dds is None:
            messagebox.showwarning(
                "Export DDS",
                "Load a DDS texture first.",
                parent=self
            )
            return

        path = filedialog.asksaveasfilename(
            parent=self,
            title="Export DDS",
            defaultextension=".dds",
            filetypes=[
                ("DDS texture", "*.dds")
            ]
        )

        if not path:
            return

        try:
            self.source_dds.save_copy(path)

            messagebox.showinfo(
                "Export DDS",
                "DDS texture copied:\n%s" % path,
                parent=self
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "DDS Export Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------------
    # BigWorld export placeholders
    # --------------------------------------------------------

    def _export_bw_pack(self):
        messagebox.showwarning(
            "BW Pack",
            (
                "BigWorld Pack export is not implemented yet.\n\n"
                "A valid pack must generate compatible:\n"
                ".model\n"
                ".visual\n"
                ".primitives\n\n"
                "This button does not create fake files."
            ),
            parent=self
        )

    def _export_bw_core_pack(self):
        messagebox.showwarning(
            "BW/Core Pack",
            (
                "BigWorld/Core Pack export is not implemented yet.\n\n"
                "A valid Core pack must generate compatible:\n"
                ".model\n"
                ".visual_processed\n"
                ".primitives_processed\n\n"
                "This button does not create fake files."
            ),
            parent=self
        )


# ============================================================
# Main text editor
# ============================================================

class BigWorldTextEditor(tk.Tk):

    def __init__(self):
        tk.Tk.__init__(self)
        configure_gui_fonts(self)

        self.title(APP_TITLE)
        self.geometry("1100x750")
        self.minsize(700, 500)

        self.current_file = None
        self.modified = False

        self._build_ui()

        self.protocol(
            "WM_DELETE_WINDOW",
            self._on_close
        )

    def _build_ui(self):
        toolbar = ttk.Frame(self)
        toolbar.pack(fill=tk.X, padx=5, pady=5)

        buttons = [
            ("Open", self.open_file),
            ("Save", self.save_file),
            ("Save As", self.save_file_as),
            ("Decode PackedSection", self.decode_packed),
            ("Export primitives OBJ", self.export_primitives_obj),
            ("3D Model Editor", self.open_model_editor)
        ]

        for label, callback in buttons:
            ttk.Button(
                toolbar,
                text=label,
                command=callback
            ).pack(side=tk.LEFT, padx=2)

        self.status = tk.StringVar()
        self.status.set("Ready")

        status_bar = ttk.Label(
            self,
            textvariable=self.status,
            relief=tk.SUNKEN,
            anchor=tk.W
        )

        status_bar.pack(
            side=tk.BOTTOM,
            fill=tk.X
        )

        self.text = tk.Text(
            self,
            wrap=tk.NONE,
            undo=True,
            font=GUI_FONT
        )

        y_scroll = ttk.Scrollbar(
            self,
            orient=tk.VERTICAL,
            command=self.text.yview
        )

        x_scroll = ttk.Scrollbar(
            self,
            orient=tk.HORIZONTAL,
            command=self.text.xview
        )

        self.text.configure(
            yscrollcommand=y_scroll.set,
            xscrollcommand=x_scroll.set
        )

        self.text.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        y_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        x_scroll.pack(side=tk.BOTTOM, fill=tk.X)

        self.text.bind(
            "<<Modified>>",
            self._on_modified
        )

    def _on_modified(self, event=None):
        if self.text.edit_modified():
            self.modified = True
            self.text.edit_modified(False)
            self._update_title()

    def _update_title(self):
        name = self.current_file or "Untitled"

        suffix = "*" if self.modified else ""

        self.title(
            "%s - %s%s" %
            (APP_TITLE, name, suffix)
        )

    def _read_text_file(self, path):
        handle = open(path, "rb")

        try:
            data = handle.read()
        finally:
            handle.close()

        try:
            return data.decode("utf-8")
        except Exception:
            try:
                return data.decode("cp1251")
            except Exception:
                return data.decode("latin-1")

    def _write_text_file(self, path, content):
        if sys.version_info[0] >= 3:
            data = content.encode("utf-8")
        else:
            data = content.encode("utf-8")

        handle = open(path, "wb")

        try:
            handle.write(data)
        finally:
            handle.close()

    def open_file(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Open file",
            filetypes=[
                ("Text and BigWorld files",
                 "*.xml *.model *.visual *.py *.txt *.visual_processed"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            content = self._read_text_file(path)

            self.text.delete("1.0", tk.END)
            self.text.insert("1.0", content)

            self.current_file = path
            self.modified = False

            self.text.edit_modified(False)
            self._update_title()

            self.status.set(
                "Opened: %s" % path
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Open Error",
                str(error),
                parent=self
            )

    def save_file(self):
        if not self.current_file:
            return self.save_file_as()

        try:
            content = self.text.get("1.0", "end-1c")

            self._write_text_file(
                self.current_file,
                content
            )

            self.modified = False
            self._update_title()

            self.status.set(
                "Saved: %s" % self.current_file
            )

            return True

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Save Error",
                str(error),
                parent=self
            )

            return False

    def save_file_as(self):
        path = filedialog.asksaveasfilename(
            parent=self,
            title="Save file",
            defaultextension=".xml",
            filetypes=[
                ("XML files", "*.xml"),
                ("Text files", "*.txt"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return False

        old_path = self.current_file
        self.current_file = path

        if self.save_file():
            return True

        self.current_file = old_path
        return False

    # --------------------------------------------------------
    # PackedSection decoder
    # --------------------------------------------------------

    def decode_packed(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Decode PackedSection",
            filetypes=[
                ("BigWorld files", "*.xml *.model *.visual *.packed"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            info = decode_packed_section(path)
            xml_text = packed_section_to_xml(info)

            self.text.delete("1.0", tk.END)
            self.text.insert("1.0", xml_text)

            self.current_file = None
            self.modified = True
            self._update_title()

            self.status.set(
                "Decoded PackedSection: %s" % path
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "PackedSection Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------------
    # Primitive OBJ export placeholder
    # --------------------------------------------------------

    def export_primitives_obj(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Select primitives file",
            filetypes=[
                ("BigWorld primitives",
                 "*.primitives *.primitives_processed"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            info = load_primitive_file(path)

            messagebox.showinfo(
                "Primitive file",
                (
                    "Primitive header is valid.\n\n"
                    "Version: %d\n"
                    "Size: %d bytes\n\n"
                    "Mesh-buffer extraction is not implemented "
                    "in this build, so OBJ was not generated."
                ) % (
                    info["version"],
                    info["size"]
                ),
                parent=self
            )

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "Primitive Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------------
    # Model editor
    # --------------------------------------------------------

    def open_model_editor(self):
        try:
            BigWorldModelEditorWindow(self)

        except Exception as error:

            LOGGER.exception("Editor operation failed")
            messagebox.showerror(
                "3D Editor Error",
                str(error),
                parent=self
            )

    # --------------------------------------------------------
    # Closing
    # --------------------------------------------------------

    def _on_close(self):
        if self.modified:
            answer = messagebox.askyesnocancel(
                "Unsaved changes",
                "Save changes before closing?",
                parent=self
            )

            if answer is None:
                return

            if answer:
                if not self.save_file():
                    return

        self.destroy()



class EditorAssistantWindow(tk.Toplevel):
    """Small GUI for deterministic resource planning and worker analysis."""

    def __init__(self, master):
        tk.Toplevel.__init__(self, master)
        self.title("BigWorld Editor Assistant")
        self.geometry("760x560")
        self.minsize(600, 420)
        self.master_editor = master
        self.path_var = tk.StringVar()
        self._analysis_thread = None
        try:
            import Queue
        except ImportError:
            import queue as Queue
        self._result_queue = Queue.Queue()
        from includes.orchestrator.editor_assistant import EditorAssistantOrchestrator
        includes_dir = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "includes"
        )
        self.assistant = EditorAssistantOrchestrator(includes_dir=includes_dir)
        self._build_assistant_ui()

    def _build_assistant_ui(self):
        top = ttk.Frame(self)
        top.pack(fill=tk.X, padx=8, pady=8)
        ttk.Label(top, text="Resource file:").pack(side=tk.LEFT)
        entry = ttk.Entry(top, textvariable=self.path_var)
        entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=6)
        ttk.Button(top, text="Browse", command=self._browse).pack(side=tk.LEFT)
        actions = ttk.Frame(self)
        actions.pack(fill=tk.X, padx=8, pady=(0, 8))
        ttk.Button(actions, text="Build plan", command=self._show_plan).pack(side=tk.LEFT, padx=(0, 6))
        ttk.Button(actions, text="Analyze resource", command=self._analyze).pack(side=tk.LEFT)
        self.assistant_status = tk.StringVar()
        self.assistant_status.set("Ready — analysis is read-only")
        ttk.Label(self, textvariable=self.assistant_status, anchor=tk.W).pack(
            fill=tk.X, padx=8, pady=(0, 6)
        )
        body = ttk.Frame(self)
        body.pack(fill=tk.BOTH, expand=True, padx=8, pady=(0, 8))
        self.output = tk.Text(body, wrap=tk.WORD, font=GUI_FONT)
        scroll = ttk.Scrollbar(body, orient=tk.VERTICAL, command=self.output.yview)
        self.output.configure(yscrollcommand=scroll.set)
        self.output.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self._write_output(
            "The assistant classifies the selected resource, proposes safe steps, "
            "and invokes the matching format worker. It does not edit or overwrite files.\n"
        )

    def _write_output(self, text):
        self.output.delete("1.0", tk.END)
        self.output.insert("1.0", text)

    def _browse(self):
        path = filedialog.askopenfilename(
            parent=self,
            title="Select BigWorld resource",
            filetypes=[
                ("BigWorld resources", "*.model *.visual_processed *.primitives_processed *.json"),
                ("All files", "*.*")
            ]
        )
        if path:
            self.path_var.set(path)
            self._show_plan()

    def _show_plan(self):
        path = self.path_var.get().strip()
        if not path:
            messagebox.showwarning("Assistant", "Select a resource file first.", parent=self)
            return
        try:
            plan = self.assistant.plan(path, goal="analyze")
            self._write_output(json.dumps(plan, ensure_ascii=True, indent=2))
            self.assistant_status.set("Plan created — no files were changed")
        except Exception as error:
            LOGGER.exception("Assistant planning failed")
            self.assistant_status.set("Planning failed")
            self._write_output(str(error))

    def _analyze(self):
        path = self.path_var.get().strip()
        if not path:
            messagebox.showwarning("Assistant", "Select a resource file first.", parent=self)
            return
        if self._analysis_thread is not None and self._analysis_thread.is_alive():
            self.assistant_status.set("An analysis is already running")
            return
        import threading
        self.assistant_status.set("Analyzing in a worker subprocess...")
        self._write_output("Analysis is running. The editor remains responsive.\n")
        self._analysis_thread = threading.Thread(
            target=self._analysis_entry, args=(path,), name="EditorAssistantAnalysis"
        )
        self._analysis_thread.daemon = True
        self._analysis_thread.start()
        self.after(100, self._poll_analysis)

    def _analysis_entry(self, path):
        try:
            result = self.assistant.analyze(path)
            self._result_queue.put({"ok": True, "result": result})
        except BaseException as error:
            self._result_queue.put({
                "ok": False, "message": str(error),
                "traceback": traceback.format_exc()
            })

    def _poll_analysis(self):
        try:
            result = self._result_queue.get_nowait()
        except Exception:
            if self._analysis_thread is not None and self._analysis_thread.is_alive():
                self.after(100, self._poll_analysis)
            return
        if result.get("ok"):
            payload = result.get("result") or {}
            self._write_output(json.dumps(payload, ensure_ascii=True, indent=2))
            self.assistant_status.set(
                "Analysis complete — review UNKNOWN sections and dependency candidates"
            )
        else:
            LOGGER.error(
                "Assistant analysis failed: %s\n%s",
                result.get("message"), result.get("traceback", "")
            )
            self._write_output(result.get("traceback") or result.get("message", "Unknown error"))
            self.assistant_status.set("Analysis failed — see TEMP/editor.log")


# ============================================================
# Application entry point
# ============================================================

def main():
    # Create TEMP beside this script when missing. Existing contents are never touched.
    temp_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "TEMP")
    if not os.path.isdir(temp_dir):
        try:
            os.makedirs(temp_dir)
        except OSError:
            if not os.path.isdir(temp_dir):
                raise

    # The 3D editor is now the application's primary window.
    # Keep a hidden Tk root only as the owner of the editor Toplevel.
    setup_logging(temp_dir)

    root = tk.Tk()
    root.report_callback_exception = log_tk_callback_exception
    root.withdraw()
    app = BigWorldModelEditorWindow(root)
    LOGGER.info("Main editor window created")
    app.mainloop()
    LOGGER.info("Editor shutdown complete")


if __name__ == "__main__":
    main()