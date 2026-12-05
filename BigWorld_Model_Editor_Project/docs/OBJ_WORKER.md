# Wavefront OBJ Worker

`includes/obj_worker.py` owns Wavefront OBJ file parsing and writing. The GUI does not parse OBJ text or write OBJ/MTL files directly; it exchanges a typed JSON scene document with this worker through `worker_dispatcher.py` and `TaskOrchestrator`.

## Supported operations

The worker can be called directly or through the normal task dispatcher.

| Operation | Input | Output |
|---|---|---|
| `decode` / `import` | `.obj` | Typed `.json` scene document |
| `encode` / `export` | Typed `.json` scene document | `.obj` and optional `.mtl` |
| `check` / `validate` | `.obj` or typed JSON | Validation report |
| `analyze` | `.obj` or typed JSON | Geometry/material statistics |
| `roundtrip` | `.obj` | Re-exported OBJ and semantic comparison |

Example:

```text
python includes/obj_worker.py decode samples/example.obj samples/example.obj.json
python includes/obj_worker.py analyze samples/example.obj
python includes/obj_worker.py roundtrip samples/example.obj samples/example.roundtrip.obj
python includes/obj_worker.py encode samples/example.obj.json samples/exported.obj
```

## Supported polygon-mesh data

- Vertex positions (`v`), texture coordinates (`vt`) and vertex normals (`vn`).
- Triangle faces and polygon faces; polygons are triangulated using ear clipping.
- Positive and negative OBJ indices.
- Face corner forms `v`, `v/vt`, `v//vn` and `v/vt/vn`.
- Object names, groups, smoothing groups and material assignments.
- MTL `Ka`, `Kd`, `Ks`, `Ns`, `d`, `Tr` and `map_Kd`.
- Relative MTL texture references. Existing diffuse texture files are copied to an export-side `textures` folder and the generated MTL is updated.

Unsupported or non-polygon OBJ directives are retained in the typed JSON as `unsupported_records`, reported as warnings, and written back as raw records during export. They are not interpreted as editable geometry.

## Typed interchange format

The JSON document uses `format: "BigWorldOBJScene"` and `resource_extension: ".obj"`. It stores vertices, UVs, normals, triangle faces, per-corner UV/normal indices, per-face material/group/smoothing assignments, material properties, warnings and unsupported source records.

The document is deliberately independent of the GUI `Mesh` class. This keeps parsing/writing isolated in the worker and allows future command-line tools and tests to use the same implementation.

## Safety and limits

- Input is validated before scene data is accepted or written.
- Limits currently cap vertices at 250,000, triangles at 500,000, and face corners at 4,096.
- Non-finite coordinates and out-of-range indices are rejected.
- OBJ input is never overwritten by `decode` or `roundtrip`.
- The worker has no GUI, viewport, or logging responsibilities. It returns a structured result; the editor owns user-facing messages and logs.
- OBJ does not carry BigWorld-specific skeleton, animation, node hierarchy, or resource metadata. Such information remains outside the OBJ interchange document.
