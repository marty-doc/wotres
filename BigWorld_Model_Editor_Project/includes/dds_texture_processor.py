# -*- coding: utf-8 -*-
"""
DDS texture optimization pipeline for BigWorld resources.
Python 2.7 / 3.x compatible. Uses Microsoft DirectXTex texconv.exe as an
external codec; never overwrites the source file.

This module is intentionally separate from dds_worker.py:
- dds_worker owns lossless DDS container inspection and preservation.
- this module makes image-level conversion decisions and verifies texconv output.
"""
from __future__ import print_function
import os
import sys
import json
import shutil
import tempfile
import subprocess
import traceback

try:
    from . import dds_worker
except (ImportError, ValueError):
    import dds_worker

PROFILES = {
    "small": {"am": 512, "anm": 512, "gmm": 256, "ao": 256},
    "medium": {"am": 1024, "anm": 1024, "gmm": 512, "ao": 512},
    "large": {"am": 2048, "anm": 2048, "gmm": 1024, "ao": 1024}
}
BLOCK_BYTES = {"DXT1": 8, "BC1": 8, "DXT3": 16, "DXT5": 16,
               "BC2": 16, "BC3": 16, "ATI2": 16, "BC5": 16}
DXGI_BLOCK_BYTES = {71: 8, 72: 8, 74: 16, 75: 16, 77: 16, 78: 16,
                    83: 16, 84: 16}
DXGI_NAMES = {71: "BC1_UNORM", 72: "BC1_UNORM_SRGB",
              74: "BC2_UNORM", 75: "BC2_UNORM_SRGB",
              77: "BC3_UNORM", 78: "BC3_UNORM_SRGB",
              83: "BC5_UNORM", 84: "BC5_SNORM"}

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

def _is_power_of_two(value):
    return value > 0 and (value & (value - 1)) == 0

def _format_info(header):
    dx10 = header.get("dx10")
    if dx10:
        code = dx10.get("dxgi_format")
        return DXGI_NAMES.get(code, "DXGI_%s" % code), DXGI_BLOCK_BYTES.get(code)
    fourcc = header.get("pixel_format", {}).get("fourcc", "")
    return fourcc, BLOCK_BYTES.get(fourcc)

def _mip_count(header):
    count = int(header.get("mipmap_count") or 0)
    if count > 0:
        return count
    flags = int(header.get("flags") or 0)
    caps = int(header.get("caps") or 0)
    if (flags & 0x20000) or (caps & 0x400000):
        levels, width, height = 1, int(header["width"]), int(header["height"])
        while width > 1 or height > 1:
            width, height = max(1, width // 2), max(1, height // 2)
            levels += 1
        return levels
    return 1

def estimate_texture_bytes(width, height, block_bytes, mip_count):
    """Estimate compressed GPU storage; includes only declared mip levels."""
    if not block_bytes:
        return None
    levels = max(1, int(mip_count or 1))
    total = 0
    w, h = int(width), int(height)
    for unused in range(levels):
        total += max(1, (w + 3) // 4) * max(1, (h + 3) // 4) * block_bytes
        w, h = max(1, w // 2), max(1, h // 2)
    return total

def classify_texture(path):
    name = os.path.splitext(os.path.basename(path or ""))[0].lower()
    if name.endswith("_am"):
        return "AM"
    if name.endswith("_anm"):
        return "ANM"
    if name.endswith("_gmm"):
        return "GMM"
    if name.endswith("_ao"):
        return "AO"
    if name.endswith("_id") or "colorid" in name:
        return "ID"
    if "hangarshadowmap" in name or "shadowmap" in name:
        return "SHADOW"
    return "UNKNOWN"

def recommend(header, role, profile):
    profile = str(profile or "medium").lower()
    if profile not in PROFILES:
        raise ValueError("Unknown profile: %s (use Small, Medium or Large)" % profile)
    width, height = header["width"], header["height"]
    current_format, block_bytes = _format_info(header)
    target_size = PROFILES[profile].get(role.lower())
    target_format = None
    reason = []
    if role in ("ID", "SHADOW"):
        reason.append("Special-purpose texture: preserve original by default")
    elif role == "AM":
        if current_format in ("DXT1", "BC1", "BC1_UNORM", "BC1_UNORM_SRGB"):
            target_format = "BC1_UNORM"
        elif current_format in ("DXT5", "BC3", "BC3_UNORM", "BC3_UNORM_SRGB"):
            target_format = "BC3_UNORM"
            reason.append("Existing BC3 retained; alpha semantics are not inferred from the header")
        else:
            reason.append("Unknown AM encoding: preserve format until alpha and client support are verified")
    elif role == "ANM":
        target_format = "BC3_UNORM"
        reason.append("Keep BC3/DXT5nm: source normal-map channel packing must not be changed blindly")
    elif role == "GMM":
        target_format = "BC1_UNORM"
        reason.append("GMM is recommended as linear BC1 for this resource family")
    elif role == "AO":
        if current_format in ("DXT5", "BC3", "BC3_UNORM", "BC3_UNORM_SRGB"):
            target_format = "BC3_UNORM"
            reason.append("Keep BC3 until AO channel/alpha usage is verified")
        elif current_format in ("DXT1", "BC1", "BC1_UNORM", "BC1_UNORM_SRGB"):
            target_format = "BC1_UNORM"
        else:
            reason.append("Unknown AO encoding: preserve format")
    else:
        reason.append("Texture role is unknown: preserve format")
    return {
        "role": role, "profile": profile,
        "source_width": width, "source_height": height,
        "source_format": current_format, "target_format": target_format,
        "max_dimension": target_size,
        "resize_required": bool(target_size and max(width, height) > target_size),
        "power_of_two": _is_power_of_two(width) and _is_power_of_two(height),
        "mip_count": _mip_count(header),
        "estimated_gpu_bytes": estimate_texture_bytes(
            width, height, block_bytes, _mip_count(header)),
        "reasons": reason
    }

def _find_executable(name):
    """Python 2.7-compatible executable lookup."""
    if os.path.isfile(name):
        return name
    extensions = os.environ.get("PATHEXT", ".EXE;.BAT;.CMD").split(";")
    candidates = [name]
    if not os.path.splitext(name)[1]:
        candidates.extend([name + ext.lower() for ext in extensions])
        candidates.extend([name + ext.upper() for ext in extensions])
    for folder in os.environ.get("PATH", "").split(os.pathsep):
        folder = folder.strip("\\\"")
        for candidate in candidates:
            full = os.path.join(folder or os.curdir, candidate)
            if os.path.isfile(full):
                return full
    return None

def find_texconv(requested=None, includes_dir=None):
    candidates = []
    if requested:
        candidates.append(requested)
    if os.environ.get("TEXCONV_PATH"):
        candidates.append(os.environ.get("TEXCONV_PATH"))
    if includes_dir:
        candidates.extend([
            os.path.join(includes_dir, "texconv.exe"),
            os.path.join(os.path.dirname(includes_dir), "tools", "texconv.exe"),
            os.path.join(os.path.dirname(includes_dir), "tools", "DirectXTex", "texconv.exe")
        ])
    candidates.append("texconv.exe")
    for candidate in candidates:
        if candidate:
            found = _find_executable(candidate)
            if found:
                return found
    return None

def run_worker(request):
    operation = str(request.get("operation", "analyze")).lower()
    source = request.get("input_path") or request.get("source_path")
    output = request.get("output_path") or request.get("destination_path")
    result = {"status": "error", "operation": operation, "source_path": source,
              "result_path": None, "error_code": None, "warnings": [], "details": {}}
    try:
        if not source or not os.path.isfile(source):
            raise ValueError("DDS input file does not exist")
        data, header, warnings = dds_worker.read_dds(source)
        role = request.get("role") or classify_texture(source)
        profile = request.get("profile", "medium")
        plan = recommend(header, role, profile)
        result["warnings"] = list(warnings)
        result["details"] = {"plan": plan, "source_file_size": len(data),
                             "source_sha256": dds_worker.hashlib.sha256(data).hexdigest()}
        if operation in ("analyze", "check", "validate"):
            result["status"] = "success"
            return result
        if operation != "optimize":
            raise ValueError("Unsupported texture operation: %s" % operation)
        if role in ("ID", "SHADOW", "UNKNOWN"):
            result["status"] = "skipped"
            result["warnings"].append("Special or unknown texture role; no automatic conversion performed")
            return result
        if not output:
            raise ValueError("optimize requires output_path")
        if os.path.normcase(os.path.abspath(source)) == os.path.normcase(os.path.abspath(output)):
            raise ValueError("Output must differ from source; source textures are never overwritten")
        if os.path.exists(output):
            raise ValueError("Output already exists; choose a new destination to avoid overwriting resources")
        if not plan["target_format"]:
            result["status"] = "skipped"
            result["warnings"].append("No safe target format could be selected")
            return result

        # BC5 is not automatically selected for DXT5nm ANM textures. Correct
        # conversion requires unpacking Alpha->X and Green->Y before BC5 encoding.
        requested_format = request.get("target_format")
        if requested_format:
            requested_format = str(requested_format).upper()
            allowed = ("BC1_UNORM", "BC3_UNORM", "BC5_UNORM")
            if requested_format not in allowed:
                raise ValueError("Unsupported target_format: %s" % requested_format)
            if requested_format == "BC1_UNORM" and plan["source_format"] in ("DXT5", "BC3", "BC3_UNORM", "BC3_UNORM_SRGB") and not request.get("allow_alpha_loss"):
                raise ValueError("BC3-to-BC1 may discard alpha; set allow_alpha_loss only after verifying the texture does not use alpha")
            if requested_format == "BC5_UNORM":
                if role != "ANM":
                    raise ValueError("BC5 output is reserved for normal maps")
                if plan["source_format"] in ("DXT5", "BC3", "BC3_UNORM", "BC3_UNORM_SRGB"):
                    raise ValueError("BC5 conversion of DXT5nm ANM is blocked until Alpha/Green channel repacking and client support are verified")
                if request.get("normal_map_layout") != "rg":
                    raise ValueError("BC5 requires explicit normal_map_layout=rg; channel semantics cannot be guessed")
            plan["target_format"] = requested_format

        includes_dir = request.get("includes_dir") or os.path.dirname(os.path.abspath(__file__))
        texconv = find_texconv(request.get("texconv_path"), includes_dir)
        if not texconv:
            raise ValueError("texconv.exe not found. Set texconv_path or TEXCONV_PATH; no source files were changed")

        output_dir = os.path.dirname(os.path.abspath(output))
        if not os.path.isdir(output_dir):
            os.makedirs(output_dir)
        temp_dir = tempfile.mkdtemp(prefix="bw_dds_opt_")
        try:
            command = [texconv, "-f", plan["target_format"], "-m", "0",
                       "-pow2", "-dx9", "-y", "-nologo", "-o", temp_dir]
            if plan["max_dimension"] and max(header["width"], header["height"]) > plan["max_dimension"]:
                command.extend(["-maxsize", str(plan["max_dimension"])])
            command.append(os.path.abspath(source))
            process = subprocess.Popen(command, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            stdout, stderr = process.communicate()
            produced = os.path.join(temp_dir, os.path.basename(source))
            if process.returncode != 0 or not os.path.isfile(produced):
                raise RuntimeError("texconv failed (exit %s): %s %s" %
                                   (process.returncode, _text(stdout), _text(stderr)))
            out_data, out_header, out_warnings = dds_worker.read_dds(produced)
            if out_header["width"] > header["width"] or out_header["height"] > header["height"]:
                raise RuntimeError("Optimizer unexpectedly upscaled the texture; output rejected")
            if out_header["width"] > plan["max_dimension"] or out_header["height"] > plan["max_dimension"]:
                raise RuntimeError("Optimizer output exceeds the selected profile limit")
            shutil.move(produced, output)
            result["result_path"] = output
            out_format, out_block_bytes = _format_info(out_header)
            result["details"].update({
                "output_file_size": len(out_data),
                "output_dimensions": [out_header["width"], out_header["height"]],
                "output_format": out_format,
                "output_mipmap_count": _mip_count(out_header),
                "output_estimated_gpu_bytes": estimate_texture_bytes(
                    out_header["width"], out_header["height"], out_block_bytes,
                    _mip_count(out_header)),
                "size_reduction_bytes": len(data) - len(out_data),
                "size_reduction_percent": round(
                    (1.0 - float(len(out_data)) / max(1, len(data))) * 100.0, 2),
                "texconv_command": command,
                "texconv_stdout": _text(stdout),
                "texconv_stderr": _text(stderr),
                "output_warnings": out_warnings
            })
            result["status"] = "success"
        finally:
            shutil.rmtree(temp_dir, ignore_errors=True)
    except Exception as exc:
        result["error_code"] = "DDS_TEXTURE_PROCESSOR_ERROR"
        result["error"] = _text(exc)
        result["traceback"] = traceback.format_exc()
    return result

def _stdio():
    raw = sys.stdin.read()
    if isinstance(raw, bytes):
        raw = raw.decode("utf-8", "replace")
    try:
        response = run_worker(json.loads(raw))
    except Exception as exc:
        response = {"status": "error", "error_code": "DDS_TEXTURE_REQUEST_ERROR",
                    "error": _text(exc)}
    sys.stdout.write(json.dumps(response, ensure_ascii=True) + "\n")
    sys.stdout.flush()
    return 0 if response.get("status") in ("success", "skipped") else 1

def main(argv=None):
    if argv is None:
        argv = sys.argv[1:]
    # Dispatcher stdio mode does not use positional CLI arguments.
    if "--stdio" in argv:
        return _stdio()
    import argparse
    parser = argparse.ArgumentParser(description="BigWorld DDS texture optimizer")
    parser.add_argument("operation", choices=("analyze", "optimize"))
    parser.add_argument("input")
    parser.add_argument("output", nargs="?")
    parser.add_argument("--profile", choices=("small", "medium", "large"), default="medium")
    parser.add_argument("--texconv", default=None)
    parser.add_argument("--stdio", action="store_true")
    args = parser.parse_args(argv)
    response = run_worker({"operation": args.operation, "input_path": args.input,
                           "output_path": args.output, "profile": args.profile,
                           "texconv_path": args.texconv})
    print(json.dumps(response, ensure_ascii=True, indent=2))
    return 0 if response.get("status") in ("success", "skipped") else 1

if __name__ == "__main__":
    sys.exit(main())
