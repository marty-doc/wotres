# -*- coding: utf-8 -*-
from __future__ import print_function
import os
import sys
import tempfile
import shutil
import zipfile

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from includes.ai.project_explorer import ProjectExplorer
from includes.ai.manager import AIManager


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def run():
    root = tempfile.mkdtemp(prefix="bwme_ai_smoke_")
    try:
        docs = os.path.join(root, "docs")
        os.makedirs(docs)
        readme = os.path.join(root, "README_RU_EN.md")
        source = os.path.join(docs, "packed_section_notes.md")
        binary = os.path.join(root, "sample.model")
        obj = os.path.join(root, "sample.obj")
        docx = os.path.join(docs, "Model_file_packing_rules.docx")
        with open(readme, "wb") as handle:
            handle.write(b"BigWorld Model Editor project")
        with open(source, "wb") as handle:
            handle.write(b"PackedSection model sections and UNKNOWN bytes")
        with open(binary, "wb") as handle:
            handle.write(b"\x00\xff\x10\x62\xa1\x4e\x45")
        with open(obj, "wb") as handle:
            handle.write(b"v 0 0 0\nv 1 0 0\nv 0 1 0\nvt 0 0\nvt 1 0\nvt 0 1\nvn 0 0 1\nusemtl hull\nf 1/1/1 2/2/1 3/3/1\n")
        archive = zipfile.ZipFile(docx, "w")
        try:
            archive.writestr(
                "word/document.xml",
                '<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"><w:body><w:p><w:r><w:t>PackedSection preservation rules for BigWorld models</w:t></w:r></w:p></w:body></w:document>'
            )
        finally:
            archive.close()

        explorer = ProjectExplorer(root)
        inventory, truncated = explorer.inventory()
        require("sample.model" in inventory, "Binary resources should be listed")
        context = explorer.build_context("PackedSection preservation rules model UNKNOWN")
        require("packed_section_notes.md" in context, "Relevant project docs were not retrieved")
        require("Model_file_packing_rules.docx" in context, "DOCX model knowledge was not retrieved")
        require("preservation rules" in context, "DOCX text was not extracted")
        require("sample.model" in context, "Project inventory omitted the binary resource")
        require("\\x00\\xff" not in context, "Binary bytes must not enter AI context")
        require(not truncated, "Small test inventory was unexpectedly truncated")

        outside = os.path.join(os.path.dirname(root), "outside.txt")
        with open(outside, "wb") as handle:
            handle.write(b"must not be readable from project explorer")
        try:
            require(explorer._read_text(outside) is None, "Path traversal boundary was not enforced")
        finally:
            try:
                os.remove(outside)
            except Exception:
                pass

        manager = AIManager(root, mode="Local")
        obj_analysis = manager._analyze_active_resource(obj)
        require(obj_analysis.get("details", {}).get("triangles_estimate") == 1,
                "Active OBJ resource was not analyzed")
        manager.start()
        require(manager.is_running(), "AI manager did not start")
        require(not manager.is_busy(), "AI manager should start idle")
        manager.set_mode("Local + Internet")
        require(manager.mode == "Local + Internet", "AI mode did not update")
        manager.stop()
        require(not manager.is_running(), "AI manager did not stop")
        print("AI smoke tests passed: project inventory, retrieval, binary exclusion, path boundary and lifecycle")
    finally:
        shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    run()
