# -*- coding: utf-8 -*-
"""Read-only project explorer and lightweight retrieval for the AI assistant."""
from __future__ import print_function
import os
import re
import zipfile
import xml.etree.ElementTree as ET

TEXT_EXTENSIONS = set((".py", ".pyw", ".md", ".txt", ".json", ".xml", ".docx",
                       ".ini", ".cfg", ".bat", ".yml", ".yaml", ".csv",
                       ".obj", ".mtl", ".mfm"))
SKIP_DIRS = set((".git", "__pycache__", "TEMP", ".idea", ".vscode",
                 ".venv", "venv", "Conversations", "Cache"))
MAX_FILE_BYTES = 256 * 1024
MAX_WALK_FILES = 3000
MAX_CONTEXT_CHARS = 22000

try:
    text_type = unicode
except NameError:
    text_type = str


def _decode(raw):
    try:
        return raw.decode("utf-8")
    except Exception:
        try:
            return raw.decode("cp1251")
        except Exception:
            return raw.decode("latin-1", "replace")


def _tokens(value):
    if not isinstance(value, text_type):
        try:
            value = value.decode("utf-8")
        except Exception:
            value = value.decode("cp1251", "replace")
    value = value.lower()
    return [item for item in re.split(u"[^a-z0-9_а-яё]+", value)
            if len(item) > 1]


class ProjectExplorer(object):
    """Indexes readable project text on demand; binary resources are never uploaded."""

    def __init__(self, project_root):
        root = os.path.abspath(project_root)
        if not isinstance(root, text_type):
            root = _decode(root)
        self.project_root = root

    def _inside_root(self, path):
        # Normalize Windows/Python 2 byte paths before resolving symlinks.
        if not isinstance(path, text_type):
            path = _decode(path)
        # Resolve symlinks before checking containment so a project link cannot
        # expose files located outside the selected project directory.
        candidate = os.path.realpath(os.path.abspath(path))
        root = os.path.realpath(self.project_root)
        if candidate == root:
            return True
        return candidate.lower().startswith((root + os.sep).lower())

    def _relative(self, path):
        try:
            relative = os.path.relpath(path, self.project_root)
        except Exception:
            relative = path
        if not isinstance(relative, text_type):
            relative = _decode(relative)
        return relative.replace(u"\\", u"/")

    def inventory(self):
        files = []
        for current, dirs, names in os.walk(self.project_root):
            dirs[:] = [name for name in dirs if name not in SKIP_DIRS]
            for name in names:
                full = os.path.join(current, name)
                rel = self._relative(full)
                files.append(rel)
                if len(files) >= MAX_WALK_FILES:
                    return sorted(files), True
        return sorted(files), False

    def _read_docx(self, path):
        archive = None
        try:
            archive = zipfile.ZipFile(path, "r")
            document_info = archive.getinfo("word/document.xml")
            if document_info.file_size > 2 * 1024 * 1024:
                return None
            raw = archive.read("word/document.xml")
            root = ET.fromstring(raw)
            paragraphs = []
            for node in root.iter():
                if node.tag.endswith("}t") and node.text:
                    paragraphs.append(node.text)
            return u"\n".join(paragraphs)
        except Exception:
            return None
        finally:
            if archive is not None:
                archive.close()

    def _read_text(self, path):
        if not self._inside_root(path):
            return None
        extension = os.path.splitext(path)[1].lower()
        if extension not in TEXT_EXTENSIONS:
            return None
        try:
            if os.path.getsize(path) > MAX_FILE_BYTES:
                return None
            if extension == ".docx":
                return self._read_docx(path)
            with open(path, "rb") as handle:
                return _decode(handle.read())
        except Exception:
            return None

    def build_context(self, question, active_file=None):
        if active_file and not isinstance(active_file, text_type):
            active_file = _decode(active_file)
        inventory, truncated = self.inventory()
        terms = _tokens(question)
        ranked = []
        baseline = ("README_RU_EN.md", "docs/README_WOT_MODELS_GUIDE.md",
                    "docs/AI_ASSISTANT.md")
        for rel in inventory:
            full = os.path.join(self.project_root, rel.replace("/", os.sep))
            if os.path.splitext(rel)[1].lower() not in TEXT_EXTENSIONS:
                continue
            content = self._read_text(full)
            if content is None:
                continue
            low_path = rel.lower()
            low_content = content.lower()
            score = 0
            for term in terms:
                if term in low_path:
                    score += 5
                count = low_content.count(term)
                if count:
                    score += min(count, 8)
            if rel in baseline:
                score += 4
            if active_file and self._inside_root(active_file):
                if os.path.abspath(full) == os.path.abspath(active_file):
                    score += 100
            if score:
                ranked.append((score, rel, content))
        ranked.sort(key=lambda item: (-item[0], item[1]))

        parts = []
        root_text = self.project_root if isinstance(self.project_root, text_type) else _decode(self.project_root)
        parts.append(u"PROJECT ROOT: " + root_text)
        parts.append("PROJECT FILE INVENTORY (relative paths):")
        parts.append(u"\n".join(inventory[:500]))
        if truncated:
            parts.append("[Inventory truncated at %d files]" % MAX_WALK_FILES)

        used = sum(len(part) for part in parts)
        for score, rel, content in ranked[:8]:
            excerpt = content[:3500]
            block = u"\n--- FILE: %s (relevance %d) ---\n%s" % (rel, score, excerpt)
            if used + len(block) > MAX_CONTEXT_CHARS:
                break
            parts.append(block)
            used += len(block)

        if active_file:
            if self._inside_root(active_file):
                parts.append(u"ACTIVE RESOURCE: " + self._relative(active_file))
            else:
                parts.append("ACTIVE RESOURCE is outside the shared project root; its contents were not read.")
        parts.append("Binary model/resource files are listed but are not sent as text. Analyze them only through the editor's resource workers and explicit user-provided analysis results.")
        return u"\n".join(parts)
