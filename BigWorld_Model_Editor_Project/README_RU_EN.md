# BigWorld Model Editor — project snapshot

Target: Windows + Python 2.7 compatibility (Python 3 compatibility where possible).

## Run

```bat
run_editor.bat
```

The launcher prefers `C:\Python27\python.exe` when present, otherwise it uses `python` from PATH. Tkinter is required. The 3D viewport additionally requires PyOpenGL and pyopengltk; without them the main text editor still starts, but the 3D viewport is unavailable.

## Contents

- `bigworld_model_editor.py` — current GUI prototype from the supplied source, with non-destructive creation of adjacent `TEMP` directory at startup. Existing TEMP contents are never cleared.
- `modules/io/` — modular I/O experiments for OBJ, primitives, PackedSection, visual, model and DDS.
- `tools/` — auditor, converter, Havok helper, optimization orchestrator and previous workers/builders.
- `docs/` — technical guide and original requirement documents.
- `samples/` — sample model bundles from the supplied source archive.
- `TEMP/` — runtime scratch directory; it is not cleaned automatically.

## Important status / safety

This is a consolidated development snapshot, **not a claim that every format is fully round-trip safe yet**. The current GUI has a functional OBJ-oriented mesh editor and basic file/header utilities, but the GUI's `.primitives_processed` import/export and complete `.visual_processed` / `.model` generation are not all integrated into one verified pipeline. Several helper scripts in `tools/` and `modules/io/` are research implementations and must be validated against untouched files from the target WoT client before writing production assets.

The PackedSection format is especially sensitive: do not overwrite original client assets with generated files until they pass binary validation and an in-game test. Prefer writing to a separate output directory and keep backups. Havok removal is potentially destructive to destruction behavior; use the auditor/cleaner only on copies.

## Next integration milestones

1. Define one shared `MeshData` representation and make OBJ import/export tests deterministic.
2. Validate BinSection directory layout and vertex formats against real client samples.
3. Validate PackedSection string table, node types, offsets and recursive encoding against client-produced `.visual_processed` samples.
4. Integrate one transactional Save Bundle pipeline: geometry → primitives → visual → model → audit.
5. Add round-trip tests (decode → encode → compare semantics) and never report a successful export when a stage is still a placeholder.

## Runtime folder behavior

`TEMP` is created next to `bigworld_model_editor.py` only if it does not exist. No files are deleted from it.
