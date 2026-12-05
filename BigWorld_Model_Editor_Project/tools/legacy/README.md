# Legacy tools

This folder preserves standalone experimental utilities that are no longer used by the main GUI.

`packed_section_decoder_encoder.py` is retained for historical comparison only. It uses heuristic XML value inference and is not the production encoder/decoder. Do not use it to rewrite original model resources or to interpret UNKNOWN values.

Use the format-specific workers under `../../includes/` for current editor operations:

- `../../includes/model_worker.py` for `.model` PackedSection resources.
- `../../includes/visual_processed_worker.py` for `.visual_processed` resources.
- `../../includes/primitives_processed_worker.py` for `.primitives_processed` resources.
- `../../includes/packed_section_worker.py` for the generic PackedSection/XML worker.

The production workers preserve unknown values and keep source files unchanged unless a separate output path is explicitly requested.
