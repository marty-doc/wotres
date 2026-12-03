# -*- coding: utf-8 -*-
"""
BigWorld Text Editor
Standalone UTF-8 text editor with a BigWorld PackedSection (.xml) decoder.

Python 2.7 / Python 3 compatible. Uses only the standard library and Tkinter.
The decoder never overwrites a packed source file: decoded content is opened as
an unsaved document and must be saved explicitly.
"""

from __future__ import print_function

import os
import sys
import re
import struct
import base64
import codecs
import traceback
import math
import shutil
import xml.etree.ElementTree as ET

try:
    text_type = unicode
except NameError:
    text_type = str

try:
    import tkinter as tk
    from tkinter import filedialog, messagebox, simpledialog, colorchooser
    from tkinter import font as tkfont
    TK_VERSION = 3
except ImportError:
    import Tkinter as tk
    import tkFileDialog as filedialog
    import tkMessageBox as messagebox
    import tkSimpleDialog as simpledialog
    import tkFont as tkfont
    TK_VERSION = 2


APP_TITLE = "BigWorld Model Editor"
BW_MAGIC = 0x62A14E45

BW_SECTION = 0
BW_STRING = 1
BW_INT = 2
BW_FLOAT = 3
BW_BOOL = 4
BW_BLOB = 5
BW_ENCRYPTED_BLOB = 6
BW_ERROR = 7

MAX_SECTION_DEPTH = 128
MAX_FILE_SIZE = 512 * 1024 * 1024
XML_DECLARATION = '<?xml version="1.0" encoding="UTF-8"?>'


class PackedSectionError(Exception):
    pass


def _byte_value(value):
    return value if isinstance(value, int) else ord(value)


def _as_bytes(value):
    if isinstance(value, bytes):
        return value
    if sys.version_info[0] < 3:
        return value
    return value.encode("utf-8")


def _xml_char_valid(code):
    return (code == 0x9 or code == 0xA or code == 0xD or
            0x20 <= code <= 0xD7FF or
            0xE000 <= code <= 0xFFFD or
            0x10000 <= code <= 0x10FFFF)


def _validate_xml_text(value, label):
    for char in value:
        if not _xml_char_valid(ord(char)):
            raise PackedSectionError(
                "XML 1.0 does not allow character U+%04X in %s" %
                (ord(char), label)
            )
    return value


def _decode_utf8(raw, label):
    try:
        value = raw.decode("utf-8", "strict")
    except Exception as exc:
        raise PackedSectionError("Invalid UTF-8 in %s: %s" % (label, exc))
    return _validate_xml_text(value, label)


def bw_load_strings(data, position, limit):
    """Read the NULL-terminated BigWorld string table, including final empty entry."""
    if position < 0 or position > limit or limit > len(data):
        raise PackedSectionError("String table starts outside file")
    result = []
    while True:
        end = data.find(b"\x00", position, limit)
        if end < 0:
            raise PackedSectionError("Unterminated BigWorld string table")
        raw = data[position:end]
        position = end + 1
        if not raw:
            return result, position
        result.append(_decode_utf8(raw, "string table entry %d" % len(result)))


def bw_read_header(data, offset, limit, strings):
    """
    Read a PackedSection header.
    BigWorld uses signed int16 child count, packed int32 DataPos, int16 KeyPos.
    """
    if offset < 0 or limit > len(data) or offset + 2 > limit:
        raise PackedSectionError("Truncated section header at 0x%X" % offset)

    count = struct.unpack_from("<h", data, offset)[0]
    if count < 0:
        raise PackedSectionError("Negative child count at 0x%X" % offset)
    if count > 32767:
        raise PackedSectionError("Invalid child count at 0x%X" % offset)

    records_offset = offset + 2
    data_base = offset + 2 + count * 6 + 4
    if data_base > limit:
        raise PackedSectionError("Section record table exceeds parent boundary")

    records = []
    for index in range(count + 1):
        position = records_offset + index * 6
        record_size = 6 if index < count else 4
        if position + record_size > data_base:
            raise PackedSectionError(
                "Truncated child record %d at 0x%X" % (index, position)
            )

        packed = struct.unpack_from("<I", data, position)[0]
        data_pos = packed & 0x0FFFFFFF
        value_type = (packed >> 28) & 0x0F

        if value_type > BW_ERROR or value_type == BW_ERROR:
            raise PackedSectionError(
                "Unsupported PackedSection type %d at 0x%X" %
                (value_type, position)
            )

        key = None
        if index < count:
            key = struct.unpack_from("<h", data, position + 4)[0]
            if key < 0 or key >= len(strings):
                raise PackedSectionError(
                    "Invalid string-table index %d at record %d" % (key, index)
                )
        records.append((data_pos, value_type, key))

    payload_length = limit - data_base
    previous = -1
    for index, record in enumerate(records):
        current = record[0]
        if current < previous:
            raise PackedSectionError("Child offsets are not monotonic")
        if current > payload_length:
            raise PackedSectionError(
                "Child offset %d exceeds section payload %d" %
                (current, payload_length)
            )
        previous = current

    own_length = records[0][0]
    if own_length > payload_length:
        raise PackedSectionError("Own-data range exceeds section boundary")

    return count, records, data_base, own_length


def bw_decode(raw, value_type):
    """Decode one non-section value into XML text."""
    if value_type == BW_STRING:
        return _decode_utf8(raw, "string value")

    if value_type == BW_INT:
        sizes = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
        if len(raw) not in sizes:
            raise PackedSectionError(
                "Invalid integer byte length %d (expected 0, 1, 2, 4 or 8)" %
                len(raw)
            )
        if len(raw) == 0:
            return "0"
        return str(struct.unpack(sizes[len(raw)], raw)[0])

    if value_type == BW_FLOAT:
        if len(raw) == 0:
            return "0.0"
        if len(raw) % 4:
            raise PackedSectionError(
                "FLOAT payload length %d is not divisible by 4" % len(raw)
            )
        count = len(raw) // 4
        values = struct.unpack("<" + ("f" * count), raw)
        return " ".join("%.9g" % value for value in values)

    if value_type == BW_BOOL:
        # BigWorld's PackedSection::asBool uses ownDataLen_ > 0.
        return "true" if len(raw) > 0 else "false"

    if value_type == BW_BLOB:
        return base64.b64encode(raw).decode("ascii")

    if value_type == BW_ENCRYPTED_BLOB:
        if not raw:
            raise PackedSectionError("Encrypted BLOB has no mode byte")
        mode = _byte_value(raw[0])
        payload = raw[1:]
        if mode == 0:
            pass
        elif mode == 1:
            if sys.version_info[0] < 3:
                payload = "".join(
                    chr(_byte_value(ch) ^ 0x9C) for ch in payload
                )
            else:
                payload = bytes(bytearray(
                    _byte_value(ch) ^ 0x9C for ch in payload
                ))
        else:
            raise PackedSectionError(
                "Unknown encrypted BLOB mode %d (expected 0 or 1)" % mode
            )
        return base64.b64encode(payload).decode("ascii")

    raise PackedSectionError("Unsupported value type %d" % value_type)


def _matrix34_rows(raw):
    if len(raw) != 48:
        return None
    values = struct.unpack("<12f", raw)
    rows = []
    for row in range(4):
        rows.append(" ".join("%.9g" % v for v in values[row * 3:row * 3 + 3]))
    return rows


def bw_parse_section(data, offset, limit, strings, depth=0):
    """
    Parse one section inside [offset, limit). Each recursive child is constrained
    to the exact byte range described by its parent record pair.
    Result: {'own': (type, text-or-None), 'children': [(name, node-or-value), ...]}.
    """
    if depth > MAX_SECTION_DEPTH:
        raise PackedSectionError(
            "Maximum nesting depth (%d) exceeded at 0x%X" %
            (MAX_SECTION_DEPTH, offset)
        )
    if offset < 0 or limit > len(data) or offset >= limit:
        raise PackedSectionError("Invalid section range 0x%X..0x%X" %
                                 (offset, limit))

    count, records, data_base, own_length = bw_read_header(
        data, offset, limit, strings
    )
    payload_end = limit
    own_type = records[0][1]
    own_raw = data[data_base:data_base + own_length]

    if own_type == BW_SECTION:
        if own_length:
            raise PackedSectionError(
                "A section's own data is marked as SECTION at 0x%X" % offset
            )
        own_value = None
    elif own_type == BW_FLOAT and len(own_raw) == 48:
        # BigWorld treats 12 floats as Matrix34; emitted below as row0..row3.
        own_value = {"matrix34": _matrix34_rows(own_raw)}
    else:
        own_value = bw_decode(own_raw, own_type)

    children = []
    for index in range(count):
        start = records[index][0]
        end = records[index + 1][0]
        child_type = records[index + 1][1]
        name = strings[records[index][2]]

        if start < own_length:
            raise PackedSectionError(
                "Child <%s> starts inside the parent's own-data area" % name
            )
        if end < start:
            raise PackedSectionError("Invalid byte range for <%s>" % name)

        child_start = data_base + start
        child_end = data_base + end
        if child_start < data_base or child_end > payload_end:
            raise PackedSectionError(
                "Child <%s> exceeds its parent section boundary" % name
            )

        if child_type == BW_SECTION:
            child = bw_parse_section(
                data, child_start, child_end, strings, depth + 1
            )
        else:
            raw = data[child_start:child_end]
            if child_type == BW_FLOAT and len(raw) == 48:
                child = {"own": (BW_FLOAT, {"matrix34": _matrix34_rows(raw)}),
                         "children": []}
            else:
                child = {"own": (child_type, bw_decode(raw, child_type)),
                         "children": []}
        children.append((name, child))

    return {"own": (own_type, own_value), "children": children}


def _is_xml_name(name):
    # Conservative XML 1.0 Name check; reject rather than silently rename data.
    if not name:
        return False
    if not re.match(r"^[A-Za-z_:][A-Za-z0-9_.:-]*$", name):
        # Permit Unicode letters in names when ElementTree can serialize them.
        if not (name[0].isalpha() or name[0] in "_:"):
            return False
        for char in name[1:]:
            if not (char.isalnum() or char in "_.:-"):
                return False
    return True


def _set_element_text(element, text):
    if text is not None:
        if not isinstance(text, text_type):
            text = text_type(text)
        _validate_xml_text(text, "element text")
        element.text = text


def _append_node(parent, name, node):
    if not _is_xml_name(name):
        raise PackedSectionError(
            "Element name %r is not a supported XML name; refusing to rename it" %
            name
        )
    element = ET.SubElement(parent, name)
    own_type, own_value = node["own"]

    if isinstance(own_value, dict) and "matrix34" in own_value:
        for index, row in enumerate(own_value["matrix34"]):
            row_element = ET.SubElement(element, "row%d" % index)
            _set_element_text(row_element, row)
    else:
        _set_element_text(element, own_value)

    for child_name, child_node in node["children"]:
        _append_node(element, child_name, child_node)
    return element


def bw_decompile_bytes(data, source_name="resource.xml"):
    if len(data) > MAX_FILE_SIZE:
        raise PackedSectionError("File exceeds configured maximum size")
    if len(data) < 6:
        raise PackedSectionError("File is too small to be a PackedSection")

    magic = struct.unpack_from("<I", data, 0)[0]
    if magic != BW_MAGIC:
        raise PackedSectionError(
            "Bad magic 0x%08X (expected 0x%08X)" % (magic, BW_MAGIC)
        )

    version = _byte_value(data[4])
    strings, root_offset = bw_load_strings(data, 5, len(data))
    if root_offset >= len(data):
        raise PackedSectionError("PackedSection root is missing")

    root_node = bw_parse_section(
        data, root_offset, len(data), strings, 0
    )

    root_name = os.path.splitext(os.path.basename(source_name))[0]
    if not _is_xml_name(root_name):
        root_name = "BigWorldResource"

    root = ET.Element(root_name)
    root_type, root_value = root_node["own"]
    if isinstance(root_value, dict) and "matrix34" in root_value:
        for index, row in enumerate(root_value["matrix34"]):
            row_element = ET.SubElement(root, "row%d" % index)
            _set_element_text(row_element, row)
    else:
        _set_element_text(root, root_value)

    namespace_attributes = []
    ordinary_children = []
    for name, child_node in root_node["children"]:
        if name == "xmlns":
            namespace_attributes.append(("xmlns", child_node["own"][1]))
        elif name.startswith("xmlns:"):
            namespace_attributes.append((name, child_node["own"][1]))
        else:
            ordinary_children.append((name, child_node))

    # Namespace declarations are XML attributes, not child elements.
    for name, value in namespace_attributes:
        if not isinstance(value, text_type):
            value = text_type(value)
        _validate_xml_text(value, "namespace declaration")
        root.set(name, value)

    for name, child_node in ordinary_children:
        _append_node(root, name, child_node)

    try:
        xml_body = ET.tostring(root, encoding="utf-8")
        # Parse our own output before presenting it to the editor.
        ET.fromstring(xml_body)
    except Exception as exc:
        raise PackedSectionError("Generated XML is invalid: %s" % exc)

    if not xml_body.startswith(b"<?xml"):
        xml_body = b'<?xml version="1.0" encoding="UTF-8"?>\n' + xml_body
    return xml_body, {
        "version": version,
        "string_count": len(strings),
        "input_size": len(data),
        "output_size": len(xml_body)
    }


def bw_decompile_file(path):
    with open(path, "rb") as handle:
        data = handle.read()
    return bw_decompile_bytes(data, os.path.basename(path))


PRIMITIVES_MAGIC = 0x42A14E65


class PrimitivesProcessedError(Exception):
    pass


def _read_cstring_field(raw, label):
    end = raw.find(b"\x00")
    if end < 0:
        end = len(raw)
    try:
        return raw[:end].decode("ascii", "strict")
    except Exception:
        raise PrimitivesProcessedError("Invalid ASCII in %s" % label)


def primitives_read_sections(data):
    """Read the section directory used by WoT *.primitives_processed files."""
    if len(data) < 8:
        raise PrimitivesProcessedError("File is too small")
    magic = struct.unpack_from("<I", data, 0)[0]
    if magic != PRIMITIVES_MAGIC:
        raise PrimitivesProcessedError(
            "Bad primitives magic 0x%08X (expected 0x%08X)" %
            (magic, PRIMITIVES_MAGIC)
        )
    table_len = struct.unpack_from("<I", data, len(data) - 4)[0]
    table_start = len(data) - 4 - table_len
    if table_start < 4 or table_len < 24:
        raise PrimitivesProcessedError("Invalid section-table size")

    sections = {}
    cursor = table_start
    payload_offset = 4
    while cursor < len(data) - 4:
        if cursor + 24 > len(data) - 4:
            raise PrimitivesProcessedError("Truncated section-table record")
        section_len = struct.unpack_from("<I", data, cursor)[0]
        name_len = struct.unpack_from("<I", data, cursor + 20)[0]
        name_start = cursor + 24
        name_end = name_start + name_len
        if name_len <= 0 or name_end > len(data) - 4:
            raise PrimitivesProcessedError("Invalid section name length")
        name_raw = data[name_start:name_end]
        try:
            name = name_raw.decode("ascii", "strict")
        except Exception:
            raise PrimitivesProcessedError("Section name is not ASCII")
        record_end = name_end + ((-name_len) % 4)
        if record_end > len(data) - 4:
            raise PrimitivesProcessedError("Section-table padding exceeds file")
        if payload_offset + section_len > table_start:
            raise PrimitivesProcessedError("Section '%s' exceeds data area" % name)
        if name in sections:
            raise PrimitivesProcessedError("Duplicate section '%s'" % name)
        sections[name] = (payload_offset, section_len)
        payload_offset += section_len + ((-section_len) % 4)
        cursor = record_end

    if cursor != len(data) - 4:
        raise PrimitivesProcessedError("Section table length mismatch")
    return sections


def primitives_decode_mesh(data):
    """Extract positions, optional UVs and triangle indices from a processed mesh."""
    sections = primitives_read_sections(data)
    if "vertices" not in sections or "indices" not in sections:
        raise PrimitivesProcessedError("Required vertices/indices sections are missing")

    off, size = sections["vertices"]
    block = data[off:off + size]
    if len(block) < 68:
        raise PrimitivesProcessedError("Vertex section header is truncated")
    type_name = _read_cstring_field(block[:64], "vertex type")
    count = struct.unpack_from("<I", block, 64)[0]
    header = 68
    if type_name.startswith("BPVT"):
        if len(block) < 136:
            raise PrimitivesProcessedError("BPVT vertex header is truncated")
        type_name = _read_cstring_field(block[68:132], "BPVT real vertex type")
        count = struct.unpack_from("<I", block, 132)[0]
        header = 136

    strides = {
        "xyznuv": 24,
        "xyznuvtb": 32,
        "set3/xyznuvpc": 24,
        "set3/xyznuvtbpc": 32,
        "set3/xyznuviiiwwtbpc": 40,
        "xyznuviiiwwtb": 37,
    }
    stride = strides.get(type_name)
    payload_size = len(block) - header
    if stride is None:
        if count <= 0 or payload_size % count:
            raise PrimitivesProcessedError("Unknown vertex layout '%s'" % type_name)
        stride = payload_size // count
    if stride < 12 or header + count * stride > len(block):
        raise PrimitivesProcessedError("Vertex count/stride exceeds section")

    positions, uvs = [], []
    has_uv = stride >= 24
    for i in range(count):
        pos = header + i * stride
        source_xyz = struct.unpack_from("<3f", block, pos)
        if not all((v == v and abs(v) < 1.0e20) for v in source_xyz):
            raise PrimitivesProcessedError("Invalid vertex position at index %d" % i)
        # BigWorld model converter maps the stored tuple (x, y, z) to OBJ (x, z, y).
        positions.append((source_xyz[0], source_xyz[2], source_xyz[1]))
        if has_uv:
            source_uv = struct.unpack_from("<2f", block, pos + 16)
            if not all((v == v and abs(v) < 1.0e20) for v in source_uv):
                raise PrimitivesProcessedError("Invalid UV at vertex %d" % i)
            uvs.append((source_uv[0], 1.0 - source_uv[1]))

    off, size = sections["indices"]
    block = data[off:off + size]
    if len(block) < 72:
        raise PrimitivesProcessedError("Index section header is truncated")
    index_type = _read_cstring_field(block[:64], "index type")
    if index_type not in ("list", "list32"):
        raise PrimitivesProcessedError("Unsupported index type '%s'" % index_type)
    index_count = struct.unpack_from("<I", block, 64)[0]
    group_count = struct.unpack_from("<I", block, 68)[0]
    width = 4 if index_type == "list32" else 2
    index_start = 72
    if index_start + index_count * width > len(block):
        raise PrimitivesProcessedError("Index array exceeds section")
    if index_count % 3:
        raise PrimitivesProcessedError("Index count is not divisible by 3")
    fmt = "<I" if width == 4 else "<H"
    indices = [struct.unpack_from(fmt, block, index_start + i * width)[0]
               for i in range(index_count)]
    # The section stores a per-render-set group table after the index array.
    groups_offset = index_start + index_count * width
    if groups_offset + group_count * 16 > len(block):
        raise PrimitivesProcessedError("Primitive-group table exceeds index section")
    groups = []
    for gi in range(group_count):
        values = struct.unpack_from("<4I", block, groups_offset + gi * 16)
        start_index, primitive_count, start_vertex, vertex_count = values
        if start_index + primitive_count * 3 > len(indices):
            raise PrimitivesProcessedError("Primitive group %d exceeds index array" % gi)
        if start_vertex + vertex_count > len(positions):
            raise PrimitivesProcessedError("Primitive group %d exceeds vertex array" % gi)
        groups.append({"start_index": start_index,
                       "primitive_count": primitive_count,
                       "start_vertex": start_vertex,
                       "vertex_count": vertex_count})
    faces = []
    for i in range(0, len(indices), 3):
        # BigWorld's converter reads each stored triple in reverse order.
        tri = (indices[i + 2], indices[i + 1], indices[i])
        if max(tri) >= len(positions):
            raise PrimitivesProcessedError("Triangle references missing vertex")
        faces.append(tri)

    return {
        "vertex_type": type_name,
        "vertex_count": len(positions),
        "face_count": len(faces),
        "group_count": group_count,
        "groups": groups,
        "positions": positions,
        "uvs": uvs,
        "faces": faces,
        "sections": sections,
    }


def primitives_export_obj(mesh, output_path):
    """Write a conservative Wavefront OBJ (positions + UVs + triangle faces)."""
    has_uv = bool(mesh["uvs"])
    with open(output_path, "wb") as handle:
        def write_line(value):
            if not isinstance(value, bytes):
                value = value.encode("ascii")
            handle.write(value + b"\n")
        write_line("# Exported by BigWorld Text Editor")
        write_line("# Vertex layout: %s" % mesh["vertex_type"])
        write_line("o BigWorldMesh")
        for x, y, z in mesh["positions"]:
            write_line("v %.9g %.9g %.9g" % (x, y, z))
        if has_uv:
            for u, v in mesh["uvs"]:
                write_line("vt %.9g %.9g" % (u, v))
        groups = mesh.get("groups") or []
        if groups:
            for group_index, group in enumerate(groups):
                write_line("g primitive_group_%d" % group_index)
                first = group["start_index"] // 3
                last = first + group["primitive_count"]
                for a, b, c in mesh["faces"][first:last]:
                    a += 1; b += 1; c += 1
                    if has_uv:
                        write_line("f %d/%d %d/%d %d/%d" % (a, a, b, b, c, c))
                    else:
                        write_line("f %d %d %d" % (a, b, c))
        else:
            write_line("g mesh_0")
            for a, b, c in mesh["faces"]:
                a += 1; b += 1; c += 1
                if has_uv:
                    write_line("f %d/%d %d/%d %d/%d" % (a, a, b, b, c, c))
                else:
                    write_line("f %d %d %d" % (a, b, c))



def _detect_encoding(data):
    if data.startswith(codecs.BOM_UTF8):
        return "utf-8-sig"
    if data.startswith(codecs.BOM_UTF16_LE):
        return "utf-16"
    if data.startswith(codecs.BOM_UTF16_BE):
        return "utf-16"
    for encoding in ("utf-8", "cp1251", "latin-1"):
        try:
            data.decode(encoding, "strict")
            return encoding
        except Exception:
            pass
    return "utf-8"


class BigWorldTextEditor(object):
    def __init__(self, root):
        self.root = root
        self.path = None
        self.encoding = "utf-8"
        self.modified = False
        self._loading = False
        self._build_ui()
        self._bind_events()
        self._update_title()
        self.text.focus_set()

    def _build_ui(self):
        self.root.title(APP_TITLE)
        self.root.geometry("1100x760")
        self.root.minsize(700, 450)

        self._build_menu()

        toolbar = tk.Frame(self.root, bd=1, relief=tk.GROOVE)
        toolbar.pack(side=tk.TOP, fill=tk.X)

        buttons = [
            ("Open", self.open_file),
            ("Save", self.save_file),
            ("Save As", self.save_as),
            ("Decode PackedSection", self.decode_packed_file),
            ("Export primitives OBJ", self.export_primitives_obj),
            ("3D Model Editor", self.open_model_editor),
            ("Find", self.find_text)
        ]
        for label, command in buttons:
            tk.Button(toolbar, text=label, command=command,
                      padx=7, pady=3).pack(side=tk.LEFT, padx=2, pady=3)

        self.status_var = tk.StringVar()
        tk.Label(toolbar, textvariable=self.status_var,
                 anchor=tk.E).pack(side=tk.RIGHT, padx=8)

        body = tk.Frame(self.root)
        body.pack(fill=tk.BOTH, expand=True)

        self.line_numbers = tk.Text(
            body, width=5, padx=4, takefocus=0, border=0,
            background="#eeeeee", foreground="#666666",
            state=tk.DISABLED, wrap=tk.NONE
        )
        self.line_numbers.pack(side=tk.LEFT, fill=tk.Y)

        self.text = tk.Text(
            body, undo=True, wrap=tk.NONE, font=("Consolas", 10),
            padx=6, pady=5, tabs=("4c",)
        )
        self.text.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        ybar = tk.Scrollbar(body, orient=tk.VERTICAL, command=self._yview)
        ybar.pack(side=tk.RIGHT, fill=tk.Y)
        self.text.configure(yscrollcommand=ybar.set)

        xbar = tk.Scrollbar(self.root, orient=tk.HORIZONTAL,
                            command=self.text.xview)
        xbar.pack(side=tk.BOTTOM, fill=tk.X)
        self.text.configure(xscrollcommand=xbar.set)

        self._update_line_numbers()
        self._set_status("Ready")

    def _build_menu(self):
        menu = tk.Menu(self.root)
        self.root.config(menu=menu)

        file_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open...", command=self.open_file,
                              accelerator="Ctrl+O")
        file_menu.add_command(label="Save", command=self.save_file,
                              accelerator="Ctrl+S")
        file_menu.add_command(label="Save As...", command=self.save_as,
                              accelerator="Ctrl+Shift+S")
        file_menu.add_separator()
        file_menu.add_command(label="Decode PackedSection...",
                              command=self.decode_packed_file)
        file_menu.add_command(label="Export primitives_processed to OBJ...",
                              command=self.export_primitives_obj)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.close)

        edit_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Edit", menu=edit_menu)
        edit_menu.add_command(label="Undo", command=self.undo,
                              accelerator="Ctrl+Z")
        edit_menu.add_command(label="Redo", command=self.redo,
                              accelerator="Ctrl+Y")
        edit_menu.add_separator()
        edit_menu.add_command(label="Cut", command=lambda: self.text.event_generate("<<Cut>>"))
        edit_menu.add_command(label="Copy", command=lambda: self.text.event_generate("<<Copy>>"))
        edit_menu.add_command(label="Paste", command=lambda: self.text.event_generate("<<Paste>>"))
        edit_menu.add_command(label="Select All", command=self.select_all,
                              accelerator="Ctrl+A")
        edit_menu.add_command(label="Find...", command=self.find_text,
                              accelerator="Ctrl+F")

        help_menu = tk.Menu(menu, tearoff=0)
        menu.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.about)

    def _bind_events(self):
        self.root.protocol("WM_DELETE_WINDOW", self.close)
        self.text.bind("<<Modified>>", self._on_modified)
        self.text.bind("<KeyRelease>", self._on_key_release)
        self.text.bind("<ButtonRelease-1>", self._on_key_release)
        self.root.bind("<Control-o>", lambda event: self.open_file())
        self.root.bind("<Control-s>", lambda event: self.save_file())
        self.root.bind("<Control-Shift-S>", lambda event: self.save_as())
        self.root.bind("<Control-f>", lambda event: self.find_text())
        self.root.bind("<Control-a>", lambda event: self.select_all())
        self.root.bind("<Control-z>", lambda event: self.undo())
        self.root.bind("<Control-y>", lambda event: self.redo())

    def _yview(self, *args):
        self.text.yview(*args)
        self.line_numbers.yview(*args)

    def _update_line_numbers(self):
        try:
            first = int(self.text.index("@0,0").split(".")[0])
            last = int(self.text.index("@0,%d" % self.text.winfo_height()).split(".")[0])
            numbers = "\n".join(str(i) for i in range(first, last + 2))
            self.line_numbers.config(state=tk.NORMAL)
            self.line_numbers.delete("1.0", tk.END)
            self.line_numbers.insert("1.0", numbers)
            self.line_numbers.config(state=tk.DISABLED)
        except Exception:
            pass

    def _on_key_release(self, event=None):
        self._update_line_numbers()
        self._set_status("Line %s, Column %s" %
                         tuple(self.text.index(tk.INSERT).split(".")))

    def _on_modified(self, event=None):
        if self._loading:
            self.text.edit_modified(False)
            return
        if self.text.edit_modified():
            self.modified = True
            self._update_title()
            self.text.edit_modified(False)
        self._update_line_numbers()

    def _set_status(self, value):
        self.status_var.set(value)

    def _update_title(self):
        name = os.path.basename(self.path) if self.path else "Untitled"
        marker = " *" if self.modified else ""
        self.root.title("%s - %s%s" % (APP_TITLE, name, marker))

    def _replace_text(self, value):
        self._loading = True
        try:
            self.text.delete("1.0", tk.END)
            self.text.insert("1.0", value)
            self.text.edit_reset()
            self.text.edit_modified(False)
            self.modified = False
        finally:
            self._loading = False
        self._update_title()
        self._update_line_numbers()

    def _confirm_discard(self):
        if not self.modified:
            return True
        answer = messagebox.askyesnocancel(
            "Unsaved changes",
            "The document has unsaved changes. Save them?"
        )
        if answer is None:
            return False
        if answer:
            return bool(self.save_file())
        return True

    def open_file(self):
        if not self._confirm_discard():
            return
        path = filedialog.askopenfilename(
            title="Open text or BigWorld resource",
            filetypes=[
                ("Text and XML", "*.txt *.xml *.py *.cfg *.def *.gui *.ini"),
                ("All files", "*.*")
            ]
        )
        if not path:
            return
        try:
            with open(path, "rb") as handle:
                raw = handle.read()
            if len(raw) >= 4 and struct.unpack_from("<I", raw, 0)[0] == BW_MAGIC:
                decoded, info = bw_decompile_bytes(raw, os.path.basename(path))
                text_value = decoded.decode("utf-8")
                self.path = None
                self.encoding = "utf-8"
                self._replace_text(text_value)
                self._set_status("PackedSection decoded | %d strings | v%d" %
                                 (info["string_count"], info["version"]))
                messagebox.showinfo(
                    "PackedSection decoded",
                    "The binary resource was decoded and opened as an unsaved XML document.\n"
                    "The original file was not changed.\n\n"
                    "Use Save As to write the XML."
                )
            else:
                encoding = _detect_encoding(raw)
                text_value = raw.decode(encoding, "replace")
                self.path = path
                self.encoding = encoding
                self._replace_text(text_value)
                self._set_status("Opened: %s (%s)" %
                                 (os.path.basename(path), encoding))
        except Exception as exc:
            messagebox.showerror("Open error", "%s\n\n%s" %
                                 (exc, traceback.format_exc()))

    def decode_packed_file(self):
        if not self._confirm_discard():
            return
        path = filedialog.askopenfilename(
            title="Select BigWorld PackedSection XML resource",
            filetypes=[("XML resources", "*.xml"), ("All files", "*.*")]
        )
        if not path:
            return
        try:
            decoded, info = bw_decompile_file(path)
            self.path = None
            self.encoding = "utf-8"
            self._replace_text(decoded.decode("utf-8"))
            self._set_status("Decoded PackedSection | v%d | %d strings" %
                             (info["version"], info["string_count"]))
            messagebox.showinfo(
                "Decode complete",
                "PackedSection decoded successfully.\n"
                "Original file was not modified.\n\n"
                "Save the resulting XML with File > Save As."
            )
        except Exception as exc:
            messagebox.showerror("Decode error", "%s\n\n%s" %
                                 (exc, traceback.format_exc()))


    def export_primitives_obj(self):
        path = filedialog.askopenfilename(
            title="Select WoT primitives_processed file",
            filetypes=[("Processed primitives", "*.primitives_processed"),
                       ("All files", "*.*")]
        )
        if not path:
            return
        try:
            if os.path.getsize(path) > MAX_FILE_SIZE:
                raise PrimitivesProcessedError("File exceeds configured maximum size")
            with open(path, "rb") as handle:
                data = handle.read()
            mesh = primitives_decode_mesh(data)
            default_output = os.path.splitext(path)[0] + ".obj"
            output_path = filedialog.asksaveasfilename(
                title="Save Wavefront OBJ",
                initialdir=os.path.dirname(path),
                initialfile=os.path.basename(default_output),
                defaultextension=".obj",
                filetypes=[("Wavefront OBJ", "*.obj"), ("All files", "*.*")]
            )
            if not output_path:
                return
            primitives_export_obj(mesh, output_path)
            companion = os.path.splitext(path)[0] + ".visual_processed"
            visual_note = ("\nCompanion visual file found: %s" % os.path.basename(companion)
                           if os.path.isfile(companion) else
                           "\nCompanion .visual_processed file was not found.")
            self._set_status("OBJ exported | %d vertices | %d triangles" %
                             (mesh["vertex_count"], mesh["face_count"]))
            messagebox.showinfo(
                "OBJ export complete",
                "Exported geometry successfully.\n\n"
                "Vertices: %d\nTriangles: %d\nVertex layout: %s\nUV coordinates: %s"
                "\n\nThe OBJ contains mesh geometry and UVs. Material assignments,"
                " normals and visual render-set grouping are not yet exported."
                % (mesh["vertex_count"], mesh["face_count"], mesh["vertex_type"],
                   "yes" if mesh["uvs"] else "no") + visual_note
            )
        except Exception as exc:
            messagebox.showerror("Primitives export error", "%s\n\n%s" %
                                 (exc, traceback.format_exc()))

    def save_file(self):
        if not self.path:
            return self.save_as()
        try:
            value = self.text.get("1.0", "end-1c")
            if self.encoding.lower().replace("_", "-") in ("utf-8", "utf8"):
                raw = value.encode("utf-8")
            else:
                raw = value.encode(self.encoding, "strict")
            temp_path = self.path + ".bwtext.tmp"
            backup_path = self.path + ".bwtext.bak"
            with open(temp_path, "wb") as handle:
                handle.write(raw)
                handle.flush()
                try:
                    os.fsync(handle.fileno())
                except Exception:
                    pass
            moved_original = False
            try:
                if os.path.exists(backup_path):
                    os.remove(backup_path)
                if os.path.exists(self.path):
                    os.rename(self.path, backup_path)
                    moved_original = True
                os.rename(temp_path, self.path)
            except Exception:
                if moved_original and not os.path.exists(self.path) and os.path.exists(backup_path):
                    os.rename(backup_path, self.path)
                raise
            if os.path.exists(backup_path):
                try:
                    os.remove(backup_path)
                except Exception:
                    pass
            self.modified = False
            self.text.edit_modified(False)
            self._update_title()
            self._set_status("Saved: %s" % os.path.basename(self.path))
            return True
        except Exception as exc:
            messagebox.showerror("Save error", str(exc))
            return False

    def save_as(self):
        path = filedialog.asksaveasfilename(
            title="Save document as",
            defaultextension=".xml",
            filetypes=[("XML", "*.xml"), ("Text", "*.txt"), ("All files", "*.*")]
        )
        if not path:
            return False
        old_path, old_encoding = self.path, self.encoding
        self.path, self.encoding = path, "utf-8"
        if self.save_file():
            return True
        self.path, self.encoding = old_path, old_encoding
        self._update_title()
        return False

    def find_text(self):
        query = simpledialog.askstring("Find", "Find text:")
        if not query:
            return
        start = self.text.index(tk.INSERT)
        found = self.text.search(query, start, stopindex=tk.END, nocase=True)
        if not found:
            found = self.text.search(query, "1.0", stopindex=start, nocase=True)
        if found:
            end = "%s+%dc" % (found, len(query))
            self.text.tag_remove(tk.SEL, "1.0", tk.END)
            self.text.tag_add(tk.SEL, found, end)
            self.text.mark_set(tk.INSERT, end)
            self.text.see(found)
            self.text.focus_set()
            self._set_status("Found: %s" % query)
        else:
            messagebox.showinfo("Find", "Text not found.")

    def select_all(self):
        self.text.tag_add(tk.SEL, "1.0", tk.END)
        self.text.mark_set(tk.INSERT, "1.0")
        self.text.see(tk.INSERT)
        return "break"

    def undo(self):
        try:
            self.text.edit_undo()
        except Exception:
            pass
        return "break"

    def redo(self):
        try:
            self.text.edit_redo()
        except Exception:
            pass
        return "break"

    def about(self):
        messagebox.showinfo(
            "About",
            "%s\n\nStandalone text editor with PackedSection and primitives_processed tools.\n"
            "Python 2.7 / Python 3\n\n"
            "PackedSection source format: BigWorld Engine." % APP_TITLE
        )

    def close(self):
        if self._confirm_discard():
            self.root.destroy()



# ---------------------------------------------------------------------------
# BigWorld Model Editor: optional OpenGL viewport and basic mesh tools.
# Python 2.7 compatible. Requires PyOpenGL and pyopengltk for 3D display.
# ---------------------------------------------------------------------------

try:
    from OpenGL import GL, GLU
    from pyopengltk import OpenGLFrame
    HAS_OPENGL_VIEWPORT = True
    OPENGL_IMPORT_ERROR = None
except Exception as _opengl_import_exc:
    GL = None
    GLU = None
    OpenGLFrame = None
    HAS_OPENGL_VIEWPORT = False
    OPENGL_IMPORT_ERROR = _opengl_import_exc


def _mesh_empty(name):
    return {
        "name": name,
        "positions": [],
        "uvs": [],
        "faces": [],
        "groups": [],
        "vertex_type": "editor_mesh",
        "vertex_count": 0,
        "face_count": 0
    }


def _mesh_finish(mesh):
    mesh["vertex_count"] = len(mesh["positions"])
    mesh["face_count"] = len(mesh["faces"])
    return mesh


def create_cube_mesh(size=1.0):
    h = float(size) * 0.5
    mesh = _mesh_empty("Cube")
    # Separate face vertices provide correct flat normals and simple UVs.
    faces_data = [
        ((0, 0, 1), [(-h,-h,h),(h,-h,h),(h,h,h),(-h,h,h)]),
        ((0, 0,-1), [(h,-h,-h),(-h,-h,-h),(-h,h,-h),(h,h,-h)]),
        ((1, 0, 0), [(h,-h,h),(h,-h,-h),(h,h,-h),(h,h,h)]),
        ((-1,0, 0),[(-h,-h,-h),(-h,-h,h),(-h,h,h),(-h,h,-h)]),
        ((0, 1, 0), [(-h,h,h),(h,h,h),(h,h,-h),(-h,h,-h)]),
        ((0,-1, 0), [(-h,-h,-h),(h,-h,-h),(h,-h,h),(-h,-h,h)])
    ]
    uv = [(0,0),(1,0),(1,1),(0,1)]
    for normal, corners in faces_data:
        base = len(mesh["positions"])
        mesh["positions"].extend(corners)
        mesh["uvs"].extend(uv)
        mesh["faces"].extend([
            (base, base+1, base+2),
            (base, base+2, base+3)
        ])
    return _mesh_finish(mesh)


def create_sphere_mesh(radius=1.0, rings=16, segments=24):
    mesh = _mesh_empty("Sphere")
    rings = max(3, int(rings))
    segments = max(3, int(segments))
    for y in range(rings + 1):
        v = float(y) / float(rings)
        phi = -1.5707963267948966 + v * 3.141592653589793
        cp = __import__("math").cos(phi)
        sp = __import__("math").sin(phi)
        for x in range(segments + 1):
            u = float(x) / float(segments)
            theta = u * 6.283185307179586
            mesh["positions"].append((
                radius * cp * __import__("math").cos(theta),
                radius * sp,
                radius * cp * __import__("math").sin(theta)
            ))
            mesh["uvs"].append((u, 1.0-v))
    for y in range(rings):
        for x in range(segments):
            a = y * (segments + 1) + x
            b = a + segments + 1
            mesh["faces"].append((a, b, a+1))
            mesh["faces"].append((a+1, b, b+1))
    return _mesh_finish(mesh)


def create_cylinder_mesh(radius=1.0, height=2.0, segments=32):
    mesh = _mesh_empty("Cylinder")
    segments = max(3, int(segments))
    half = float(height) * 0.5
    # Side wall: duplicated seam vertices for continuous UV coordinates.
    for i in range(segments + 1):
        angle = i * 6.283185307179586 / float(segments)
        x = radius * __import__("math").cos(angle)
        z = radius * __import__("math").sin(angle)
        u = float(i) / float(segments)
        mesh["positions"].append((x, -half, z))
        mesh["positions"].append((x, half, z))
        mesh["uvs"].append((u, 0.0))
        mesh["uvs"].append((u, 1.0))
    for i in range(segments):
        a = i * 2
        b = a + 2
        mesh["faces"].append((a, b, a+1))
        mesh["faces"].append((a+1, b, b+1))
    # Caps use separate center/ring vertices.
    for top in (False, True):
        center_index = len(mesh["positions"])
        y = half if top else -half
        mesh["positions"].append((0.0, y, 0.0))
        mesh["uvs"].append((0.5, 0.5))
        ring_start = len(mesh["positions"])
        for i in range(segments):
            angle = i * 6.283185307179586 / float(segments)
            x = radius * __import__("math").cos(angle)
            z = radius * __import__("math").sin(angle)
            mesh["positions"].append((x, y, z))
            mesh["uvs"].append((0.5 + 0.5*x/radius, 0.5 + 0.5*z/radius))
        for i in range(segments):
            a = ring_start + i
            b = ring_start + ((i + 1) % segments)
            if top:
                mesh["faces"].append((center_index, a, b))
            else:
                mesh["faces"].append((center_index, b, a))
    return _mesh_finish(mesh)


def create_box_mesh(width=1.0, height=1.0, depth=1.0):
    mesh = create_cube_mesh(1.0)
    for i, p in enumerate(mesh["positions"]):
        mesh["positions"][i] = (p[0]*float(width), p[1]*float(height), p[2]*float(depth))
    mesh["name"] = "Box"
    return _mesh_finish(mesh)


def create_prism_mesh(radius=0.5, height=1.0, sides=6):
    sides=max(3,int(sides)); mesh=_mesh_empty("Prism"); half=float(height)*0.5
    for y, top in ((-half,False),(half,True)):
        center=len(mesh["positions"]); mesh["positions"].append((0,y,0)); mesh["uvs"].append((.5,.5))
        start=len(mesh["positions"])
        for i in range(sides):
            a=2.0*math.pi*i/sides; x=radius*math.cos(a); z=radius*math.sin(a)
            mesh["positions"].append((x,y,z)); mesh["uvs"].append((.5+.5*math.cos(a),.5+.5*math.sin(a)))
        for i in range(sides):
            a=start+i; b=start+(i+1)%sides
            mesh["faces"].append((center,a,b) if not top else (center,b,a))
    start=len(mesh["positions"])
    for i in range(sides+1):
        a=2.0*math.pi*i/sides; x=radius*math.cos(a); z=radius*math.sin(a)
        mesh["positions"].extend(((x,-half,z),(x,half,z)))
        mesh["uvs"].extend(((float(i)/sides,0),(float(i)/sides,1)))
    for i in range(sides):
        a=start+2*i; b=a+2
        mesh["faces"].extend(((a,b,a+1),(a+1,b,b+1)))
    return _mesh_finish(mesh)


def create_pyramid_mesh(radius=0.5, height=1.0, sides=4, top_radius=0.0):
    sides=max(3,int(sides)); mesh=_mesh_empty("Pyramid"); half=float(height)*0.5
    # bottom cap
    mesh["positions"].append((0,-half,0)); mesh["uvs"].append((.5,.5)); base=len(mesh["positions"])
    for i in range(sides):
        a=2*math.pi*i/sides; mesh["positions"].append((radius*math.cos(a),-half,radius*math.sin(a))); mesh["uvs"].append((.5+.5*math.cos(a),.5+.5*math.sin(a)))
    for i in range(sides): mesh["faces"].append((0,base+(i+1)%sides,base+i))
    top_start=len(mesh["positions"])
    for i in range(sides):
        a=2*math.pi*i/sides; mesh["positions"].append((top_radius*math.cos(a),half,top_radius*math.sin(a))); mesh["uvs"].append((float(i)/sides,1))
    if top_radius <= 1e-9:
        apex=len(mesh["positions"]); mesh["positions"].append((0,half,0)); mesh["uvs"].append((.5,1))
        for i in range(sides): mesh["faces"].append((base+i,base+(i+1)%sides,apex))
    else:
        for i in range(sides):
            a=base+i; b=base+(i+1)%sides; c=top_start+(i+1)%sides; d=top_start+i
            mesh["faces"].extend(((a,b,c),(a,c,d)))
    return _mesh_finish(mesh)


def create_cone_mesh(radius=0.5, height=1.0, segments=32):
    return create_pyramid_mesh(radius, height, segments, 0.0)


def create_torus_mesh(major_radius=0.75, minor_radius=0.25, major_segments=32, minor_segments=12):
    mesh=_mesh_empty("Torus"); major_segments=max(3,int(major_segments)); minor_segments=max(3,int(minor_segments))
    for i in range(major_segments+1):
        u=float(i)/major_segments*2*math.pi
        for j in range(minor_segments+1):
            v=float(j)/minor_segments*2*math.pi
            r=major_radius+minor_radius*math.cos(v)
            mesh["positions"].append((r*math.cos(u),minor_radius*math.sin(v),r*math.sin(u)))
            mesh["uvs"].append((float(i)/major_segments,float(j)/minor_segments))
    row=minor_segments+1
    for i in range(major_segments):
        for j in range(minor_segments):
            a=i*row+j; b=(i+1)*row+j
            mesh["faces"].extend(((a,b,a+1),(a+1,b,b+1)))
    return _mesh_finish(mesh)


def transform_mesh(mesh, scale=(1,1,1), position=(0,0,0)):
    sx,sy,sz=[float(v) for v in scale]; px,py,pz=[float(v) for v in position]
    for i,p in enumerate(mesh["positions"]):
        mesh["positions"][i]=(p[0]*sx+px,p[1]*sy+py,p[2]*sz+pz)
    return _mesh_finish(mesh)


def import_obj_mesh(path):
    mesh = _mesh_empty(os.path.splitext(os.path.basename(path))[0])
    source_positions = []
    source_uvs = []
    group_name = "default"
    group_starts = []
    vertex_map = {}
    with open(path, "rb") as handle:
        raw_lines = handle.readlines()
    for raw_line in raw_lines:
        try:
            line = raw_line.decode("utf-8", "replace").strip()
        except Exception:
            line = raw_line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split()
        if parts[0] == "v" and len(parts) >= 4:
            source_positions.append(tuple(float(v) for v in parts[1:4]))
        elif parts[0] == "vt" and len(parts) >= 3:
            source_uvs.append((float(parts[1]), float(parts[2])))
        elif parts[0] in ("g", "o"):
            group_name = " ".join(parts[1:]) if len(parts) > 1 else "default"
        elif parts[0] == "f" and len(parts) >= 4:
            refs = []
            for token in parts[1:]:
                fields = token.split("/")
                vi = int(fields[0])
                if vi < 0:
                    vi = len(source_positions) + vi
                else:
                    vi -= 1
                ti = None
                if len(fields) > 1 and fields[1]:
                    ti = int(fields[1])
                    ti = len(source_uvs) + ti if ti < 0 else ti - 1
                if vi < 0 or vi >= len(source_positions):
                    raise ValueError("OBJ face references an invalid vertex")
                if ti is not None and (ti < 0 or ti >= len(source_uvs)):
                    raise ValueError("OBJ face references an invalid UV")
                key = (vi, ti)
                if key not in vertex_map:
                    vertex_map[key] = len(mesh["positions"])
                    mesh["positions"].append(source_positions[vi])
                    mesh["uvs"].append(source_uvs[ti] if ti is not None else (0.0, 0.0))
                refs.append(vertex_map[key])
            first_face = len(mesh["faces"])
            for i in range(1, len(refs)-1):
                mesh["faces"].append((refs[0], refs[i], refs[i+1]))
            group_starts.append((group_name, first_face, len(mesh["faces"])-first_face))
    if not mesh["faces"]:
        raise ValueError("OBJ contains no polygon faces")
    for name, start, count in group_starts:
        mesh["groups"].append({
            "name": name, "start_index": start * 3,
            "primitive_count": count,
            "start_vertex": 0, "vertex_count": len(mesh["positions"])
        })
    return _mesh_finish(mesh)


def export_obj_mesh(mesh, output_path):
    has_uv = bool(mesh.get("uvs"))
    with open(output_path, "wb") as handle:
        def line(value):
            handle.write((value + "\n").encode("ascii"))
        line("# Exported by BigWorld Model Editor")
        line("o " + re.sub(r"[^A-Za-z0-9_.-]", "_", mesh.get("name", "BigWorldMesh")))
        for p in mesh["positions"]:
            line("v %.9g %.9g %.9g" % p)
        if has_uv:
            for uv in mesh["uvs"]:
                line("vt %.9g %.9g" % uv)
        for face in mesh["faces"]:
            a, b, c = [int(v)+1 for v in face]
            if has_uv:
                line("f %d/%d %d/%d %d/%d" % (a,a,b,b,c,c))
            else:
                line("f %d %d %d" % (a,b,c))


if HAS_OPENGL_VIEWPORT:
    class BigWorldViewport(OpenGLFrame):
        def __init__(self, master, **kwargs):
            OpenGLFrame.__init__(self, master, **kwargs)
            self.mesh = None
            self.rot_x = 22.0
            self.rot_y = -35.0
            self.pan_x = 0.0
            self.pan_y = 0.0
            self.distance = 5.0
            self.wireframe = False
            self._mouse = None
            self.bind("<ButtonPress-1>", self._start_orbit)
            self.bind("<B1-Motion>", self._orbit)
            self.bind("<ButtonPress-3>", self._start_pan)
            self.bind("<B3-Motion>", self._pan)
            self.bind("<MouseWheel>", self._wheel)
            self.bind("<Button-4>", lambda e: self._zoom(0.85))
            self.bind("<Button-5>", lambda e: self._zoom(1.18))

        def initgl(self):
            GL.glClearColor(0.105, 0.12, 0.15, 1.0)
            GL.glEnable(GL.GL_DEPTH_TEST)
            GL.glEnable(GL.GL_NORMALIZE)
            GL.glShadeModel(GL.GL_SMOOTH)
            GL.glEnable(GL.GL_LIGHTING)
            GL.glEnable(GL.GL_LIGHT0)
            GL.glLightfv(GL.GL_LIGHT0, GL.GL_POSITION, (4.0, 7.0, 6.0, 1.0))
            GL.glLightfv(GL.GL_LIGHT0, GL.GL_DIFFUSE, (0.95, 0.95, 0.95, 1.0))
            GL.glLightModelfv(GL.GL_LIGHT_MODEL_AMBIENT, (0.28, 0.28, 0.28, 1.0))

        def set_mesh(self, mesh):
            self.mesh = mesh
            self.distance = 5.0
            self.pan_x = self.pan_y = 0.0
            self.tkExpose(None)

        def _start_orbit(self, event):
            self._mouse = (event.x, event.y)

        def _orbit(self, event):
            if self._mouse is None:
                return
            dx, dy = event.x-self._mouse[0], event.y-self._mouse[1]
            self.rot_y += dx * 0.65
            self.rot_x = max(-89.0, min(89.0, self.rot_x + dy * 0.65))
            self._mouse = (event.x, event.y)
            self.tkExpose(None)

        def _start_pan(self, event):
            self._mouse = (event.x, event.y)

        def _pan(self, event):
            if self._mouse is None:
                return
            dx, dy = event.x-self._mouse[0], event.y-self._mouse[1]
            scale = self.distance * 0.002
            self.pan_x += dx * scale
            self.pan_y -= dy * scale
            self._mouse = (event.x, event.y)
            self.tkExpose(None)

        def _wheel(self, event):
            self._zoom(0.85 if event.delta > 0 else 1.18)

        def _zoom(self, factor):
            self.distance = max(0.25, min(5000.0, self.distance * factor))
            self.tkExpose(None)

        def redraw(self):
            width = max(1, self.width)
            height = max(1, self.height)
            GL.glViewport(0, 0, width, height)
            GL.glClear(GL.GL_COLOR_BUFFER_BIT | GL.GL_DEPTH_BUFFER_BIT)
            GL.glMatrixMode(GL.GL_PROJECTION)
            GL.glLoadIdentity()
            GLU.gluPerspective(45.0, float(width)/float(height), 0.01, 10000.0)
            GL.glMatrixMode(GL.GL_MODELVIEW)
            GL.glLoadIdentity()
            GLU.gluLookAt(
                self.pan_x, self.pan_y, self.distance,
                self.pan_x, self.pan_y, 0.0,
                0.0, 1.0, 0.0
            )
            GL.glRotatef(self.rot_x, 1.0, 0.0, 0.0)
            GL.glRotatef(self.rot_y, 0.0, 1.0, 0.0)
            self._draw_grid()
            if self.mesh:
                self._draw_mesh(self.mesh)

        def _draw_grid(self):
            GL.glDisable(GL.GL_LIGHTING)
            GL.glLineWidth(1.0)
            GL.glBegin(GL.GL_LINES)
            for i in range(-10, 11):
                shade = 0.30 if i == 0 else 0.19
                GL.glColor3f(shade, shade, shade)
                GL.glVertex3f(float(i), 0.0, -10.0)
                GL.glVertex3f(float(i), 0.0, 10.0)
                GL.glVertex3f(-10.0, 0.0, float(i))
                GL.glVertex3f(10.0, 0.0, float(i))
            GL.glColor3f(0.85, 0.20, 0.18)
            GL.glVertex3f(0, 0, 0); GL.glVertex3f(2, 0, 0)
            GL.glColor3f(0.20, 0.80, 0.28)
            GL.glVertex3f(0, 0, 0); GL.glVertex3f(0, 2, 0)
            GL.glColor3f(0.20, 0.45, 0.95)
            GL.glVertex3f(0, 0, 0); GL.glVertex3f(0, 0, 2)
            GL.glEnd()
            GL.glEnable(GL.GL_LIGHTING)

        def _draw_mesh(self, mesh):
            positions = mesh.get("positions", [])
            faces = mesh.get("faces", [])
            if not positions or not faces:
                return
            rgba = getattr(self, "material_color", (0.68, 0.73, 0.82, 1.0))
            GL.glColor4f(*rgba)
            if rgba[3] < 0.999:
                GL.glEnable(GL.GL_BLEND)
                GL.glBlendFunc(GL.GL_SRC_ALPHA, GL.GL_ONE_MINUS_SRC_ALPHA)
                GL.glDepthMask(False)
            else:
                GL.glDisable(GL.GL_BLEND)
                GL.glDepthMask(True)
            GL.glPolygonMode(GL.GL_FRONT_AND_BACK,
                             GL.GL_LINE if self.wireframe else GL.GL_FILL)
            GL.glBegin(GL.GL_TRIANGLES)
            for face in faces:
                try:
                    a, b, c = [positions[int(i)] for i in face]
                except Exception:
                    continue
                ux, uy, uz = b[0]-a[0], b[1]-a[1], b[2]-a[2]
                vx, vy, vz = c[0]-a[0], c[1]-a[1], c[2]-a[2]
                nx = uy*vz - uz*vy
                ny = uz*vx - ux*vz
                nz = ux*vy - uy*vx
                length = (nx*nx + ny*ny + nz*nz) ** 0.5
                if length > 1.0e-12:
                    GL.glNormal3f(nx/length, ny/length, nz/length)
                for p in (a, b, c):
                    GL.glVertex3f(float(p[0]), float(p[1]), float(p[2]))
            GL.glEnd()
            GL.glPolygonMode(GL.GL_FRONT_AND_BACK, GL.GL_FILL)
            GL.glDepthMask(True)
else:
    BigWorldViewport = None


class BigWorldModelEditorWindow(object):
    """Parametric mesh editor. Coordinates and dimensions are in metres."""
    def __init__(self, master):
        self.master=master; self.window=tk.Toplevel(master)
        self.window.title("BigWorld Model Editor - 3D Model")
        self.window.geometry("1180x760"); self.window.minsize(850,560)
        self.mesh=None; self.texture_path=None; self.material=(0.68,0.73,0.82,1.0)
        self.vars={}
        self._build()

    def _var(self, name, value):
        var=tk.StringVar(); var.set(str(value)); self.vars[name]=var; return var

    def _field(self, parent, label, name, value, row, col=0, width=9):
        tk.Label(parent,text=label).grid(row=row,column=col,sticky=tk.W,padx=3,pady=2)
        ent=tk.Entry(parent,textvariable=self._var(name,value),width=width)
        ent.grid(row=row,column=col+1,sticky=tk.W,padx=3,pady=2)
        return ent

    def _build(self):
        top=tk.Frame(self.window,bd=1,relief=tk.GROOVE); top.pack(side=tk.TOP,fill=tk.X)
        for label,cmd in (("Import OBJ",self.open_obj),("Open .primitives_processed",self.open_primitives),
                          ("Export .obj",self.export_obj),("Export BW Pack",self.export_bw_legacy),
                          ("Export BW/Core Pack",self.export_bw_core),("Export .dds",self.export_dds)):
            tk.Button(top,text=label,command=cmd,padx=5,pady=3).pack(side=tk.LEFT,padx=2,pady=3)
        body=tk.Frame(self.window); body.pack(fill=tk.BOTH,expand=True)
        panel=tk.Frame(body,width=265,bd=1,relief=tk.GROOVE); panel.pack(side=tk.LEFT,fill=tk.Y); panel.pack_propagate(False)
        tk.Label(panel,text="Geometry templates",font=("TkDefaultFont",10,"bold")).pack(anchor=tk.W,padx=8,pady=(8,2))
        self.template=tk.StringVar(); self.template.set("Cube")
        choices=("Cube","Parallelepiped","Prism","Pyramid","Sphere","Cylinder","Cone","Torus")
        tk.OptionMenu(panel,self.template,*choices).pack(fill=tk.X,padx=7)
        dims=tk.LabelFrame(panel,text="Dimensions (metres)"); dims.pack(fill=tk.X,padx=6,pady=6)
        self._field(dims,"Width X","width",1.0,0); self._field(dims,"Height Y","height",1.0,1)
        self._field(dims,"Depth Z","depth",1.0,2); self._field(dims,"Radius","radius",0.5,3)
        self._field(dims,"Top radius","top_radius",0.0,4); self._field(dims,"Major radius","major_radius",0.75,5)
        self._field(dims,"Minor radius","minor_radius",0.25,6)
        self._field(dims,"Sides / segments","segments",32,7); self._field(dims,"Rings","rings",16,8)
        pos=tk.LabelFrame(panel,text="Position (metres)"); pos.pack(fill=tk.X,padx=6,pady=4)
        self._field(pos,"X","pos_x",0.0,0); self._field(pos,"Y","pos_y",0.0,1); self._field(pos,"Z","pos_z",0.0,2)
        tk.Button(panel,text="Create / Apply parameters",command=self.apply_parameters).pack(fill=tk.X,padx=7,pady=5)
        tk.Button(panel,text="Load .dds texture",command=self.load_dds).pack(fill=tk.X,padx=7,pady=2)
        tk.Button(panel,text="Set colour / alpha",command=self.choose_colour).pack(fill=tk.X,padx=7,pady=2)
        self.texture_label=tk.StringVar(); self.texture_label.set("Texture: none")
        tk.Label(panel,textvariable=self.texture_label,wraplength=240,justify=tk.LEFT).pack(fill=tk.X,padx=7,pady=4)
        tk.Label(panel,text="Note: model dimensions use metres. The DDS is retained as source data; preview sampling and BC3 compression are separate follow-up steps.",wraplength=245,justify=tk.LEFT,fg="#555555").pack(fill=tk.X,padx=7,pady=8)
        if not HAS_OPENGL_VIEWPORT:
            message=("3D viewport dependencies are missing.\n\nInstall for Python 2.7:\n"
                     "C:\\Python27\\python.exe -m pip install PyOpenGL==3.1.6 pyopengltk==0.0.4\n\n%s" % OPENGL_IMPORT_ERROR)
            tk.Label(body,text=message,justify=tk.LEFT,padx=20,pady=20).pack(fill=tk.BOTH,expand=True); self.viewport=None
        else:
            self.viewport=BigWorldViewport(body); self.viewport.pack(side=tk.LEFT,fill=tk.BOTH,expand=True)
            self.viewport.material_color=self.material
        self.info=tk.StringVar(); self.info.set("Ready | metres | Left: orbit | Right: pan | Wheel: zoom")
        tk.Label(self.window,textvariable=self.info,anchor=tk.W,bd=1,relief=tk.SUNKEN).pack(side=tk.BOTTOM,fill=tk.X)
        self.apply_parameters()

    def _number(self,key,default):
        value=float(self.vars[key].get())
        if not (-1000000.0 < value < 1000000.0): raise ValueError("Parameter %s is outside the allowed range" % key)
        return value

    def apply_parameters(self):
        try:
            w=self._number("width",1); h=self._number("height",1); d=self._number("depth",1)
            r=self._number("radius",.5); tr=self._number("top_radius",0)
            mr=self._number("major_radius",.75); nr=self._number("minor_radius",.25)
            seg=max(3,min(256,int(self._number("segments",32))))
            rings=max(3,min(128,int(self._number("rings",16))))
            kind=self.template.get()
            if kind=="Cube": mesh=create_cube_mesh(w)
            elif kind=="Parallelepiped": mesh=create_box_mesh(w,h,d)
            elif kind=="Prism": mesh=create_prism_mesh(r,h,seg)
            elif kind=="Pyramid": mesh=create_pyramid_mesh(r,h,max(3,min(128,seg)),tr)
            elif kind=="Sphere": mesh=create_sphere_mesh(r,rings,seg)
            elif kind=="Cylinder": mesh=create_cylinder_mesh(r,h,seg)
            elif kind=="Cone": mesh=create_cone_mesh(r,h,seg)
            else: mesh=create_torus_mesh(mr,nr,seg,max(3,min(128,rings)))
            px=self._number("pos_x",0); py=self._number("pos_y",0); pz=self._number("pos_z",0)
            mesh=transform_mesh(mesh,(1,1,1),(px,py,pz))
            self.set_mesh(mesh)
        except Exception as exc:
            messagebox.showerror("Invalid geometry parameters",str(exc))

    def set_mesh(self,mesh):
        self.mesh=_mesh_finish(mesh)
        if self.viewport:
            self.viewport.material_color=self.material; self.viewport.set_mesh(self.mesh)
        self.info.set("%s | %d vertices | %d triangles | dimensions in metres" %
                      (self.mesh.get("name","Mesh"),self.mesh["vertex_count"],self.mesh["face_count"]))

    def open_primitives(self):
        path=filedialog.askopenfilename(title="Open processed BigWorld geometry",filetypes=[("Processed primitives","*.primitives_processed"),("All files","*.*")])
        if not path:return
        try:
            with open(path,"rb") as f: mesh=primitives_decode_mesh(f.read())
            mesh["name"]=os.path.splitext(os.path.basename(path))[0]; self.set_mesh(mesh)
        except Exception as exc: messagebox.showerror("3D import error",str(exc))

    def open_obj(self):
        path=filedialog.askopenfilename(title="Import Wavefront OBJ",filetypes=[("Wavefront OBJ","*.obj"),("All files","*.*")])
        if not path:return
        try:self.set_mesh(import_obj_mesh(path))
        except Exception as exc:messagebox.showerror("OBJ import error",str(exc))

    def export_obj(self):
        if not self.mesh: messagebox.showinfo("Export OBJ","Create or import a mesh first."); return
        path=filedialog.asksaveasfilename(title="Export Wavefront OBJ",defaultextension=".obj",filetypes=[("Wavefront OBJ","*.obj")])
        if not path:return
        try: export_obj_mesh(self.mesh,path); messagebox.showinfo("Export OBJ","OBJ exported:\n%s"%path)
        except Exception as exc:messagebox.showerror("OBJ export error",str(exc))

    def load_dds(self):
        path=filedialog.askopenfilename(title="Load DDS texture",filetypes=[("DDS texture","*.dds"),("All files","*.*")])
        if not path:return
        try:
            with open(path,"rb") as f: header=f.read(128)
            if len(header)<128 or header[:4]!=b"DDS ": raise ValueError("Not a valid DDS file (missing DDS header)")
            self.texture_path=path; self.texture_label.set("Texture: %s"%os.path.basename(path))
            self.info.set("DDS loaded as source asset | %d bytes"%os.path.getsize(path))
        except Exception as exc:messagebox.showerror("DDS import error",str(exc))

    def export_dds(self):
        if not self.texture_path:
            messagebox.showinfo("Export DDS","Load a .dds texture first. This command preserves the loaded DDS without recompressing it."); return
        path=filedialog.asksaveasfilename(title="Export DDS texture",initialfile=os.path.basename(self.texture_path),defaultextension=".dds",filetypes=[("DDS texture","*.dds")])
        if not path:return
        try:shutil.copyfile(self.texture_path,path);messagebox.showinfo("Export DDS","DDS copied without recompression:\n%s"%path)
        except Exception as exc:messagebox.showerror("DDS export error",str(exc))

    def choose_colour(self):
        try:
            import tkColorChooser
            result=tkColorChooser.askcolor()
        except Exception:
            result=colorchooser.askcolor()
        if not result or not result[1]:return
        rgb=result[0]; alpha=simpledialog.askinteger("Alpha","Opacity (0-255):",initialvalue=int(self.material[3]*255),minvalue=0,maxvalue=255)
        if alpha is None:return
        self.material=(rgb[0]/255.0,rgb[1]/255.0,rgb[2]/255.0,alpha/255.0)
        if self.viewport:self.viewport.material_color=self.material;self.viewport.tkExpose(None)

    def _pack_not_ready(self,kind):
        message=("%s export is shown in the editor, but a valid BigWorld resource pack cannot be safely generated from the currently available sample set.\n\n"
                 "The repository sample data available to this editor contains *.primitives_processed and *.visual_processed, but not a verified classic *.primitives/*.visual pair. The processed visual is a PackedSection resource and needs a matching material/render-set structure.\n\n"
                 "I will implement the writer against real reference files rather than output files that look correct but crash or fail to load in the WoT client. Please provide one known-working complete pack for each target format.")%kind
        messagebox.showwarning(kind+" export",message)

    def export_bw_legacy(self): self._pack_not_ready("BW Pack (.model + .visual + .primitives)")
    def export_bw_core(self): self._pack_not_ready("BW/Core Pack (.model + .visual_processed + .primitives_processed)")

    def toggle_wireframe(self):
        if self.viewport:self.viewport.wireframe=not self.viewport.wireframe;self.viewport.tkExpose(None)

def _open_model_editor(self):
    BigWorldModelEditorWindow(self.root)


BigWorldTextEditor.open_model_editor = _open_model_editor


def main():
    root = tk.Tk()
    BigWorldTextEditor(root)
    root.mainloop()


if __name__ == "__main__":
    main()
