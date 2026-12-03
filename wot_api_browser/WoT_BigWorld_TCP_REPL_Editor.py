# -*- coding: utf-8 -*-
"""
World of Tanks BigWorld TCP REPL Editor
Python 2.7 compatible.

TCP protocol:
    COMMAND <id> <size>\n
    <UTF-8 payload>

Server responses:
    HELLO <id> <size>\n
    RESULT <id> <size>\n
    ERROR <id> <size>\n
    END <id> 0\n
"""

import os
import sys
import json
import re
import shutil
import zipfile
import subprocess
import base64
import struct
import tempfile
import time
import xml.etree.ElementTree as ET
import socket
import threading
import Queue
import traceback
import py_compile
import tokenize
import token
import keyword
import __builtin__
import StringIO

import Tkinter as tk
import tkFont
import tkFileDialog
import tkMessageBox

try:
    import uncompyle2
except ImportError:
    uncompyle2 = None


# ----------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------

HOST = "127.0.0.1"
PORT = 2222

MAX_HEADER_SIZE = 128
MAX_RESPONSE_SIZE = 16 * 1024 * 1024

MIN_EDITOR_HEIGHT = 80
MIN_CONSOLE_HEIGHT = 80

CONTROL_HEIGHT = 38
INPUT_HEIGHT = 32
SASH_HEIGHT = 6

FIXED_FONT = ("Courier New", 12)

FONT_NAMES = (
    "Courier New",
    "Arial",
    "Times New Roman",
    "Verdana",
    "Tahoma",
    "Helvetica",
    "Consolas",
    "Cascadia Code",
)

FONT_SIZES = (
    10, 12, 14, 16, 18, 20,
    22, 24, 26, 28, 30, 32
)

LINE_NUMBER_FONT = ("Courier New", 12)
LINE_NUMBER_WIDTH = 48

SEARCH_POPUP_MAX_ROWS = 10

SYNTAX_UPDATE_DELAY = 180


# ----------------------------------------------------------------------
# Encoding helpers
# ----------------------------------------------------------------------

def to_bytes(value):
    if isinstance(value, unicode):
        return value.encode("utf-8")
    return str(value)


def to_unicode(value):
    if isinstance(value, unicode):
        return value

    try:
        return value.decode("utf-8")
    except Exception:
        return value.decode("utf-8", "replace")


# ----------------------------------------------------------------------
# Main application
# ----------------------------------------------------------------------

# ----------------------------------------------------------------------
# Integrated BigWorld PackedSection XML decoder
# ----------------------------------------------------------------------

BW_LOG_FILE = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "BigWorldDecompiler_log.txt"
)

BW_MAGIC = 0x62A14E45
BW_SECTION = 0
BW_STRING = 1
BW_INT = 2
BW_FLOAT = 3
BW_BOOL = 4
BW_BLOB = 5
BW_ENCRYPTED_BLOB = 6


def bw_log(message):
    """Append decoder diagnostics to the persistent BigWorld log."""
    try:
        stamp = time.strftime("%Y-%m-%d %H:%M:%S")
        line = u"[%s] %s\n" % (stamp, to_unicode(message))
        with open(BW_LOG_FILE, "ab") as handle:
            handle.write(line.encode("utf-8", "replace"))
    except Exception:
        try:
            sys.stderr.write("BigWorld log write failed: %s\n" %
                             traceback.format_exc())
        except Exception:
            pass


def bw_byte_value(value):
    return value if isinstance(value, int) else ord(value)


def bw_hex(value):
    return value.encode("hex") if hasattr(value, "encode") else value.hex()


def bw_load_strings(data, position):
    result = []
    while True:
        end = data.find(b"\x00", position)
        if end < 0:
            raise ValueError("unterminated string table")
        raw = data[position:end]
        position = end + 1
        if raw == b"":
            return result, position
        result.append(raw.decode("utf-8", "strict"))


def bw_read_header(data, offset, strings):
    if offset + 2 > len(data):
        raise ValueError("truncated section header at 0x%X" % offset)

    count = struct.unpack_from("<H", data, offset)[0]
    records_offset = offset + 2
    data_base = offset + 2 + count * 6 + 4
    if data_base > len(data):
        raise ValueError("section header exceeds file")

    records = []
    for index in range(count + 1):
        position = records_offset + index * 6
        record_size = 6 if index < count else 4
        if position + record_size > len(data):
            raise ValueError(
                "truncated section records at 0x%X" % position
            )

        packed = struct.unpack_from("<I", data, position)[0]
        value_position = packed & 0x0FFFFFFF
        value_type = (packed >> 28) & 0x0F
        key = None
        if index < count:
            key = struct.unpack_from("<H", data, position + 4)[0]
            if key >= len(strings):
                raise ValueError("invalid string index %d" % key)
        records.append((value_position, value_type, key))

    return count, records, data_base


def bw_decode(raw, value_type):
    if value_type == BW_STRING:
        return raw.decode("utf-8", "strict")

    if value_type == BW_INT:
        if len(raw) == 0:
            return "0"
        if len(raw) == 1:
            return str(struct.unpack("<b", raw)[0])
        if len(raw) == 2:
            return str(struct.unpack("<h", raw)[0])
        if len(raw) == 4:
            return str(struct.unpack("<i", raw)[0])
        return "0x" + bw_hex(raw)

    if value_type == BW_FLOAT:
        if not raw:
            return "0.0"
        if len(raw) % 4:
            return "0x" + bw_hex(raw)
        count = len(raw) // 4
        return " ".join(
            "%.9g" % value for value in
            struct.unpack("<" + "f" * count, raw)
        )

    if value_type == BW_BOOL:
        return "true" if raw else "false"

    if value_type == BW_BLOB:
        return base64.b64encode(raw).decode("ascii")

    if value_type == BW_ENCRYPTED_BLOB:
        if not raw:
            return ""
        mode = bw_byte_value(raw[0])
        payload = raw[1:]
        if mode == 1:
            decoded = [bw_byte_value(char) ^ 0x9C for char in payload]
            if sys.version_info[0] < 3:
                payload = "".join(chr(value) for value in decoded)
            else:
                payload = bytes(bytearray(decoded))
        return base64.b64encode(payload).decode("ascii")

    raise ValueError("unknown type %d" % value_type)


def bw_parse_section(data, offset, strings, depth=0, visited=None):
    if visited is None:
        visited = set()
    if depth > 1000:
        raise ValueError(
            "maximum section nesting depth exceeded at 0x%X" % offset
        )
    if offset in visited:
        raise ValueError(
            "recursive section reference detected at 0x%X" % offset
        )

    visited.add(offset)
    try:
        count, records, data_base = bw_read_header(
            data, offset, strings
        )
        result = []
        for index in range(count):
            start = records[index][0]
            end = records[index + 1][0]
            value_type = records[index + 1][1]
            name = strings[records[index][2]]

            if start > end:
                raise ValueError("invalid range for <%s>" % name)
            begin = data_base + start
            finish = data_base + end
            if finish > len(data):
                raise ValueError(
                    "data range outside file for <%s>" % name
                )
            raw = data[begin:finish]
            if value_type == BW_SECTION:
                value = bw_parse_section(
                    data, begin, strings, depth + 1, visited
                )
            else:
                value = bw_decode(raw, value_type)
            result.append((name, value_type, value))
        return result
    finally:
        visited.remove(offset)


def bw_xml_escape(value):
    value = to_unicode(value)
    value = value.replace("&", "&amp;")
    value = value.replace("<", "&lt;")
    value = value.replace(">", "&gt;")
    value = value.replace('"', "&quot;")
    value = value.replace("'", "&apos;")
    return value


def bw_safe_xml_name(name):
    if not name:
        return "_empty"
    first = name[0]
    if not (first.isalpha() or first == "_" or ord(first) >= 128):
        name = "_" + name
    result = []
    for char in name:
        if char.isalnum() or char in ".:-_" or ord(char) >= 128:
            result.append(char)
        else:
            result.append("_")
    return "".join(result)


def bw_emit(nodes, level=1):
    output = []
    indent = "    " * level
    for name, value_type, value in nodes:
        if name == "xmlns:xmlref":
            continue
        xml_name = bw_safe_xml_name(name)
        if value_type == BW_SECTION:
            output.append("%s<%s>" % (indent, xml_name))
            output.extend(bw_emit(value, level + 1))
            output.append("%s</%s>" % (indent, xml_name))
        else:
            output.append(
                "%s<%s>%s</%s>" %
                (indent, xml_name, bw_xml_escape(value), xml_name)
            )
    return output


def bw_decompile(source, destination):
    started = time.time()
    with open(source, "rb") as handle:
        data = handle.read()

    # Plain XML is a successful skip and must remain byte-for-byte unchanged.
    probe = data.lstrip(b"\xef\xbb\xbf \t\r\n")
    if probe.startswith(b"<"):
        return {"skipped": True, "input_size": len(data)}
    if len(data) < 5:
        raise ValueError("file is too small")

    magic = struct.unpack_from("<I", data, 0)[0]
    if magic != BW_MAGIC:
        raise ValueError(
            "bad magic: 0x%08X (expected 0x%08X)" %
            (magic, BW_MAGIC)
        )

    version = bw_byte_value(data[4])
    strings, root = bw_load_strings(data, 5)
    tree = bw_parse_section(data, root, strings)

    namespace_values = {}
    namespace_order = []
    child_nodes = []
    for name, value_type, value in tree:
        if name.startswith("xmlns:") and value_type != BW_SECTION:
            if name not in namespace_values:
                namespace_values[name] = value
                namespace_order.append(name)
            elif namespace_values[name] != value:
                raise ValueError(
                    "conflicting namespace declaration %s: %r versus %r" %
                    (name, namespace_values[name], value)
                )
        else:
            child_nodes.append((name, value_type, value))

    attributes = [
        '%s="%s"' %
        (name, bw_xml_escape(namespace_values[name]))
        for name in namespace_order
    ]
    root_name = bw_safe_xml_name(os.path.basename(source))
    root_open = "<%s%s>" % (
        root_name,
        (" " + " ".join(attributes)) if attributes else ""
    )
    lines = [root_open]
    lines.extend(bw_emit(child_nodes))
    lines.append("</%s>" % root_name)
    xml_data = ("\n".join(lines) + "\n").encode("utf-8")

    with open(destination, "wb") as handle:
        handle.write(xml_data)
        handle.flush()
        try:
            os.fsync(handle.fileno())
        except (AttributeError, OSError):
            pass

    try:
        ET.parse(destination)
    except Exception as error:
        raise ValueError("generated XML is not well-formed: %s" % error)

    return {
        "version": version,
        "strings": len(strings),
        "input_size": len(data),
        "output_size": len(xml_data),
        "decompile_time": time.time() - started
    }


def bw_new_temp_path(directory, basename, suffix):
    descriptor, path = tempfile.mkstemp(
        prefix="." + basename + ".",
        suffix=suffix,
        dir=directory
    )
    os.close(descriptor)
    return path


def bw_replace_original(source, temporary):
    directory = os.path.dirname(os.path.abspath(source))
    basename = os.path.basename(source)
    backup = bw_new_temp_path(directory, basename, ".bwbackup")
    os.remove(backup)
    moved_original = False
    try:
        os.rename(source, backup)
        moved_original = True
        try:
            os.rename(temporary, source)
        except Exception:
            if (moved_original and not os.path.exists(source) and
                    os.path.exists(backup)):
                os.rename(backup, source)
                moved_original = False
            raise
        try:
            os.remove(backup)
            moved_original = False
        except Exception:
            bw_log("Could not remove backup file: " + backup)
    finally:
        if os.path.exists(backup):
            try:
                if not os.path.exists(source):
                    os.rename(backup, source)
                else:
                    os.remove(backup)
            except Exception:
                bw_log("Backup cleanup/restore failed: " + backup)
                bw_log(traceback.format_exc())


def bw_process_xml_file(source):
    """Decode one project XML safely; return (status, details)."""
    source = os.path.abspath(source)
    if not os.path.isfile(source):
        raise IOError("file not found: " + source)
    if not source.lower().endswith(".xml"):
        raise ValueError("decoder accepts only .xml: " + source)

    directory = os.path.dirname(source)
    basename = os.path.basename(source)
    temporary = bw_new_temp_path(directory, basename, ".bwtmp")
    started = time.time()
    try:
        info = bw_decompile(source, temporary)
        if info.get("skipped"):
            return "skipped", info
        replace_started = time.time()
        bw_replace_original(source, temporary)
        temporary = None
        info["replace_time"] = time.time() - replace_started
        info["total_time"] = time.time() - started
        return "decoded", info
    finally:
        if temporary and os.path.exists(temporary):
            try:
                os.remove(temporary)
            except Exception:
                bw_log("Could not remove temporary output: " + temporary)
                bw_log(traceback.format_exc())


class REPLEditor(object):

    def __init__(self, root):
        self.root = root

        self.root.title("World of Tanks BigWorld REPL Editor")
        self.root.geometry("1100x750")
        self.root.minsize(700, 450)

        # TCP
        self.socket = None
        self.connected = False
        self.send_lock = threading.Lock()
        self.queue = Queue.Queue()
        # WOTTool workers must never call Tkinter from background threads.
        # Their log/error/completion events are consumed by process_queue().
        self.wottool_queue = Queue.Queue()
        self.command_id = 0

        # Files
        self.current_file = None

        # Splitter
        self.split_ratio = 0.55
        self.editor_height = None
        self.drag_start_y = None
        self.drag_start_editor_height = None

        # Font
        self.current_font = "Courier New"
        self.current_size = 12

        # Search
        self.search_var = None
        self.search_matches = []
        self.search_index = -1
        self.search_popup = None
        self.search_listbox = None
        self.search_scrollbar = None
        self.search_update_after = None

        # Syntax highlighting
        self.syntax_update_after = None

        # Line/column display
        self.position_var = None

        self._build_interface()

        self.workspace.bind(
            "<Configure>",
            self.on_workspace_resize
        )

        self.root.after_idle(self.initialize_layout)
        self.root.after(50, self.process_queue)

        self.root.protocol(
            "WM_DELETE_WINDOW",
            self.on_close
        )

        self.schedule_syntax_highlight()

    # ------------------------------------------------------------------
    # Interface
    # ------------------------------------------------------------------

    def _build_interface(self):

        # TOOLBAR
        # --------------------------------------------------------------

        self.toolbar = tk.Frame(
            self.root,
            height=40,
            bd=1,
            relief=tk.GROOVE
        )

        self.toolbar.pack(
            side=tk.TOP,
            fill=tk.X
        )

        self.toolbar.pack_propagate(False)

        tk.Button(
            self.toolbar,
            text="Open",
            font=FIXED_FONT,
            command=self.open_file
        ).pack(side=tk.LEFT, padx=2, pady=3)

        tk.Button(
            self.toolbar,
            text="Save",
            font=FIXED_FONT,
            command=self.save_file
        ).pack(side=tk.LEFT, padx=2, pady=3)

        tk.Button(
            self.toolbar,
            text="Save as",
            font=FIXED_FONT,
            command=self.save_as
        ).pack(side=tk.LEFT, padx=2, pady=3)

        tk.Button(
            self.toolbar,
            text="Compile",
            font=FIXED_FONT,
            command=self.compile_file
        ).pack(side=tk.LEFT, padx=2, pady=3)

        tk.Button(
            self.toolbar,
            text="Decompile",
            font=FIXED_FONT,
            command=self.decompile_file
        ).pack(side=tk.LEFT, padx=2, pady=3)

        tk.Label(
            self.toolbar,
            text="Font:",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=(12, 2))

        self.font_var = tk.StringVar()
        self.font_var.set(self.current_font)

        self.font_menu = tk.OptionMenu(
            self.toolbar,
            self.font_var,
            *FONT_NAMES,
            command=self.change_font
        )

        self.font_menu.config(font=FIXED_FONT)
        self.font_menu.pack(side=tk.LEFT, padx=2)

        tk.Label(
            self.toolbar,
            text="Size:",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=(8, 2))

        self.size_var = tk.StringVar()
        self.size_var.set(str(self.current_size))

        self.size_menu = tk.OptionMenu(
            self.toolbar,
            self.size_var,
            *[str(x) for x in FONT_SIZES],
            command=self.change_size
        )

        self.size_menu.config(font=FIXED_FONT)
        self.size_menu.pack(side=tk.LEFT, padx=2)

        tk.Button(
            self.toolbar,
            text="Pep8 format",
            font=FIXED_FONT,
            command=self.format_code_pep8
        ).pack(side=tk.LEFT, padx=(8, 2), pady=3)

        tk.Button(
            self.toolbar,
            text="WOTTool",
            font=FIXED_FONT,
            command=self.open_wottool
        ).pack(side=tk.LEFT, padx=(2, 4), pady=3)

        # WORKSPACE
        # --------------------------------------------------------------

        self.workspace = tk.Frame(self.root)

        self.workspace.pack(
            side=tk.TOP,
            fill=tk.BOTH,
            expand=True
        )

        # CODE EDITOR
        # --------------------------------------------------------------

        self.editor_area = tk.Frame(self.workspace)

        self.editor_header = tk.Label(
            self.editor_area,
            text="CODE EDITOR",
            anchor="w",
            font=FIXED_FONT,
            relief=tk.GROOVE
        )

        self.editor_header.pack(
            side=tk.TOP,
            fill=tk.X
        )

        editor_frame = tk.Frame(self.editor_area)

        editor_frame.pack(
            side=tk.TOP,
            fill=tk.BOTH,
            expand=True
        )

        self.line_numbers = tk.Canvas(
            editor_frame,
            width=LINE_NUMBER_WIDTH,
            background="#eeeeee",
            highlightthickness=0,
            bd=0
        )

        self.line_numbers.grid(
            row=0,
            column=0,
            sticky="ns"
        )

        self.editor = tk.Text(
            editor_frame,
            wrap=tk.NONE,
            font=(self.current_font, self.current_size),
            undo=True,
            maxundo=-1
        )

        self.editor.grid(
            row=0,
            column=1,
            sticky="nsew"
        )

        editor_vscroll = tk.Scrollbar(
            editor_frame,
            orient=tk.VERTICAL,
            command=self.editor.yview
        )

        self.editor_vscroll = editor_vscroll

        editor_vscroll.grid(
            row=0,
            column=2,
            sticky="ns"
        )

        editor_hscroll = tk.Scrollbar(
            editor_frame,
            orient=tk.HORIZONTAL,
            command=self.editor.xview
        )

        editor_hscroll.grid(
            row=1,
            column=1,
            sticky="ew"
        )

        self.editor.config(
            yscrollcommand=self.on_editor_scroll,
            xscrollcommand=editor_hscroll.set
        )

        editor_frame.grid_rowconfigure(0, weight=1)
        editor_frame.grid_columnconfigure(1, weight=1)

        # Search highlight
        self.editor.tag_configure(
            "search_match",
            background="#ffe66d",
            foreground="#000000"
        )

        # Python syntax highlighting tags
        self.configure_syntax_tags()

        self.editor.bind(
            "<KeyRelease>",
            self.on_editor_cursor_change
        )

        self.editor.bind(
            "<ButtonRelease-1>",
            self.on_editor_cursor_change
        )

        self.editor.bind(
            "<MouseWheel>",
            self.on_editor_mousewheel
        )

        self.editor.bind(
            "<Button-4>",
            self.on_editor_mousewheel
        )

        self.editor.bind(
            "<Button-5>",
            self.on_editor_mousewheel
        )

        self.editor.bind(
            "<<Modified>>",
            self.on_editor_modified
        )

        self.editor.edit_modified(False)

        # CONTROL BAR
        # --------------------------------------------------------------

        self.control_frame = tk.Frame(
            self.workspace,
            height=CONTROL_HEIGHT,
            bd=1,
            relief=tk.GROOVE
        )

        self.control_frame.pack_propagate(False)

        tk.Button(
            self.control_frame,
            text="Send Selected",
            font=FIXED_FONT,
            command=self.send_selected
        ).pack(side=tk.LEFT, padx=3, pady=3)

        tk.Button(
            self.control_frame,
            text="Send All",
            font=FIXED_FONT,
            command=self.send_all
        ).pack(side=tk.LEFT, padx=3, pady=3)

        tk.Label(
            self.control_frame,
            text="IP:",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=(10, 2))

        self.host_var = tk.StringVar()
        self.host_var.set(HOST)

        tk.Entry(
            self.control_frame,
            textvariable=self.host_var,
            width=16,
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=2)

        tk.Label(
            self.control_frame,
            text="Port:",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=(6, 2))

        self.port_var = tk.StringVar()
        self.port_var.set(str(PORT))

        tk.Entry(
            self.control_frame,
            textvariable=self.port_var,
            width=6,
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=2)

        tk.Button(
            self.control_frame,
            text="Connect",
            font=FIXED_FONT,
            command=self.connect
        ).pack(side=tk.LEFT, padx=3)

        tk.Button(
            self.control_frame,
            text="Disconnect",
            font=FIXED_FONT,
            command=self.disconnect
        ).pack(side=tk.LEFT, padx=3)

        # Search field
        tk.Label(
            self.control_frame,
            text="Find:",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=(10, 2))

        self.search_var = tk.StringVar()

        self.search_entry = tk.Entry(
            self.control_frame,
            textvariable=self.search_var,
            width=18,
            font=FIXED_FONT
        )

        self.search_entry.pack(
            side=tk.LEFT,
            padx=2
        )

        self.search_button = tk.Button(
            self.control_frame,
            text=">",
            width=2,
            font=FIXED_FONT,
            command=self.find_next
        )

        self.search_button.pack(
            side=tk.LEFT,
            padx=2
        )

        self.search_var.trace(
            "w",
            self.on_search_changed
        )

        self.search_entry.bind(
            "<Down>",
            self.focus_search_results
        )

        self.search_entry.bind(
            "<Return>",
            self.search_return
        )

        # Cursor position
        self.position_var = tk.StringVar()
        self.position_var.set("Line : 1  Column : 1")

        self.position_label = tk.Label(
            self.control_frame,
            textvariable=self.position_var,
            font=FIXED_FONT,
            anchor="w"
        )

        self.position_label.pack(
            side=tk.LEFT,
            padx=(12, 4)
        )

        # CONSOLE INPUT
        # --------------------------------------------------------------

        self.input_frame = tk.Frame(
            self.workspace,
            height=INPUT_HEIGHT,
            bd=1,
            relief=tk.GROOVE
        )

        self.input_frame.pack_propagate(False)

        tk.Label(
            self.input_frame,
            text=">>>",
            font=FIXED_FONT
        ).pack(side=tk.LEFT, padx=5)

        self.command_entry = tk.Entry(
            self.input_frame,
            font=FIXED_FONT
        )

        self.command_entry.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=3
        )

        self.command_entry.bind(
            "<Return>",
            self.send_manual_command
        )

        # SASH
        # --------------------------------------------------------------

        self.sash = tk.Frame(
            self.workspace,
            height=SASH_HEIGHT,
            cursor="sb_v_double_arrow",
            bd=1,
            relief=tk.RAISED
        )

        self.sash.bind(
            "<Button-1>",
            self.drag_start
        )

        self.sash.bind(
            "<B1-Motion>",
            self.drag_motion
        )

        self.sash.bind(
            "<ButtonRelease-1>",
            self.drag_end
        )

        # INTERACTIVE CONSOLE
        # --------------------------------------------------------------

        self.console_area = tk.Frame(self.workspace)

        self.console_header = tk.Label(
            self.console_area,
            text="INTERACTIVE CONSOLE",
            anchor="w",
            font=FIXED_FONT,
            relief=tk.GROOVE
        )

        self.console_header.pack(
            side=tk.TOP,
            fill=tk.X
        )

        console_frame = tk.Frame(self.console_area)

        console_frame.pack(
            side=tk.TOP,
            fill=tk.BOTH,
            expand=True
        )

        self.console = tk.Text(
            console_frame,
            wrap=tk.WORD,
            font=(self.current_font, self.current_size),
            bg="black",
            fg="white",
            insertbackground="white",
            state=tk.DISABLED
        )

        self.console.grid(
            row=0,
            column=0,
            sticky="nsew"
        )

        console_vscroll = tk.Scrollbar(
            console_frame,
            orient=tk.VERTICAL,
            command=self.console.yview
        )

        console_vscroll.grid(
            row=0,
            column=1,
            sticky="ns"
        )

        self.console.config(
            yscrollcommand=console_vscroll.set
        )

        console_frame.grid_rowconfigure(0, weight=1)
        console_frame.grid_columnconfigure(0, weight=1)

        self.console.bind(
            "<Control-c>",
            self.copy_console
        )

        self.console.bind(
            "<Control-C>",
            self.copy_console
        )

    # ------------------------------------------------------------------
    # Python syntax highlighting
    # ------------------------------------------------------------------

    def configure_syntax_tags(self):
        """
        IDLE Classic inspired syntax colors.
        These tags are used only by CODE EDITOR.
        """

        self.editor.tag_configure(
            "syntax_keyword",
            foreground="#ff7700",
            font=(self.current_font, self.current_size, "bold")
        )

        self.editor.tag_configure(
            "syntax_builtin",
            foreground="#900090"
        )

        self.editor.tag_configure(
            "syntax_comment",
            foreground="#dd0000"
        )

        self.editor.tag_configure(
            "syntax_string",
            foreground="#00aa00"
        )

        self.editor.tag_configure(
            "syntax_number",
            foreground="#008080"
        )

        self.editor.tag_configure(
            "syntax_definition",
            foreground="#0000ff"
        )

        self.editor.tag_configure(
            "syntax_operator",
            foreground="#555555"
        )

        # Search highlighting must remain above syntax colors.
        self.editor.tag_raise("search_match")

    def schedule_syntax_highlight(self):
        if self.syntax_update_after is not None:
            try:
                self.root.after_cancel(
                    self.syntax_update_after
                )
            except Exception:
                pass

        self.syntax_update_after = self.root.after(
            SYNTAX_UPDATE_DELAY,
            self.highlight_python
        )

    def byte_column_to_character(self, line_text, byte_column):
        """
        Python 2 tokenize reports byte offsets.
        Tk Text uses character offsets.

        Convert UTF-8 byte columns to Unicode character columns.
        """

        try:
            prefix = line_text[:byte_column]
            return len(prefix.decode("utf-8"))
        except Exception:
            try:
                return len(
                    line_text[:byte_column].decode(
                        "utf-8",
                        "replace"
                    )
                )
            except Exception:
                return byte_column

    def token_to_tag(self, token_type, token_string,
                     definition_expected):
        """
        Return the syntax tag for a token.
        """

        if token_type == token.NAME:

            if definition_expected:
                return "syntax_definition"

            if keyword.iskeyword(token_string):
                return "syntax_keyword"

            if token_string in (
                "True",
                "False",
                "None"
            ):
                return "syntax_builtin"

            if token_string in __builtin__.__dict__:
                return "syntax_builtin"

        elif token_type == token.STRING:
            return "syntax_string"

        elif token_type == tokenize.COMMENT:
            return "syntax_comment"

        elif token_type == token.NUMBER:
            return "syntax_number"

        elif token_type == token.OP:
            return "syntax_operator"

        return None

    def highlight_python(self):
        """
        Tokenize editor contents and apply syntax tags.

        Tokenization errors caused by incomplete code are tolerated.
        Already recognized tokens are still highlighted.
        """

        self.syntax_update_after = None

        if not hasattr(self, "editor"):
            return

        try:
            source = self.editor.get(
                "1.0",
                "end-1c"
            )

            if not source:
                self.clear_syntax_tags()
                return

            encoded_source = source.encode("utf-8")

            source_lines = source.split("\n")

            # Remove previous syntax coloring.
            self.clear_syntax_tags()

            stream = StringIO.StringIO(encoded_source)

            definition_expected = False

            try:
                generator = tokenize.generate_tokens(
                    stream.readline
                )

                for item in generator:
                    token_type = item[0]
                    token_string = item[1]

                    start_line, start_byte_col = item[2]
                    end_line, end_byte_col = item[3]

                    # Ignore structural tokens.
                    if token_type in (
                        token.ENCODING if hasattr(token, "ENCODING") else -1,
                        token.ENDMARKER,
                        token.NEWLINE,
                        tokenize.NL if hasattr(tokenize, "NL") else -2,
                        token.INDENT,
                        token.DEDENT
                    ):
                        continue

                    # Detect names following def/class.
                    if token_type == token.NAME:
                        if token_string in ("def", "class"):
                            definition_expected = True
                            continue

                    tag_name = self.token_to_tag(
                        token_type,
                        token_string,
                        definition_expected
                    )

                    if token_type == token.NAME:
                        definition_expected = False

                    if not tag_name:
                        continue

                    if start_line < 1 or end_line < 1:
                        continue

                    if start_line > len(source_lines):
                        continue

                    if end_line > len(source_lines):
                        continue

                    start_line_text = source_lines[
                        start_line - 1
                    ]

                    end_line_text = source_lines[
                        end_line - 1
                    ]

                    start_column = self.byte_column_to_character(
                        start_line_text,
                        start_byte_col
                    )

                    end_column = self.byte_column_to_character(
                        end_line_text,
                        end_byte_col
                    )

                    start_index = "%d.%d" % (
                        start_line,
                        start_column
                    )

                    end_index = "%d.%d" % (
                        end_line,
                        end_column
                    )

                    self.editor.tag_add(
                        tag_name,
                        start_index,
                        end_index
                    )

            except (
                tokenize.TokenError,
                IndentationError,
                SyntaxError
            ):
                # Incomplete Python code is normal while editing.
                pass

            except Exception:
                # Do not let syntax highlighting interrupt the editor.
                pass

            self.editor.tag_raise("search_match")

        except Exception:
            pass

    def clear_syntax_tags(self):
        tags = (
            "syntax_keyword",
            "syntax_builtin",
            "syntax_comment",
            "syntax_string",
            "syntax_number",
            "syntax_definition",
            "syntax_operator"
        )

        for tag_name in tags:
            self.editor.tag_remove(
                tag_name,
                "1.0",
                tk.END
            )

    # ------------------------------------------------------------------
    # Editor line numbers
    # ------------------------------------------------------------------

    def on_editor_scroll(self, first, last):
        self.editor_vscroll_set(first, last)
        self.update_line_numbers()

    def editor_vscroll_set(self, first, last):
        self.editor_vscroll.set(first, last)

    def update_line_numbers(self):
        if not hasattr(self, "editor"):
            return

        self.line_numbers.delete("all")

        try:
            last_line = int(
                self.editor.index(
                    "@0,%d" % self.editor.winfo_height()
                ).split(".")[0]
            )
        except Exception:
            return

        try:
            first_line = int(
                self.editor.index("@0,0").split(".")[0]
            )
        except Exception:
            first_line = 1

        for line_number in range(
            first_line,
            last_line + 2
        ):
            info = self.editor.dlineinfo(
                "%d.0" % line_number
            )

            if info is None:
                continue

            y = info[1]

            self.line_numbers.create_text(
                LINE_NUMBER_WIDTH - 6,
                y,
                anchor="ne",
                text=str(line_number),
                font=LINE_NUMBER_FONT,
                fill="#555555"
            )

    def on_editor_mousewheel(self, event=None):
        self.root.after_idle(
            self.update_line_numbers
        )

    def on_editor_modified(self, event=None):
        if self.editor.edit_modified():
            self.editor.edit_modified(False)

            self.root.after_idle(
                self.update_line_numbers
            )

            self.root.after_idle(
                self.update_cursor_position
            )

            self.schedule_syntax_highlight()

            if self.search_var.get():
                self.root.after_idle(
                    self.refresh_search_results
                )

    # ------------------------------------------------------------------
    # Cursor position
    # ------------------------------------------------------------------

    def on_editor_cursor_change(self, event=None):
        self.root.after_idle(
            self.update_cursor_position
        )

        self.root.after_idle(
            self.update_line_numbers
        )

    def update_cursor_position(self):
        try:
            index = self.editor.index(tk.INSERT)
            line, column = index.split(".")

            self.position_var.set(
                "Line : %s  Column : %s" %
                (line, int(column) + 1)
            )
        except Exception:
            pass

    # ------------------------------------------------------------------
    # Search
    # ------------------------------------------------------------------

    def on_search_changed(self, *args):
        if self.search_update_after is not None:
            try:
                self.root.after_cancel(
                    self.search_update_after
                )
            except Exception:
                pass

        self.search_update_after = self.root.after(
            100,
            self.refresh_search_results
        )

    def refresh_search_results(self):
        self.search_update_after = None

        query = self.search_var.get()

        self.search_matches = []
        self.search_index = -1

        self.editor.tag_remove(
            "search_match",
            "1.0",
            tk.END
        )

        if not query:
            self.hide_search_popup()
            return

        start = "1.0"
        query_length = len(query)

        while True:
            position = self.editor.search(
                query,
                start,
                stopindex=tk.END,
                nocase=True
            )

            if not position:
                break

            end_position = "%s+%dc" % (
                position,
                query_length
            )

            line_number = int(
                position.split(".")[0]
            )

            line_text = self.editor.get(
                "%d.0" % line_number,
                "%d.0 lineend" % line_number
            )

            self.search_matches.append({
                "start": position,
                "end": end_position,
                "line": line_number,
                "text": line_text
            })

            start = end_position

        self.show_search_popup()

    def show_search_popup(self):
        self.hide_search_popup()

        if not self.search_matches:
            return

        self.search_popup = tk.Toplevel(self.root)
        self.search_popup.overrideredirect(True)
        self.search_popup.transient(self.root)

        popup_frame = tk.Frame(
            self.search_popup,
            bd=1,
            relief=tk.SOLID
        )

        popup_frame.pack(
            fill=tk.BOTH,
            expand=True
        )

        visible_rows = min(
            len(self.search_matches),
            SEARCH_POPUP_MAX_ROWS
        )

        self.search_listbox = tk.Listbox(
            popup_frame,
            height=visible_rows,
            width=80,
            font=FIXED_FONT,
            activestyle="dotbox",
            selectmode=tk.SINGLE,
            exportselection=False,
            selectbackground="#3875d7",
            selectforeground="white"
        )

        self.search_listbox.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True
        )

        self.search_scrollbar = tk.Scrollbar(
            popup_frame,
            orient=tk.VERTICAL,
            command=self.search_listbox.yview
        )

        self.search_scrollbar.pack(
            side=tk.RIGHT,
            fill=tk.Y
        )

        self.search_listbox.config(
            yscrollcommand=self.search_scrollbar.set
        )

        for match in self.search_matches:
            display_text = "Line %d: %s" % (
                match["line"],
                match["text"]
            )

            self.search_listbox.insert(
                tk.END,
                display_text
            )

        self.search_listbox.bind(
            "<Motion>",
            self.on_search_list_motion
        )

        self.search_listbox.bind(
            "<ButtonRelease-1>",
            self.on_search_list_click
        )

        self.search_listbox.bind(
            "<Return>",
            self.on_search_list_return
        )

        self.search_listbox.bind(
            "<Escape>",
            self.hide_search_popup
        )

        self.position_search_popup()

    def position_search_popup(self):
        if self.search_popup is None:
            return

        self.root.update_idletasks()

        x = self.search_entry.winfo_rootx()

        y = (
            self.search_entry.winfo_rooty() +
            self.search_entry.winfo_height()
        )

        self.search_popup.geometry(
            "+%d+%d" % (x, y)
        )

        self.search_popup.lift()

    def hide_search_popup(self, event=None):
        if self.search_popup is not None:
            try:
                self.search_popup.destroy()
            except Exception:
                pass

        self.search_popup = None
        self.search_listbox = None
        self.search_scrollbar = None

    def on_search_list_motion(self, event):
        if self.search_listbox is None:
            return

        index = self.search_listbox.nearest(event.y)

        if index < 0:
            return

        self.search_listbox.selection_clear(0, tk.END)
        self.search_listbox.selection_set(index)
        self.search_listbox.activate(index)

    def on_search_list_click(self, event):
        if self.search_listbox is None:
            return

        selection = self.search_listbox.curselection()

        if not selection:
            return

        self.select_search_match(int(selection[0]))

    def on_search_list_return(self, event=None):
        if self.search_listbox is None:
            return "break"

        selection = self.search_listbox.curselection()

        if selection:
            self.select_search_match(int(selection[0]))

        return "break"

    def focus_search_results(self, event=None):
        if self.search_listbox is not None:
            self.search_listbox.focus_set()

            if self.search_listbox.size():
                self.search_listbox.selection_clear(0, tk.END)
                self.search_listbox.selection_set(0)
                self.search_listbox.activate(0)

        return "break"

    def search_return(self, event=None):
        self.find_next()
        return "break"

    def select_search_match(self, index):
        if index < 0 or index >= len(self.search_matches):
            return

        self.search_index = index
        match = self.search_matches[index]

        self.move_editor_cursor(
            match["start"],
            match["end"]
        )

        self.hide_search_popup()

    def find_next(self):
        if not self.search_var.get():
            return

        if not self.search_matches:
            self.refresh_search_results()

        if not self.search_matches:
            return

        self.search_index += 1

        if self.search_index >= len(self.search_matches):
            self.search_index = 0

        match = self.search_matches[self.search_index]

        self.move_editor_cursor(
            match["start"],
            match["end"]
        )

    def move_editor_cursor(self, start, end):
        self.editor.tag_remove(
            "search_match",
            "1.0",
            tk.END
        )

        self.editor.mark_set(
            tk.INSERT,
            start
        )

        self.editor.tag_add(
            "search_match",
            start,
            end
        )

        self.editor.see(start)
        self.editor.focus_set()

        self.update_cursor_position()
        self.update_line_numbers()

    # ------------------------------------------------------------------
    # Splitter layout
    # ------------------------------------------------------------------

    def initialize_layout(self):
        self.root.update_idletasks()

        height = self.workspace.winfo_height()

        if height <= 1:
            return

        available = (
            height
            - CONTROL_HEIGHT
            - INPUT_HEIGHT
            - SASH_HEIGHT
        )

        if available < (
            MIN_EDITOR_HEIGHT + MIN_CONSOLE_HEIGHT
        ):
            available = (
                MIN_EDITOR_HEIGHT + MIN_CONSOLE_HEIGHT
            )

        self.editor_height = int(
            available * self.split_ratio
        )

        self.editor_height = max(
            MIN_EDITOR_HEIGHT,
            min(
                self.editor_height,
                available - MIN_CONSOLE_HEIGHT
            )
        )

        self.layout_panels()

    def on_workspace_resize(self, event):
        if event.widget != self.workspace:
            return

        if self.editor_height is None:
            self.initialize_layout()
            return

        self.layout_panels()

    def layout_panels(self):
        """
        Directly positions all five workspace areas.

        No grid weights are used to control the splitter.
        """

        if not hasattr(self, "workspace"):
            return

        width = self.workspace.winfo_width()
        height = self.workspace.winfo_height()

        if width <= 1 or height <= 1:
            return

        available = (
            height
            - CONTROL_HEIGHT
            - INPUT_HEIGHT
            - SASH_HEIGHT
        )

        if available < (
            MIN_EDITOR_HEIGHT + MIN_CONSOLE_HEIGHT
        ):
            return

        if self.editor_height is None:
            self.editor_height = int(
                available * self.split_ratio
            )

        self.editor_height = max(
            MIN_EDITOR_HEIGHT,
            min(
                self.editor_height,
                available - MIN_CONSOLE_HEIGHT
            )
        )

        console_height = available - self.editor_height

        # 1. CODE EDITOR
        self.editor_area.place(
            x=0,
            y=0,
            relwidth=1,
            height=self.editor_height
        )

        # 2. CONTROL BAR
        control_y = self.editor_height

        self.control_frame.place(
            x=0,
            y=control_y,
            relwidth=1,
            height=CONTROL_HEIGHT
        )

        # 3. CONSOLE INPUT
        input_y = control_y + CONTROL_HEIGHT

        self.input_frame.place(
            x=0,
            y=input_y,
            relwidth=1,
            height=INPUT_HEIGHT
        )

        # 4. SASH
        sash_y = input_y + INPUT_HEIGHT

        self.sash.place(
            x=0,
            y=sash_y,
            relwidth=1,
            height=SASH_HEIGHT
        )

        # 5. INTERACTIVE CONSOLE
        console_y = sash_y + SASH_HEIGHT

        self.console_area.place(
            x=0,
            y=console_y,
            relwidth=1,
            height=console_height
        )

        if available > 0:
            self.split_ratio = (
                float(self.editor_height) /
                float(available)
            )

        self.root.after_idle(
            self.update_line_numbers
        )

    # ------------------------------------------------------------------
    # Splitter drag
    # ------------------------------------------------------------------

    def drag_start(self, event):
        self.root.update_idletasks()

        self.drag_start_y = event.y_root
        self.drag_start_editor_height = self.editor_height

    def drag_motion(self, event):
        if self.drag_start_y is None:
            return

        if self.drag_start_editor_height is None:
            return

        delta_y = event.y_root - self.drag_start_y

        height = self.workspace.winfo_height()

        available = (
            height
            - CONTROL_HEIGHT
            - INPUT_HEIGHT
            - SASH_HEIGHT
        )

        if available < (
            MIN_EDITOR_HEIGHT + MIN_CONSOLE_HEIGHT
        ):
            return

        # Mouse UP   -> editor gets smaller.
        # Mouse DOWN -> editor gets larger.
        new_editor_height = (
            self.drag_start_editor_height + delta_y
        )

        new_editor_height = max(
            MIN_EDITOR_HEIGHT,
            min(
                new_editor_height,
                available - MIN_CONSOLE_HEIGHT
            )
        )

        self.editor_height = new_editor_height

        self.layout_panels()

    def drag_end(self, event):
        self.drag_start_y = None
        self.drag_start_editor_height = None


    # ------------------------------------------------------------------
    # WOTTool - client/project folder setup
    # ------------------------------------------------------------------

    def open_wottool(self):
        window = tk.Toplevel(self.root)
        window.title("WOTTool")
        window.geometry("850x440")
        window.minsize(700, 380)
        window.transient(self.root)
        self.wottool_window = window
        self.wot_client_path = getattr(self, "wot_client_path", "")
        self.wot_project_path = getattr(self, "wot_project_path", "")
        self.wottool_buttons = []
        self.wottool_folder_buttons = []
        self.wottool_path_entries = []
        self.wottool_busy = False

        frame = tk.Frame(window, padx=10, pady=10)
        frame.pack(fill=tk.BOTH, expand=True)
        tk.Label(frame, text="Client Folder:").grid(row=0, column=0, sticky=tk.W, pady=4)
        self.wot_client_var = tk.StringVar(value=self.wot_client_path)
        client_entry = tk.Entry(frame, textvariable=self.wot_client_var)
        client_entry.grid(row=0, column=1, sticky="ew", padx=6)
        self.wottool_path_entries.append(client_entry)
        client_button = tk.Button(
            frame, text="Select Client Folder", command=self.select_wot_client
        )
        client_button.grid(row=0, column=2, padx=4)
        self.wottool_folder_buttons.append(client_button)

        tk.Label(frame, text="Project Folder:").grid(row=1, column=0, sticky=tk.W, pady=4)
        self.wot_project_var = tk.StringVar(value=self.wot_project_path)
        project_entry = tk.Entry(frame, textvariable=self.wot_project_var)
        project_entry.grid(row=1, column=1, sticky="ew", padx=6)
        self.wottool_path_entries.append(project_entry)
        project_button = tk.Button(
            frame, text="Select Project Folder", command=self.select_wot_project
        )
        project_button.grid(row=1, column=2, padx=4)
        self.wottool_folder_buttons.append(project_button)

        actions = tk.Frame(frame)
        actions.grid(row=2, column=0, columnspan=3, sticky="ew", pady=(10, 8))
        for label, callback in (("Get client .py", self.get_client_py),
                                ("Get client XML", self.get_client_xml),
                                ("Make .wotmod", self.make_wotmod)):
            btn = tk.Button(actions, text=label, command=callback)
            btn.pack(side=tk.LEFT, padx=(0, 6))
            self.wottool_buttons.append(btn)
        self.wottool_py_button = self.wottool_buttons[0]
        self.wottool_xml_button = self.wottool_buttons[1]
        self.wot_client_var.trace("w", self._wottool_refresh_action_states)
        self.wot_project_var.trace("w", self._wottool_refresh_action_states)
        self._wottool_refresh_action_states()

        tk.Label(frame, text="LOG:").grid(row=3, column=0, columnspan=3, sticky=tk.W)
        log_frame = tk.Frame(frame)
        log_frame.grid(row=4, column=0, columnspan=3, sticky="nsew")
        self.wottool_log = tk.Text(log_frame, height=12, wrap=tk.WORD,
                                   background="#111111", foreground="#dddddd",
                                   font=("Courier New", 10), state=tk.DISABLED)
        log_scroll = tk.Scrollbar(log_frame, command=self.wottool_log.yview)
        self.wottool_log.configure(yscrollcommand=log_scroll.set)
        self.wottool_log.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        log_scroll.pack(side=tk.RIGHT, fill=tk.Y)
        self.wottool_status = tk.Label(frame, text="Ready.", anchor=tk.W)
        self.wottool_status.grid(row=5, column=0, columnspan=3, sticky="ew", pady=(6, 0))
        frame.grid_columnconfigure(1, weight=1)
        frame.grid_rowconfigure(4, weight=1)
        window.protocol("WM_DELETE_WINDOW", self._wottool_close_window)

    def _wottool_close_window(self):
        """Do not destroy WOTTool while a background operation is running."""
        if getattr(self, "wottool_busy", False):
            self.wottool_log_write(
                "[INFO] Wait until the current operation has finished before closing WOTTool."
            )
            return
        if hasattr(self, "wottool_window"):
            self.wottool_window.destroy()

    def _wottool_refresh_action_states(self, *args):
        """Lock every WOTTool control during work; validate paths otherwise."""
        if not hasattr(self, "wottool_py_button"):
            return
        busy = getattr(self, "wottool_busy", False)
        valid = (os.path.isdir(self.wot_client_var.get().strip()) and
                 os.path.isdir(self.wot_project_var.get().strip()))

        folder_state = tk.DISABLED if busy else tk.NORMAL
        for button in getattr(self, "wottool_folder_buttons", []):
            button.configure(state=folder_state)
        for entry in getattr(self, "wottool_path_entries", []):
            entry.configure(state=tk.DISABLED if busy else tk.NORMAL)

        action_state = tk.NORMAL if valid and not busy else tk.DISABLED
        self.wottool_py_button.configure(state=action_state)
        self.wottool_xml_button.configure(state=action_state)
        if len(self.wottool_buttons) > 2:
            self.wottool_buttons[2].configure(
                state=tk.NORMAL if valid and not busy else tk.DISABLED
            )

    def select_wot_client(self):
        path = tkFileDialog.askdirectory(parent=self.wottool_window,
                                        title="Select World of Tanks Client Folder")
        if not path:
            return
        self.wot_client_path = os.path.abspath(path)
        self.wot_client_var.set(self.wot_client_path)
        self._save_wot_project_manifest()
        self.wottool_status.config(text="Client folder selected.")
        self.wottool_log_write("Client: " + self.wot_client_path)

    def select_wot_project(self):
        path = tkFileDialog.askdirectory(parent=self.wottool_window,
                                        title="Select or create WoT Project Folder")
        if not path:
            return
        self.wot_project_path = os.path.abspath(path)
        self.wot_project_var.set(self.wot_project_path)
        # Extracted client files live directly in Project Folder and retain
        # their original relative paths (for example scripts/client/Avatar.py).
        if not os.path.isdir(self.wot_project_path):
            os.makedirs(self.wot_project_path)
        self._save_wot_project_manifest()
        self.wottool_status.config(text="Project workspace selected and prepared.")
        self.wottool_log_write("Project workspace: " + self.wot_project_path)

    def _save_wot_project_manifest(self):
        if not self.wot_project_path or not os.path.isdir(self.wot_project_path):
            return
        manifest_path = os.path.join(self.wot_project_path, "project_manifest.json")
        data = {"client_folder": self.wot_client_path or None,
                "project_folder": self.wot_project_path, "workspace_version": 1}
        try:
            with open(manifest_path, "wb") as handle:
                handle.write(to_bytes(json.dumps(data, indent=2, sort_keys=True)))
        except Exception:
            self.wottool_log_write("[MANIFEST ERROR] " + traceback.format_exc())

    def wottool_log_write(self, message):
        if not hasattr(self, "wottool_log") or not self.wottool_log.winfo_exists():
            return
        self.wottool_log.configure(state=tk.NORMAL)
        self.wottool_log.insert(tk.END, message.rstrip() + "\n")
        self.wottool_log.see(tk.END)
        self.wottool_log.configure(state=tk.DISABLED)

    def _wottool_validate(self):
        client = self.wot_client_var.get().strip()
        project = self.wot_project_var.get().strip()
        if not client or not os.path.isdir(client):
            tkMessageBox.showerror("WOTTool", "Select a valid Client Folder.", parent=self.wottool_window)
            return None
        if not project or not os.path.isdir(project):
            tkMessageBox.showerror("WOTTool", "Select a valid Project Folder.", parent=self.wottool_window)
            return None
        self.wot_client_path, self.wot_project_path = os.path.abspath(client), os.path.abspath(project)
        return self.wot_client_path, self.wot_project_path

    def _wottool_run(self, title, worker):
        if getattr(self, "wottool_busy", False):
            return
        paths = self._wottool_validate()
        if not paths:
            return
        self.wottool_busy = True
        self._wottool_refresh_action_states()
        self.wottool_status.config(text=title + " running...")
        self.wottool_log_write("\n=== " + title + " ===")

        def run():
            try:
                worker(paths[0], paths[1])
            except Exception:
                # Queue only plain data here. Tkinter is touched exclusively
                # by the main thread in process_queue().
                self.wottool_queue.put(("ERROR", traceback.format_exc()))
            finally:
                self.wottool_queue.put(("FINISH", None))

        thread = threading.Thread(target=run)
        thread.daemon = True
        thread.start()

    def _wottool_finish(self):
        self.wottool_busy = False
        if not hasattr(self, "wottool_window"):
            return
        try:
            if not self.wottool_window.winfo_exists():
                return
        except Exception:
            return
        self._wottool_refresh_action_states()
        self.wottool_status.config(text="Operation finished. See LOG for details.")

    def _wottool_log_thread(self, message):
        """Send a log message to the Tk main thread without calling Tk here."""
        self.wottool_queue.put(("LOG", message))

    def _wottool_pkg_files(self, client, suffixes):
        import zipfile
        results = []
        for root, dirs, files in os.walk(client):
            dirs.sort(); files.sort()
            for filename in files:
                path = os.path.join(root, filename)
                if filename.lower().endswith(suffixes):
                    results.append((path, os.path.relpath(path, client)))
                elif filename.lower().endswith(".pkg"):
                    try:
                        archive = zipfile.ZipFile(path, "r")
                        for member in archive.namelist():
                            if not member.endswith("/") and member.lower().endswith(suffixes):
                                results.append((path, member))
                        archive.close()
                    except Exception:
                        self._wottool_log_thread("[PKG skipped/not ZIP-readable] " + path)
        return results

    def get_client_py(self):
        self._wottool_run("Get client .py", self._wottool_decompile_py)

    def _wottool_decompile_py(self, client, project):
        """Copy .py files and decompile .pyc into the project root."""
        import zipfile

        search_root = os.path.join(client, "res")
        if not os.path.isdir(search_root):
            self._wottool_log_thread("[ERROR] Client res folder not found: " + search_root)
            return

        py_files = self._wottool_pkg_files(search_root, (".py",))
        pyc_files = self._wottool_pkg_files(search_root, (".pyc",))
        self._wottool_log_thread(
            "Scan complete. Found .py: %d | .pyc: %d" %
            (len(py_files), len(pyc_files))
        )

        def read_source(source, member):
            if source.lower().endswith(".pkg"):
                with zipfile.ZipFile(source, "r") as archive:
                    return archive.read(member)
            with open(source, "rb") as handle:
                return handle.read()

        def relative_name(source, member):
            if source.lower().endswith(".pkg"):
                rel = member.replace("\\", "/")
            else:
                rel = os.path.relpath(source, search_root).replace(os.sep, "/")
            rel = rel.lstrip("/")
            if rel.startswith("../") or rel == "..":
                raise ValueError("Unsafe relative path: " + rel)
            return rel

        copied = 0
        success = 0
        failed = 0
        source_py_rel = set()

        # Stage 1: copy existing source files unchanged to Project Folder.
        for index, (source, member) in enumerate(py_files):
            try:
                rel = relative_name(source, member)
                source_py_rel.add(rel.replace("\\", "/").lower())
                target = os.path.join(project, rel.replace("/", os.sep))
                parent = os.path.dirname(target)
                if not os.path.isdir(parent):
                    os.makedirs(parent)
                with open(target, "wb") as handle:
                    handle.write(read_source(source, member))
                copied += 1
                if copied % 100 == 0:
                    self._wottool_log_thread("Copied source .py: %d / %d" %
                                             (copied, len(py_files)))
            except Exception as exc:
                failed += 1
                self._wottool_log_thread("[COPY .PY FAILED] %s : %s" %
                                         (member, exc))

        if pyc_files and uncompyle2 is None:
            self._wottool_log_thread(
                "[ERROR] uncompyle2 is not installed. Existing .py copied; .pyc not processed."
            )
            failed += len(pyc_files)
        else:
            # Stage 2: temporarily copy each .pyc to its original relative
            # location in the project, decompile beside it, then remove the
            # temporary bytecode only after successful decompilation.
            for index, (source, member) in enumerate(pyc_files):
                temp_path = None
                rel = member
                try:
                    rel = relative_name(source, member)
                    output_rel = os.path.splitext(rel)[0] + ".py"
                    output_key = output_rel.replace("\\", "/").lower()

                    # Prefer an actual source .py when both forms exist.
                    if output_key in source_py_rel:
                        self._wottool_log_thread(
                            "[SKIP .PYC] Source .py already exists: " + output_rel
                        )
                        continue

                    temp_path = os.path.join(project, rel.replace("/", os.sep))
                    output_path = os.path.join(
                        project, output_rel.replace("/", os.sep)
                    )
                    parent = os.path.dirname(temp_path)
                    if not os.path.isdir(parent):
                        os.makedirs(parent)
                    with open(temp_path, "wb") as handle:
                        handle.write(read_source(source, member))

                    # Write to a temporary .py first. Keep the .pyc if
                    # decompilation or output validation fails.
                    temp_output = output_path + ".wottool_tmp"
                    try:
                        with open(temp_output, "w") as output:
                            uncompyle2.uncompyle_file(temp_path, output)
                        if not os.path.isfile(temp_output) or os.path.getsize(temp_output) == 0:
                            raise IOError("Decompiler produced an empty output")
                        if os.path.exists(output_path):
                            os.remove(output_path)
                        os.rename(temp_output, output_path)
                        os.remove(temp_path)
                        success += 1
                    finally:
                        if os.path.exists(temp_output):
                            try:
                                os.remove(temp_output)
                            except Exception:
                                pass

                    if success % 25 == 0:
                        self._wottool_log_thread(
                            "Decompiled .pyc: %d / %d" %
                            (success, len(pyc_files))
                        )
                except Exception as exc:
                    failed += 1
                    self._wottool_log_thread(
                        "[DECOMPILE FAILED] %s : %s" % (rel, exc)
                    )

        self._wottool_log_thread(
            "Python extraction complete. Copied .py: %d; decompiled .pyc: %d; failed: %d" %
            (copied, success, failed)
        )
        self._wottool_log_thread(
            "Output root: %s" % project
        )

    def get_client_xml(self):
        self._wottool_run("Get client XML", self._wottool_extract_xml)

    def _wottool_extract_xml(self, client, project):
        """Copy all client XML first, then decode project copies in order."""
        search_root = os.path.join(client, "res")
        if not os.path.isdir(search_root):
            self._wottool_log_thread(
                "[ERROR] Client res folder not found: " + search_root
            )
            return

        found = self._wottool_pkg_files(search_root, (".xml",))
        self._wottool_log_thread(
            "XML scan complete. Found files: %d. Starting copy stage..." %
            len(found)
        )

        def relative_path(source, member):
            if source.lower().endswith(".pkg"):
                relative = member.replace("\\", "/")
            else:
                relative = os.path.relpath(
                    source, search_root
                ).replace(os.sep, "/")
            relative = relative.replace("\\", "/")
            if (not relative or relative.startswith("/") or
                    re.match(r"^[A-Za-z]:", relative)):
                raise ValueError("Unsafe relative path: " + relative)
            parts = relative.split("/")
            if any(part in ("", ".", "..") for part in parts):
                raise ValueError("Unsafe relative path: " + relative)
            return relative

        copied_paths = []
        copied_keys = set()
        copied = 0
        copy_failed = 0

        # Stage 1: copy every XML unchanged before starting any decoding.
        for source, member in found:
            target = None
            try:
                relative = relative_path(source, member)
                target = os.path.abspath(os.path.join(
                    project, *relative.split("/")
                ))
                project_abs = os.path.abspath(project)
                if (target == project_abs or
                        not target.lower().startswith(
                            project_abs.rstrip(os.sep).lower() + os.sep
                        )):
                    raise ValueError("Destination escapes Project Folder")

                key = os.path.normcase(target)
                if key in copied_keys:
                    raise IOError(
                        "Duplicate relative path from client files/.pkg: " +
                        relative
                    )
                copied_keys.add(key)

                parent = os.path.dirname(target)
                if not os.path.isdir(parent):
                    os.makedirs(parent)

                if source.lower().endswith(".pkg"):
                    with zipfile.ZipFile(source, "r") as archive:
                        with archive.open(member, "r") as source_stream:
                            with open(target, "wb") as target_stream:
                                shutil.copyfileobj(
                                    source_stream, target_stream
                                )
                else:
                    shutil.copy2(source, target)

                copied_paths.append(target)
                copied += 1
                if copied % 100 == 0:
                    self._wottool_log_thread(
                        "Copied XML: %d / %d" % (copied, len(found))
                    )
            except Exception as error:
                copy_failed += 1
                self._wottool_log_thread(
                    "[XML COPY FAILED] %s : %s" % (member, error)
                )

        self._wottool_log_thread(
            "XML copy stage complete. Copied: %d; failed: %d" %
            (copied, copy_failed)
        )
        if not copied_paths:
            self._wottool_log_thread(
                "[SUMMARY] No XML files were copied; decoding was not started."
            )
            return

        # Stage 2: call the integrated decoder sequentially in this process.
        decoded = 0
        skipped = 0
        decode_failed = 0
        total = len(copied_paths)
        self._wottool_log_thread(
            "Starting sequential XML processing: %d files..." % total
        )
        bw_log("TASK START: WOTTool XML extraction; files=%d" % total)

        script_path = os.path.abspath(__file__)
        worker_candidates = (
            os.path.join(os.path.dirname(script_path),
                         "BigWorldDecompiler_worker.py"),
            os.path.join(project, "BigWorldDecompiler_worker.py")
        )
        original_worker = None
        for candidate in worker_candidates:
            if os.path.isfile(candidate):
                original_worker = candidate
                break

        if original_worker:
            self._wottool_log_thread(
                "Using original BigWorld worker: " + original_worker
            )
        else:
            self._wottool_log_thread(
                "Original worker not found beside editor/project. "
                "Using isolated decoder mode."
            )

        for index, xml_path in enumerate(copied_paths):
            self._wottool_log_thread(
                "[XML %d/%d] %s" % (index + 1, total, xml_path)
            )

            # Keep decoding isolated from the editor process. A crash in a
            # parser/native library for one file must not close the GUI.
            if original_worker:
                command = [
                    sys.executable,
                    original_worker,
                    xml_path,
                    "--log-file",
                    BW_LOG_FILE
                ]
            else:
                command = [
                    sys.executable,
                    script_path,
                    "--bw-decode",
                    xml_path,
                    "--log-file",
                    BW_LOG_FILE
                ]
            try:
                return_code = subprocess.call(command)
                if return_code == 0:
                    decoded += 1
                    self._wottool_log_thread(
                        "[XML PROCESSED] %s" % xml_path
                    )
                elif return_code == 10:
                    skipped += 1
                    self._wottool_log_thread(
                        "[XML SKIPPED] Already readable XML: " + xml_path
                    )
                else:
                    decode_failed += 1
                    bw_log(
                        "ERROR: isolated decoder failed; exit_code=%d; file=%s" %
                        (return_code, xml_path)
                    )
                    self._wottool_log_thread(
                        "[XML DECODE FAILED] %s | child exit code: %d" %
                        (xml_path, return_code)
                    )
            except Exception as error:
                decode_failed += 1
                error_text = traceback.format_exc()
                bw_log("ERROR: could not start isolated decoder: " + xml_path)
                bw_log(error_text)
                self._wottool_log_thread(
                    "[XML DECODER START FAILED] %s : %s" %
                    (xml_path, error)
                )

        self._wottool_log_thread(
            "XML processing complete. Copied: %d; decoded: %d; "
            "already XML: %d; copy errors: %d; decode errors: %d" %
            (copied, decoded, skipped, copy_failed, decode_failed)
        )
        self._wottool_log_thread("Output root: " + project)
        self._wottool_log_thread("Decoder log: " + BW_LOG_FILE)
        bw_log(
            "SUMMARY: copied=%d decoded=%d skipped=%d copy_errors=%d "
            "decode_errors=%d" %
            (copied, decoded, skipped, copy_failed, decode_failed)
        )


    def make_wotmod(self):
        self._wottool_run("Make .wotmod", self._wottool_build_mod)

    def _wottool_build_mod(self, client, project):
        import zipfile
        import time

        target = os.path.join(
            project, "WOTTool_%s.wotmod" % time.strftime("%Y%m%d_%H%M%S")
        )
        count = 0
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for root, dirs, files in os.walk(project):
                dirs.sort()
                files.sort()
                for filename in files:
                    full = os.path.join(root, filename)
                    if os.path.abspath(full) == os.path.abspath(target):
                        continue
                    if filename == "project_manifest.json":
                        continue
                    relative = os.path.relpath(full, project).replace(os.sep, "/")
                    archive.write(full, relative)
                    count += 1
        self._wottool_log_thread(
            "Created: %s | files packed: %d" % (target, count)
        )

    # ------------------------------------------------------------------
    # PEP 8 safe formatter / result window
    # ------------------------------------------------------------------

    def format_code_pep8(self):
        """Run the formatter and make callback failures visible to the user."""
        try:
            self._format_code_pep8_impl()
        except Exception:
            error_text = traceback.format_exc()
            try:
                self.console_line("[PEP8 ERROR] Formatting failed.")
                self.console_line(error_text)
            except Exception:
                pass
            try:
                tkMessageBox.showerror(
                    "PEP8 format - error",
                    "The formatter encountered an unexpected error.\n\n"
                    + error_text
                )
            except Exception:
                pass

    def _format_code_pep8_impl(self):
        """
        Create a cleaned preview without modifying CODE EDITOR.

        This built-in formatter deliberately applies only transformations
        that do not change Python 2.7 program semantics:
          - remove trailing spaces/tabs outside string literals;
          - reduce runs of more than two blank lines to two;
          - ensure one final newline.

        Indentation and spacing are normalized. Ordinary comments are
        removed, while shebang and Python 2.7 encoding declarations are kept.
        Docstrings, imports, names and expressions are preserved.
        """

        source = self.editor.get("1.0", "end-1c")

        if not source.strip():
            self.console_line("[PEP8] CODE EDITOR is empty.")
            return

        # Validate using the running Python interpreter. The application
        # itself is intended to run under Python 2.7.
        try:
            compile(to_bytes(source), "<CODE EDITOR>", "exec")
        except Exception:
            error_text = traceback.format_exc()
            tkMessageBox.showerror(
                "PEP8 format - syntax error",
                "The source cannot be parsed by this Python interpreter. "
                "No formatting was performed.\n\n" + error_text
            )
            return

        formatted, stats, protected_lines = self.safe_pep8_cleanup(source)

        # Validate the candidate as well. Never show an invalid candidate
        # as a successful formatting result.
        try:
            compile(to_bytes(formatted), "<PEP8 RESULT>", "exec")
        except Exception:
            tkMessageBox.showerror(
                "PEP8 format - validation error",
                "The formatted copy did not pass syntax validation. "
                "The original editor contents were not changed."
            )
            return

        self.open_pep8_result(formatted, "")

        self.console_line(
            "[PEP8] Preview created. Original CODE EDITOR was not changed."
        )

    def safe_pep8_cleanup(self, source):
        """Format a Python 2.7 source copy without changing its logic.

        Token positions protect string literals. Ordinary comments are
        removed, except shebang and source-encoding declarations required by
        Python 2.7. Docstrings remain intact. Common spacing, indentation tabs,
        trailing whitespace and excessive blank lines are normalized.
        """
        encoded = to_bytes(source)
        lines = encoded.splitlines(True)
        protected_lines = set()
        token_items = []

        try:
            generator = tokenize.generate_tokens(
                StringIO.StringIO(encoded).readline
            )
            for item in generator:
                token_items.append(item)
                if item[0] == token.STRING:
                    start_line = item[2][0]
                    end_line = item[3][0]
                    for line_number in range(start_line, end_line + 1):
                        protected_lines.add(line_number - 1)
        except Exception:
            return source, {
                "trailing": 0, "blank": 0, "newline": 0,
                "indent": 0, "spacing": 0, "comments": 0,
                "tokenize_warning": 1
            }, protected_lines

        # Build whitespace-only edits between adjacent tokens on the same
        # physical line. Token contents (especially strings/comments) remain
        # untouched. Columns are byte offsets, as returned by Python 2.7.
        edits = {}
        comments_removed = 0
        significant = []
        ignored_values = [
            token.INDENT, token.DEDENT, token.NEWLINE, token.ENDMARKER
        ]
        # NL is present in some tokenize implementations but not all
        # Python 2.7 builds. Avoid aborting the entire button callback.
        if hasattr(token, "NL"):
            ignored_values.append(token.NL)
        ignored = tuple(ignored_values)
        for item in token_items:
            if item[0] == tokenize.COMMENT:
                comment_line = item[2][0]
                comment_text = item[1]
                is_shebang = (comment_line == 1 and
                              comment_text.startswith("#!"))
                is_encoding = (
                    comment_line <= 2 and
                    ("coding" in comment_text or "coding:" in comment_text)
                )
                if not is_shebang and not is_encoding:
                    line_index = comment_line - 1
                    line_end = len(lines[line_index].rstrip("\r\n"))
                    edits.setdefault(line_index, []).append(
                        (item[2][1], line_end, "")
                    )
                    comments_removed += 1
            if item[0] not in ignored:
                significant.append(item)

        binary_ops = set(("=", "+=", "-=", "*=", "/=", "//=", "%=",
                          "**=", "==", "!=", "<", ">", "<=", ">=",
                          "+", "-", "*", "/", "//", "%", "**",
                          "|", "&", "^", "<<", ">>"))
        unary_context = set(("(", "[", "{", ",", ":", "=", "+=", "-=",
                            "*=", "/=", "return", "yield", "in", "and",
                            "or", "not"))

        def desired_gap(previous, current, before_previous, before_before_previous):
            prev_text = previous[1]
            cur_text = current[1]
            cur_type = current[0]

            if cur_type == tokenize.COMMENT:
                return "  "
            if cur_type == token.STRING or previous[0] == token.STRING:
                return None
            if cur_text in (",", ";", ")", "]", "}", "."):
                return ""
            if prev_text in ("(", "[", "{", "."):
                return ""
            if cur_text == ":":
                return ""
            if prev_text in (",", ";", ":"):
                return " "
            if cur_text in ("(", "["):
                # Calls and indexing have no space before the opening token.
                return ""
            if cur_text in binary_ops:
                # Unary +, -, and ~ stay attached to their operand.
                if cur_text in ("+", "-", "~") and (
                        prev_text in unary_context or
                        previous[0] in (token.INDENT, token.NEWLINE)):
                    return ""
                # Keyword argument assignment: func(name=value).
                if cur_text == "=" and before_previous is not None:
                    if previous[0] == token.NAME and \
                            before_previous[1] in ("(", ","):
                        return ""
                return " "
            if prev_text in binary_ops:
                if prev_text in ("+", "-", "~") and (
                        before_previous is None or
                        before_previous[1] in unary_context):
                    return ""
                if prev_text == "=" and previous[0] == token.OP:
                    if before_previous is not None and \
                            before_previous[0] == token.NAME and \
                            before_before_previous is not None and \
                            before_before_previous[1] in ("(", ","):
                        return ""
                return " "
            if cur_text in ("and", "or", "not", "in", "is") or prev_text in (
                    "and", "or", "not", "in", "is"):
                return " "
            if previous[0] == token.NAME and cur_type == token.NAME:
                return " "
            return None

        for index in range(1, len(significant)):
            previous = significant[index - 1]
            current = significant[index]
            before_previous = significant[index - 2] if index > 1 else None
            if previous[3][0] != current[2][0]:
                continue
            line_number = current[2][0] - 1
            if line_number in protected_lines:
                continue
            before_before_previous = (
                significant[index - 3] if index > 2 else None
            )
            desired = desired_gap(
                previous, current, before_previous, before_before_previous
            )
            if desired is None:
                continue
            start_col = previous[3][1]
            end_col = current[2][1]
            if end_col < start_col:
                continue
            line = lines[line_number]
            old_gap = line[start_col:end_col]
            if "\n" in old_gap or "\r" in old_gap:
                continue
            if old_gap != desired:
                edits.setdefault(line_number, []).append(
                    (start_col, end_col, desired)
                )

        spacing_changed = 0
        for line_number, line_edits in edits.items():
            line = lines[line_number]
            for start_col, end_col, replacement in sorted(
                    line_edits, reverse=True):
                line = line[:start_col] + replacement + line[end_col:]
                spacing_changed += 1
            lines[line_number] = line

        trailing_removed = 0
        indentation_changed = 0
        blank_removed = 0
        cleaned_lines = []
        blank_run = 0

        for index, raw_line in enumerate(lines):
            has_newline = raw_line.endswith("\n")
            body = raw_line[:-1] if has_newline else raw_line
            if body.endswith("\r"):
                body = body[:-1]

            if index not in protected_lines:
                # Convert leading tabs to four spaces per tab. Do not touch
                # tabs elsewhere on the line or inside string literals.
                prefix_length = len(body) - len(body.lstrip(" \t"))
                prefix = body[:prefix_length]
                if "\t" in prefix:
                    new_prefix = prefix.replace("\t", "    ")
                    body = new_prefix + body[prefix_length:]
                    indentation_changed += 1

                stripped = body.rstrip(" \t")
                if stripped != body:
                    trailing_removed += 1
                body = stripped

            line = body + ("\n" if has_newline else "")
            if not body.strip():
                blank_run += 1
                if index not in protected_lines and blank_run > 2:
                    blank_removed += 1
                    continue
            else:
                blank_run = 0
            cleaned_lines.append(line)

        result_bytes = "".join(cleaned_lines)
        newline_added = 0
        if result_bytes and not result_bytes.endswith("\n"):
            result_bytes += "\n"
            newline_added = 1

        result = to_unicode(result_bytes)
        stats = {
            "trailing": trailing_removed,
            "blank": blank_removed,
            "newline": newline_added,
            "indent": indentation_changed,
            "spacing": spacing_changed,
            "comments": comments_removed,
            "tokenize_warning": 0
        }
        return result, stats, protected_lines

    def build_pep8_report(self, source, stats, protected_lines):
        lines = source.split("\n")
        long_lines = []
        tab_lines = []
        mixed_indent_lines = []

        for index, line in enumerate(lines):
            if index in protected_lines:
                continue

            if len(line) > 79:
                long_lines.append(index + 1)

            indentation = line[:len(line) - len(line.lstrip(" \t"))]

            if "\t" in indentation:
                tab_lines.append(index + 1)

            if " " in indentation and "\t" in indentation:
                mixed_indent_lines.append(index + 1)

        report = [
            "PEP 8 SAFE CLEANUP",
            "",
            "Python syntax validation: PASSED",
            "Original CODE EDITOR: unchanged",
            "",
            "Applied changes:",
            "  Trailing whitespace removed: %d" % stats["trailing"],
            "  Excess blank lines removed: %d" % stats["blank"],
            "  Final newline added: %s" % (
                "yes" if stats["newline"] else "no"
            ),
            "  Ordinary comments removed: %d" % stats.get("comments", 0),
            "",
            "Review suggestions (not changed automatically):",
            "  Lines longer than 79 characters: %d" % len(long_lines),
            "  Lines with tab indentation: %d" % len(tab_lines),
            "  Lines with mixed indentation: %d" % len(mixed_indent_lines),
            "",
            "Imports, variables, docstrings, names and program logic were",
            "preserved. Shebang and encoding declarations were retained.",
            "Unused-code detection/removal is not",
            "performed in this safe first version.",
            "",
            "Automatic formatting is intentionally limited to changes",
            "that can be applied without rewriting Python expressions.",
        ]

        if long_lines:
            report.append("")
            report.append("Long lines: " + ", ".join(
                [str(number) for number in long_lines[:30]]
            ))

        if tab_lines:
            report.append("Tab indentation: " + ", ".join(
                [str(number) for number in tab_lines[:30]]
            ))

        if mixed_indent_lines:
            report.append("Mixed indentation: " + ", ".join(
                [str(number) for number in mixed_indent_lines[:30]]
            ))

        if stats["tokenize_warning"]:
            report.append("")
            report.append(
                "Tokenizer warning: cleanup was skipped to preserve source."
            )

        return "\n".join(report)

    def open_pep8_result(self, source, report):
        window = tk.Toplevel(self.root)
        window.title("PEP8 FORMAT - CLEANED CODE")
        window.geometry("1050x700")
        window.minsize(650, 400)
        window.transient(self.root)

        self.pep8_result_window = window
        self.pep8_result_source = source

        button_frame = tk.Frame(window, bd=1, relief=tk.GROOVE)
        button_frame.pack(side=tk.BOTTOM, fill=tk.X)

        code_frame = tk.Frame(window)
        code_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        line_canvas = tk.Canvas(
            code_frame,
            width=LINE_NUMBER_WIDTH,
            background="#eeeeee",
            highlightthickness=0,
            bd=0
        )
        line_canvas.grid(row=0, column=0, sticky="ns")

        result_text = tk.Text(
            code_frame,
            wrap=tk.NONE,
            font=(self.current_font, self.current_size),
            undo=False,
            background="white",
            foreground="black"
        )
        result_text.grid(row=0, column=1, sticky="nsew")

        vertical = tk.Scrollbar(
            code_frame,
            orient=tk.VERTICAL,
            command=result_text.yview
        )
        vertical.grid(row=0, column=2, sticky="ns")

        horizontal = tk.Scrollbar(
            code_frame,
            orient=tk.HORIZONTAL,
            command=result_text.xview
        )
        horizontal.grid(row=1, column=1, sticky="ew")

        def update_result_lines(first, last):
            vertical.set(first, last)
            line_canvas.delete("all")

            try:
                last_line = int(
                    result_text.index(
                        "@0,%d" % result_text.winfo_height()
                    ).split(".")[0]
                )
                first_line = int(
                    result_text.index("@0,0").split(".")[0]
                )
            except Exception:
                return

            for line_number in range(first_line, last_line + 2):
                info = result_text.dlineinfo("%d.0" % line_number)
                if info is None:
                    continue

                line_canvas.create_text(
                    LINE_NUMBER_WIDTH - 6,
                    info[1],
                    anchor="ne",
                    text=str(line_number),
                    font=LINE_NUMBER_FONT,
                    fill="#555555"
                )

        result_text.config(
            yscrollcommand=update_result_lines,
            xscrollcommand=horizontal.set
        )

        code_frame.grid_rowconfigure(0, weight=1)
        code_frame.grid_columnconfigure(1, weight=1)

        result_text.insert("1.0", source)
        self.configure_result_syntax_tags(result_text)
        self.highlight_result_python(result_text, source)

        # Keep the preview editable so the user can place the caret,
        # select text and scroll normally. Start at the first character.
        result_text.config(state=tk.NORMAL)
        result_text.mark_set("insert", "1.0")
        result_text.see("1.0")
        result_text.focus_set()
        self.pep8_result_text = result_text

        result_text.bind(
            "<MouseWheel>",
            lambda event: window.after_idle(update_result_lines, "0", "1")
        )
        result_text.bind(
            "<Button-4>",
            lambda event: window.after_idle(update_result_lines, "0", "1")
        )
        result_text.bind(
            "<Button-5>",
            lambda event: window.after_idle(update_result_lines, "0", "1")
        )

        tk.Button(
            button_frame,
            text="Save as...",
            font=FIXED_FONT,
            command=self.save_pep8_result
        ).pack(side=tk.LEFT, padx=4, pady=4)

        tk.Button(
            button_frame,
            text="Copy All",
            font=FIXED_FONT,
            command=self.copy_pep8_result
        ).pack(side=tk.LEFT, padx=4, pady=4)

        window.update_idletasks()
        update_result_lines("0", "1")
        window.after_idle(result_text.focus_set)

    def configure_result_syntax_tags(self, widget):
        widget.tag_configure(
            "syntax_keyword",
            foreground="#ff7700",
            font=(self.current_font, self.current_size, "bold")
        )
        widget.tag_configure("syntax_builtin", foreground="#900090")
        widget.tag_configure("syntax_comment", foreground="#dd0000")
        widget.tag_configure("syntax_string", foreground="#00aa00")
        widget.tag_configure("syntax_number", foreground="#008080")
        widget.tag_configure("syntax_definition", foreground="#0000ff")
        widget.tag_configure("syntax_operator", foreground="#555555")

    def highlight_result_python(self, widget, source):
        source_lines = source.split("\n")
        encoded_source = to_bytes(source)

        try:
            generator = tokenize.generate_tokens(
                StringIO.StringIO(encoded_source).readline
            )

            definition_expected = False

            for item in generator:
                token_type = item[0]
                token_string = item[1]
                start_line, start_byte_col = item[2]
                end_line, end_byte_col = item[3]

                if token_type in (
                    token.ENDMARKER,
                    token.NEWLINE,
                    token.INDENT,
                    token.DEDENT
                ):
                    continue

                if token_type == token.NAME and token_string in ("def", "class"):
                    definition_expected = True
                    continue

                tag_name = self.token_to_tag(
                    token_type,
                    token_string,
                    definition_expected
                )

                if token_type == token.NAME:
                    definition_expected = False

                if not tag_name:
                    continue

                if start_line < 1 or end_line < 1:
                    continue
                if start_line > len(source_lines):
                    continue
                if end_line > len(source_lines):
                    continue

                start_line_bytes = to_bytes(source_lines[start_line - 1])
                end_line_bytes = to_bytes(source_lines[end_line - 1])

                start_column = self.byte_column_to_character(
                    start_line_bytes,
                    start_byte_col
                )
                end_column = self.byte_column_to_character(
                    end_line_bytes,
                    end_byte_col
                )

                widget.tag_add(
                    tag_name,
                    "%d.%d" % (start_line, start_column),
                    "%d.%d" % (end_line, end_column)
                )

        except Exception:
            # The source was syntax-validated before the preview was opened.
            pass

    def save_pep8_result(self):
        # Save the current preview, including any manual edits.
        source = self.pep8_result_text.get("1.0", "end-1c")
        path = tkFileDialog.asksaveasfilename(
            parent=self.pep8_result_window,
            defaultextension=".py",
            filetypes=[
                ("Python files", "*.py"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            with open(path, "wb") as handle:
                handle.write(to_bytes(source))

            self.console_line("[PEP8 RESULT SAVED] " + path)

        except Exception:
            tkMessageBox.showerror(
                "Save error",
                traceback.format_exc(),
                parent=self.pep8_result_window
            )

    def copy_pep8_result(self):
        try:
            source = self.pep8_result_text.get("1.0", "end-1c")
            self.root.clipboard_clear()
            self.root.clipboard_append(source)
            self.console_line("[PEP8] Result copied to clipboard.")
        except Exception:
            self.console_line("[PEP8 COPY ERROR]\n" + traceback.format_exc())

    # ------------------------------------------------------------------
    # Font
    # ------------------------------------------------------------------

    def change_font(self, value):
        self.current_font = value
        self.apply_font()

    def change_size(self, value):
        try:
            self.current_size = int(value)
        except Exception:
            return

        self.apply_font()

    def apply_font(self):
        font_value = (
            self.current_font,
            self.current_size
        )

        self.editor.config(font=font_value)
        self.console.config(font=font_value)

        # Update bold keyword font after font changes.
        self.editor.tag_configure(
            "syntax_keyword",
            foreground="#ff7700",
            font=(
                self.current_font,
                self.current_size,
                "bold"
            )
        )

        # Line-number font intentionally remains fixed.
        self.root.after_idle(
            self.update_line_numbers
        )

    # ------------------------------------------------------------------
    # Console output
    # ------------------------------------------------------------------

    def console_write(self, message):
        message = to_unicode(message)

        self.console.config(state=tk.NORMAL)
        self.console.insert(tk.END, message)
        self.console.see(tk.END)
        self.console.config(state=tk.DISABLED)

    def console_line(self, message):
        self.console_write(message + "\n")

    def copy_console(self, event=None):
        try:
            selected = self.console.get(
                tk.SEL_FIRST,
                tk.SEL_LAST
            )

            self.root.clipboard_clear()
            self.root.clipboard_append(selected)

        except tk.TclError:
            pass

        return "break"

    # ------------------------------------------------------------------
    # File operations
    # ------------------------------------------------------------------

    def open_file(self):
        path = tkFileDialog.askopenfilename(
            filetypes=[
                ("Python files", "*.py"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        try:
            with open(path, "rb") as handle:
                content = handle.read()

            self.editor.delete("1.0", tk.END)

            self.editor.insert(
                "1.0",
                to_unicode(content)
            )

            self.current_file = path

            self.root.title(
                "World of Tanks BigWorld REPL Editor - " +
                os.path.basename(path)
            )

            self.console_line("[OPEN] " + path)

            self.refresh_search_results()
            self.update_cursor_position()
            self.update_line_numbers()
            self.schedule_syntax_highlight()

        except Exception:
            self.console_line(
                "[OPEN ERROR]\n" +
                traceback.format_exc()
            )

    def save_file(self):
        if not self.current_file:
            self.save_as()
            return

        self._save_to_path(self.current_file)

    def save_as(self):
        path = tkFileDialog.asksaveasfilename(
            defaultextension=".py",
            filetypes=[
                ("Python files", "*.py"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        self.current_file = path
        self._save_to_path(path)

    def _save_to_path(self, path):
        try:
            content = self.editor.get(
                "1.0",
                "end-1c"
            )

            with open(path, "wb") as handle:
                handle.write(to_bytes(content))

            self.current_file = path

            self.root.title(
                "World of Tanks BigWorld REPL Editor - " +
                os.path.basename(path)
            )

            self.console_line("[SAVED] " + path)

        except Exception:
            self.console_line(
                "[SAVE ERROR]\n" +
                traceback.format_exc()
            )

    # ------------------------------------------------------------------
    # Compile / Decompile
    # ------------------------------------------------------------------

    def compile_file(self):
        path = tkFileDialog.askopenfilename(
            filetypes=[
                ("Python files", "*.py"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        output_path = path + "c"

        try:
            py_compile.compile(
                path,
                cfile=output_path,
                doraise=True
            )

            self.console_line(
                "[COMPILE SUCCESS]\n" +
                path + "\n" +
                "Output: " + output_path
            )

        except Exception:
            self.console_line(
                "[COMPILE ERROR]\n" +
                traceback.format_exc()
            )

    def decompile_file(self):
        path = tkFileDialog.askopenfilename(
            filetypes=[
                ("Compiled Python files", "*.pyc"),
                ("All files", "*.*")
            ]
        )

        if not path:
            return

        if uncompyle2 is None:
            self.console_line(
                "[DECOMPILE ERROR] "
                "uncompyle2 is not installed."
            )
            return

        output_path = os.path.splitext(path)[0] + ".py"
        temp_path = output_path + ".tmp"

        try:
            with open(temp_path, "w") as output_file:
                uncompyle2.uncompyle_file(
                    path,
                    output_file
                )

            if os.path.exists(output_path):
                os.remove(output_path)

            os.rename(temp_path, output_path)

            self.console_line(
                "[DECOMPILE SUCCESS]\n" +
                path + "\n" +
                "Output: " + output_path
            )

        except Exception:
            try:
                if os.path.exists(temp_path):
                    os.remove(temp_path)
            except Exception:
                pass

            self.console_line(
                "[DECOMPILE ERROR]\n" +
                traceback.format_exc()
            )

    # ------------------------------------------------------------------
    # TCP connection
    # ------------------------------------------------------------------

    def connect(self):
        if self.connected:
            self.console_line("[INFO] Already connected.")
            return

        host = self.host_var.get().strip()

        try:
            port = int(self.port_var.get().strip())
        except Exception:
            self.console_line("[ERROR] Invalid port.")
            return

        sock = None

        try:
            sock = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            sock.settimeout(5.0)
            sock.connect((host, port))
            sock.settimeout(None)

            self.socket = sock
            self.connected = True

            self.console_line(
                "[CONNECTED] %s:%d" % (host, port)
            )

            thread = threading.Thread(
                target=self.reader_thread,
                args=(sock,)
            )

            thread.setDaemon(True)
            thread.start()

        except Exception:
            self.socket = None
            self.connected = False

            if sock is not None:
                try:
                    sock.close()
                except Exception:
                    pass

            self.console_line(
                "[CONNECTION ERROR]\n" +
                traceback.format_exc()
            )

    def disconnect(self):
        sock = self.socket

        self.socket = None
        self.connected = False

        if sock is not None:
            try:
                sock.shutdown(socket.SHUT_RDWR)
            except Exception:
                pass

            try:
                sock.close()
            except Exception:
                pass

        self.console_line("[DISCONNECTED]")

    # ------------------------------------------------------------------
    # TCP reader
    # ------------------------------------------------------------------

    def recv_exact(self, sock, size):
        chunks = []
        received = 0

        while received < size:
            data = sock.recv(
                min(65536, size - received)
            )

            if not data:
                raise IOError(
                    "Connection closed by remote host"
                )

            chunks.append(data)
            received += len(data)

        return "".join(chunks)

    def reader_thread(self, sock):
        try:
            while True:
                header = []

                while True:
                    char = sock.recv(1)

                    if not char:
                        raise IOError(
                            "Connection closed by remote host"
                        )

                    if char == "\n":
                        break

                    header.append(char)

                    if len(header) > MAX_HEADER_SIZE:
                        raise IOError(
                            "Response header too large"
                        )

                header = "".join(header).strip()

                if not header:
                    continue

                parts = header.split()

                if len(parts) != 3:
                    raise IOError(
                        "Invalid response header: " + header
                    )

                response_type = parts[0]
                response_id = parts[1]

                try:
                    size = int(parts[2])
                except Exception:
                    raise IOError(
                        "Invalid response size: " + header
                    )

                if size < 0 or size > MAX_RESPONSE_SIZE:
                    raise IOError(
                        "Response size out of range: " + header
                    )

                payload = ""

                if size:
                    payload = self.recv_exact(sock, size)

                self.queue.put((
                    response_type,
                    response_id,
                    payload
                ))

        except Exception as error:
            self.queue.put((
                "CONNECTION_CLOSED",
                "",
                str(error)
            ))

    # ------------------------------------------------------------------
    # TCP sending
    # ------------------------------------------------------------------

    def send_command(self, command):
        if not self.connected or self.socket is None:
            self.console_line("[ERROR] Not connected.")
            return

        try:
            payload = to_bytes(command)

            if not payload:
                return

            self.command_id += 1
            command_id = self.command_id

            header = "COMMAND %d %d\n" % (
                command_id,
                len(payload)
            )

            packet = header + payload

            with self.send_lock:
                if self.socket is None:
                    raise IOError("Socket is not connected")

                self.socket.sendall(packet)

            self.console_line(
                "[SENT] Command %d" % command_id
            )

        except Exception:
            self.console_line(
                "[SEND ERROR]\n" +
                traceback.format_exc()
            )

            self.disconnect()

    def send_selected(self):
        try:
            command = self.editor.get(
                tk.SEL_FIRST,
                tk.SEL_LAST
            )

        except tk.TclError:
            self.console_line(
                "[INFO] No text selected."
            )
            return

        self.send_command(command)

    def send_all(self):
        command = self.editor.get(
            "1.0",
            "end-1c"
        )

        self.send_command(command)

    def send_manual_command(self, event=None):
        command = self.command_entry.get()

        if command.strip():
            self.send_command(command)

        self.command_entry.delete(0, tk.END)

        return "break"

    # ------------------------------------------------------------------
    # Queue processing
    # ------------------------------------------------------------------

    def process_queue(self):
        # WOTTool queue: all GUI updates happen here on Tk's main thread.
        try:
            while True:
                event_type, payload = self.wottool_queue.get_nowait()
                if event_type == "LOG":
                    self.wottool_log_write(payload)
                elif event_type == "ERROR":
                    self.wottool_log_write("[ERROR]\n" + payload)
                elif event_type == "FINISH":
                    self._wottool_finish()
        except Queue.Empty:
            pass

        try:
            while True:
                item = self.queue.get_nowait()

                response_type, response_id, payload = item

                if response_type == "HELLO":
                    self.console_line(
                        "[SERVER] " + to_unicode(payload)
                    )

                elif response_type == "RESULT":
                    self.console_write(
                        to_unicode(payload)
                    )

                elif response_type == "ERROR":
                    self.console_write(
                        to_unicode(payload)
                    )

                elif response_type == "END":
                    pass

                elif response_type == "CONNECTION_CLOSED":
                    self.console_line(
                        "\n[CONNECTION CLOSED] " +
                        to_unicode(payload)
                    )

                    self.connected = False

                    if self.socket is not None:
                        try:
                            self.socket.close()
                        except Exception:
                            pass

                    self.socket = None

        except Queue.Empty:
            pass

        self.root.after(
            50,
            self.process_queue
        )

    # ------------------------------------------------------------------
    # Shutdown
    # ------------------------------------------------------------------

    def on_close(self):
        if self.syntax_update_after is not None:
            try:
                self.root.after_cancel(
                    self.syntax_update_after
                )
            except Exception:
                pass

        if self.search_update_after is not None:
            try:
                self.root.after_cancel(
                    self.search_update_after
                )
            except Exception:
                pass

        self.hide_search_popup()
        self.disconnect()
        self.root.destroy()


# ----------------------------------------------------------------------
# Entry point
# ----------------------------------------------------------------------

if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--bw-decode":
        source_path = sys.argv[2]
        if "--log-file" in sys.argv:
            log_index = sys.argv.index("--log-file")
            if log_index + 1 < len(sys.argv):
                BW_LOG_FILE = sys.argv[log_index + 1]
        try:
            status, details = bw_process_xml_file(source_path)
            if status == "skipped":
                bw_log("XML SKIPPED (already readable): " + source_path)
                sys.exit(10)
            else:
                bw_log(
                    "XML DECODED: %s | %d bytes -> %d bytes | %.3fs" %
                    (source_path, details.get("input_size", 0),
                     details.get("output_size", 0),
                     details.get("total_time", 0.0))
                )
            sys.exit(0)
        except Exception:
            bw_log("XML DECODE ERROR: " + source_path)
            bw_log(traceback.format_exc())
            sys.exit(2)

    root = tk.Tk()
    app = REPLEditor(root)
    root.mainloop()