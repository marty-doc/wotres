# DDS Worker

Path: `includes/dds_worker.py`

The DDS worker is a standalone, standard-library-only parser and validator for
DirectDraw Surface (`.dds`) resource containers. It is compatible with Python
2.7 and Python 3.x and has no GUI, graphics API, or third-party codec dependency.

## Supported operations

- `analyze`: parse and report the DDS header.
- `check` / `validate`: validate the signature, header sizes, dimensions, and
  optional DX10 header bounds.
- `decode`: write a typed `BigWorldDDSResource` JSON document.
- `encode`: restore the original DDS bytes from that typed JSON document.
- `roundtrip`: write a separate DDS file and verify byte-identical preservation.

## Preservation model

The JSON document contains parsed header metadata and the complete original file
in `original_data_base64`, plus a SHA-256 integrity value. This intentionally
preserves pixel payloads, padding, unknown FourCC values, vendor-specific data,
and bytes the worker does not interpret.

The worker currently does **not** decompress, convert, edit, or recompress pixel
formats. DX10 header fields are reported, but DXGI pixel data remains opaque.
This avoids guessing format semantics and allows lossless inspection and
round-trip tests.

## CLI

```text
python dds_worker.py analyze texture.dds
python dds_worker.py check texture.dds
python dds_worker.py decode texture.dds texture.dds.json
python dds_worker.py encode texture.dds.json texture.copy.dds
python dds_worker.py roundtrip texture.dds texture.roundtrip.dds
```

The subprocess interface accepts one JSON request on stdin with `--stdio`,
matching `worker_dispatcher.py`.
