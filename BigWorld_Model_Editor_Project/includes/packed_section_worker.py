# -*- coding: utf-8 -*-
"""
Чистый исполнитель заданий PackedSection/XML.
Не пишет в лог, не показывает окна и не управляет GUI.
Совместимость: Python 2.7 / Python 3.
"""
import os
try:
    import Queue
except ImportError:
    import queue as Queue
import struct
import tempfile
import traceback
import xml.etree.ElementTree as ET

PACKED_MAGIC = 0x62A14E45
TYPE_DATA_SECTION = 0
TYPE_STRING = 1
TYPE_INT = 2
TYPE_FLOAT = 3
TYPE_BOOL = 4
TYPE_BLOB = 5
TYPE_ENCRYPTED = 6


class ResourceDecodeError(Exception):
    pass


def is_packed(data):
    return len(data) >= 5 and struct.unpack("<I", data[:4])[0] == PACKED_MAGIC


def _decode_value(value_type, raw):
    if value_type == TYPE_STRING:
        return raw.decode("utf-8", "strict")
    if value_type == TYPE_INT:
        sizes = {0: None, 1: "<b", 2: "<h", 4: "<i", 8: "<q"}
        if len(raw) not in sizes:
            raise ResourceDecodeError("Invalid PackedSection integer size: %d" % len(raw))
        if not raw:
            return "0"
        return str(struct.unpack(sizes[len(raw)], raw)[0])
    if value_type == TYPE_FLOAT:
        if not raw or len(raw) % 4:
            raise ResourceDecodeError("Invalid PackedSection float data length")
        values = struct.unpack("<" + ("f" * (len(raw) // 4)), raw)
        return " ".join("%.9g" % value for value in values)
    if value_type == TYPE_BOOL:
        if len(raw) not in (0, 1):
            raise ResourceDecodeError("Invalid PackedSection boolean size")
        return "true" if raw and raw[:1] != b"\x00" else "false"
    if value_type == TYPE_BLOB:
        import base64
        return base64.b64encode(raw).decode("ascii")
    if value_type == TYPE_ENCRYPTED:
        raise ResourceDecodeError("PackedSection contains encrypted data (TYPE_ENCRYPTED)")
    if value_type == TYPE_DATA_SECTION:
        raise ResourceDecodeError("Unexpected nested section value")
    raise ResourceDecodeError("Unknown PackedSection value type: %d" % value_type)


def decode_bytes(data, root_name="root"):
    """Decode PackedSection bytes or validate and return an ordinary XML document."""
    if not is_packed(data):
        try:
            text = data.decode("utf-8-sig") if not isinstance(data, type(u"")) else data
            root = ET.fromstring(text)
            return ET.tostring(root, encoding="utf-8")
        except Exception as error:
            raise ResourceDecodeError("Input is neither PackedSection nor valid UTF-8 XML: %s" % error)

    version = data[4] if isinstance(data[4], int) else ord(data[4])
    if version != 0:
        raise ResourceDecodeError("Unsupported PackedSection version: %d" % version)

    pos = 5
    strings = []
    while True:
        if pos >= len(data):
            raise ResourceDecodeError("PackedSection string table has no terminator")
        end = data.find(b"\x00", pos)
        if end < 0:
            raise ResourceDecodeError("Truncated PackedSection string table")
        if end == pos:
            pos += 1
            break
        try:
            strings.append(data[pos:end].decode("utf-8", "strict"))
        except UnicodeDecodeError as error:
            raise ResourceDecodeError("Invalid UTF-8 in PackedSection string table: %s" % error)
        pos = end + 1

    def parse_node(offset, limit, tag_name, depth):
        if depth > 256:
            raise ResourceDecodeError("PackedSection nesting limit exceeded")
        if offset < 0 or offset + 6 > limit or limit > len(data):
            raise ResourceDecodeError("PackedSection node header is out of bounds")
        child_count = struct.unpack("<H", data[offset:offset + 2])[0]
        descriptor = struct.unpack("<I", data[offset + 2:offset + 6])[0]
        own_length = descriptor & 0x0FFFFFFF
        own_type = (descriptor >> 28) & 0xF
        records_start = offset + 6
        records_end = records_start + child_count * 6
        if records_end > limit:
            raise ResourceDecodeError("PackedSection child table exceeds node boundary")
        if own_length > limit - records_end:
            raise ResourceDecodeError("PackedSection node value exceeds file boundary")
        element = ET.Element(tag_name)
        if own_length:
            element.text = _decode_value(own_type, data[records_end:records_end + own_length])
        elif own_type not in (TYPE_DATA_SECTION, TYPE_STRING, TYPE_INT,
                              TYPE_FLOAT, TYPE_BOOL, TYPE_BLOB):
            raise ResourceDecodeError("Invalid PackedSection node value type")
        cursor = records_end + own_length
        payload_base = records_end
        for index in range(child_count):
            record_offset = records_start + index * 6
            # Запись ребёнка: uint16 name_index, затем uint32 descriptor (формат BigWorld).\n            name_index, child_descriptor = struct.unpack("<HI", data[record_offset:record_offset + 6])
            child_end = child_descriptor & 0x0FFFFFFF
            child_type = (child_descriptor >> 28) & 0xF
            if name_index >= len(strings):
                raise ResourceDecodeError("PackedSection tag-name index is out of range")
            absolute_end = payload_base + child_end
            if absolute_end < cursor or absolute_end > limit:
                raise ResourceDecodeError("PackedSection child offset is invalid")
            child_name = strings[name_index]
            if child_type == TYPE_DATA_SECTION:
                child_element, consumed = parse_node(cursor, absolute_end, child_name, depth + 1)
                if consumed != absolute_end:
                    raise ResourceDecodeError("PackedSection nested section length mismatch")
                element.append(child_element)
            else:
                raw = data[cursor:absolute_end]
                child_element = ET.Element(child_name)
                child_element.text = _decode_value(child_type, raw)
                element.append(child_element)
            cursor = absolute_end
        return element, cursor

    root, consumed = parse_node(pos, len(data), root_name, 0)
    if consumed != len(data):
        raise ResourceDecodeError("Unexpected trailing bytes after PackedSection root")
    return ET.tostring(root, encoding="utf-8")


def _atomic_write(destination_path, data):
    destination_dir = os.path.dirname(os.path.abspath(destination_path))
    if not os.path.isdir(destination_dir):
        os.makedirs(destination_dir)
    fd, temporary_path = tempfile.mkstemp(
        prefix=".bw_tmp_", suffix=".tmp", dir=destination_dir
    )
    try:
        handle = os.fdopen(fd, "wb")
        try:
            handle.write(data)
            handle.flush()
        finally:
            handle.close()
        if os.path.exists(destination_path):
            os.remove(destination_path)
        os.rename(temporary_path, destination_path)
    except Exception:
        try:
            os.remove(temporary_path)
        except Exception:
            pass
        raise


def decode_file(source_path, destination_path):
    """Decode one resource atomically; the source is never modified."""
    with open(source_path, "rb") as handle:
        raw = handle.read()
    decoded = decode_bytes(raw)
    # Validate the generated XML before publishing it as a completed output.
    ET.fromstring(decoded)
    _atomic_write(destination_path, decoded)
    return {
        "format": "packed_section" if is_packed(raw) else "xml",
        "source_size": len(raw),
        "decoded_size": len(decoded)
    }


def run_task(task):
    """Единая точка входа. Всегда возвращает структурированный ответ."""
    operation = str(task.get("operation", "")).upper()
    source_path = task.get("source_path")
    destination_path = task.get("destination_path")
    result = {
        "status": "ERROR",
        "operation": operation,
        "source_file": source_path,
        "output_file": destination_path,
        "error_code": None,
        "error_type": None,
        "message": "",
        "details": "",
        "traceback": None,
        "warnings": []
    }
    try:
        if operation == "DECODE":
            if not source_path or not os.path.isfile(source_path):
                raise IOError("Source file does not exist: %s" % source_path)
            if not destination_path:
                raise ValueError("Destination path is required for DECODE")
            details = decode_file(source_path, destination_path)
            result.update({
                "status": "SUCCESS",
                "message": "Resource decoded and output XML validated",
                "details": details,
                "error_code": None
            })
        elif operation == "VALIDATE":
            if not source_path or not os.path.isfile(source_path):
                raise IOError("Source file does not exist: %s" % source_path)
            with open(source_path, "rb") as handle:
                raw = handle.read()
            decoded = decode_bytes(raw)
            ET.fromstring(decoded)
            result.update({
                "status": "SUCCESS",
                "message": "Resource validation completed",
                "details": {
                    "format": "packed_section" if is_packed(raw) else "xml",
                    "source_size": len(raw)
                },
                "error_code": None
            })
        elif operation == "ENCODE":
            result.update({
                "status": "UNSUPPORTED",
                "error_code": "ENCODE_NOT_IMPLEMENTED",
                "message": "PackedSection encoding is not implemented yet"
            })
        else:
            result.update({
                "status": "UNSUPPORTED",
                "error_code": "UNKNOWN_OPERATION",
                "message": "Unsupported worker operation: %s" % operation
            })
    except BaseException as error:
        result.update({
            "status": "ERROR",
            "error_code": "RESOURCE_PROCESSING_ERROR",
            "error_type": error.__class__.__name__,
            "message": str(error),
            "details": traceback.format_exc(),
            "traceback": traceback.format_exc()
        })
    return result
