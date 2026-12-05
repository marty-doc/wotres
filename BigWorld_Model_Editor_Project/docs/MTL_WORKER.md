# Wavefront MTL Worker

`includes/mtl_worker.py` is the independent reader/writer for Wavefront Material Template Library files. It is deliberately separate from the OBJ worker and has no GUI or logging responsibilities.

## Operations

- `decode`: read `.mtl` into typed `BigWorldMTLLibrary` JSON.
- `encode`: write a new `.mtl` from typed JSON.
- `check` / `validate`: validate supported property structures.
- `analyze`: report material and preserved-record counts.
- `roundtrip`: write a separate MTL and compare supported material data.

The worker supports common material properties: `Ka`, `Kd`, `Ks`, `Ke`, `Tf`, `Ns`, `Ni`, `d`, `Tr`, `illum`, and common texture map directives including `map_Kd`, `map_Ks`, `map_Bump`, `bump`, `norm`, `disp`, and `refl`. Map options and path tokens are retained without trying to reinterpret vendor-specific option syntax.

Unknown directives are stored as unsupported records and written back as raw lines. They are not assigned guessed semantics. The worker accepts both MTL and its own typed JSON as input through the dispatcher.

Example:

```text
python includes/mtl_worker.py decode samples/materials.mtl samples/materials.mtl.json
python includes/mtl_worker.py analyze samples/materials.mtl
python includes/mtl_worker.py roundtrip samples/materials.mtl samples/materials.copy.mtl
python includes/mtl_worker.py encode samples/materials.mtl.json samples/exported.mtl
```

MTL is a companion resource to OBJ; it does not contain geometry. Texture files referenced by maps remain external dependencies. The worker records map references but does not convert texture formats or claim that every viewer supports DDS.
