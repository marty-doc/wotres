# -*- coding: utf-8 -*-
"""Run the checked-in Microsoft texconv.exe on a tiny DDS fixture (Windows CI)."""
from __future__ import print_function
import os
import sys
import struct
import tempfile
import shutil
import subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
INCLUDES = os.path.join(ROOT, "includes")
TOOLS = os.path.join(ROOT, "tools")
TEXCONV = os.path.join(TOOLS, "texconv.exe")
sys.path.insert(0, INCLUDES)
import dds_worker
import dds_texture_processor


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def make_dxt1_fixture(path):
    pixel_format = [32, 4, struct.unpack("<I", b"DXT1")[0], 0, 0, 0, 0, 0]
    values = ([124, 0x1007, 4, 4, 8, 0, 0] + ([0] * 11) +
              pixel_format + [0x1000, 0, 0, 0, 0])
    data = b"DDS " + struct.pack("<31I", *values) + b"12345678"
    with open(path, "wb") as handle:
        handle.write(data)


def run():
    require(os.path.isfile(TEXCONV), "texconv.exe is missing from tools/")
    located = dds_texture_processor.find_texconv(includes_dir=INCLUDES)
    require(os.path.normcase(os.path.abspath(located)) ==
            os.path.normcase(os.path.abspath(TEXCONV)),
            "Texture processor did not locate tools/texconv.exe")

    folder = tempfile.mkdtemp(prefix="bw_texconv_ci_")
    try:
        source = os.path.join(folder, "tiny_AM.dds")
        output_dir = os.path.join(folder, "out")
        os.makedirs(output_dir)
        make_dxt1_fixture(source)

        command = [TEXCONV, "-f", "BC1_UNORM", "-m", "0", "-pow2",
                   "-dx9", "-y", "-nologo", "-o", output_dir, source]
        process = subprocess.Popen(command, stdout=subprocess.PIPE,
                                   stderr=subprocess.PIPE)
        stdout, stderr = process.communicate()
        require(process.returncode == 0,
                "texconv failed (exit %s): %s %s" %
                (process.returncode, stdout, stderr))

        output = os.path.join(output_dir, "tiny_AM.dds")
        require(os.path.isfile(output), "texconv did not create output DDS")
        data, header, warnings = dds_worker.read_dds(output)
        require(header["width"] == 4 and header["height"] == 4,
                "Unexpected output dimensions")
        require(header["pixel_format"]["fourcc"] == "DXT1",
                "Expected legacy DXT1/BC1 FourCC with -dx9")
        require(header["mipmap_count"] >= 1,
                "Output DDS has no mip level")
        require(len(data) > 128, "Output DDS payload is empty")

        # Exercise the actual worker's optimize path and folder lookup too.
        optimized = os.path.join(folder, "worker_output.dds")
        result = dds_texture_processor.run_worker({
            "operation": "optimize",
            "input_path": source,
            "output_path": optimized,
            "includes_dir": INCLUDES,
            "profile": "small"
        })
        require(result.get("status") == "success",
                "DDS texture processor failed with texconv: %s" % result)
        require(os.path.isfile(optimized),
                "DDS texture processor did not create its output")
        print("texconv integration passed: executable launch, BC1 conversion, "
              "legacy DDS header, mipmaps, processor integration")
    finally:
        shutil.rmtree(folder, ignore_errors=True)


if __name__ == "__main__":
    run()
