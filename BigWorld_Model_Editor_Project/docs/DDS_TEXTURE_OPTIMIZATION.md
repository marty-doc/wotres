# DDS Texture Optimization

The texture pipeline is split into two modules:

- `includes/dds_worker.py` reads and validates DDS containers and preserves
  unknown/original bytes losslessly.
- `includes/dds_texture_processor.py` plans image optimization and invokes
  Microsoft's DirectXTex `texconv.exe` for actual pixel conversion.

The optimizer never writes to the source path. It also refuses to overwrite an
existing destination. Optimized textures must be written to a separate output
folder.

## External tool

Download/build DirectXTex from the official Microsoft repository:

- https://github.com/microsoft/DirectXTex

Place `texconv.exe` in `BigWorld_Model_Editor_Project/tools/`, or pass an
explicit `texconv_path`, or set the `TEXCONV_PATH` environment variable.
The executable is deliberately not bundled in this repository.

The optimizer requests legacy DDS output with `-dx9`, a complete mip chain
with `-m 0`, Power-of-Two dimensions with `-pow2`, and overwrites only its
own temporary output with `-y`. The result is parsed and validated before it
is moved to the requested destination. Output dimensions are checked to ensure
the optimizer did not upscale the source or exceed the profile limit.

## Profiles

Maximum longest dimension; smaller source textures are never upscaled.

| Role | Small | Medium | Large |
|---|---:|---:|---:|
| `_AM` | 512 | 1024 | 2048 |
| `_ANM` | 512 | 1024 | 2048 |
| `_GMM` | 256 | 512 | 1024 |
| `_AO` | 256 | 512 | 1024 |

These are starting limits derived from the project's sample inventory and
texture recommendations, not universal engine limits. Validate visual quality
and load time in the target client.

## Safe format policy

- `_AM`: DXT1/BC1 remains BC1; DXT5/BC3 remains BC3 because the header alone
  cannot prove that alpha is unused.
- `_ANM`: retain BC3/DXT5nm by default. The sample archive stores normal data
  in Green and Alpha. Converting it to BC5 requires unpacking/repacking those
  channels; simply changing the FourCC would corrupt the normal map.
- `_GMM`: recommend BC1. Treat it as linear data; do not assign sRGB.
- `_AO`: retain BC3 if the source is BC3; otherwise BC1 is recommended only
  for known BC1 input. Confirm channel usage before changing formats.
- `_ID`, `HangarShadowMap`, and unknown roles: skip automatic conversion and
  preserve the original resource.

BC5 is intentionally not selected automatically. A future explicit BC5 path
must validate the normal-channel layout and the target client's BC5 support.
The current processor blocks DXT5nm-to-BC5 conversion.

## Mipmaps, memory and reports

The optimizer requests a full mip chain. Mipmaps increase total texture storage
by roughly one third for a full 2D chain, but normally reduce texture sampling
bandwidth and aliasing at distance. The processor reports input/output file
sizes and an estimate of compressed texture storage when the format is known.
The estimate is not a measurement of total GPU residency; driver alignment,
resource duplication, streaming and engine caches are not included.

DDS file size and GPU memory are different metrics. Compression can reduce
disk I/O and storage; lower dimensions and block-compressed formats reduce
texture memory/bandwidth. Measure actual client load time and GPU usage before
choosing a default profile.

## Editor batch workflow

Open the 3D editor, expand the **Texture DDS** section in the left panel, and
choose **Optimize DDS Folder...**. Select a source folder and a separate
output folder, choose Small / Medium / Large, and run **Analyze** first.
The preview lists each texture's detected role, dimensions, source format and
safe handling notes. **Optimize** then processes the analyzed set in a
background thread so the main editor remains responsive.

The output folder mirrors the source folder's relative directory structure.
The source and output trees may not overlap, and existing output files are
never overwritten. Special `_ID`, shadow-map and unknown textures are
reported as skipped. The run creates timestamped JSON and CSV reports with
per-file status, input/output sizes, format, and estimated compressed GPU
storage. A new analysis is required after changing the profile.

## Worker interface

Analysis (no external executable required):

```python
from includes.worker_dispatcher import dispatch
result = dispatch("analyze", "tank_AM.dds", includes_dir="includes",
                  options={"profile": "medium"})
```

Optimization:

```python
result = dispatch("optimize", "source/tank_AM.dds",
                  "optimized/tank_AM.dds", includes_dir="includes",
                  options={"profile": "medium"})
```

Supported profiles: `small`, `medium`, `large`.
The dispatcher routes `optimize` requests for `.dds` files to the texture
processor; ordinary DDS analysis/decode/encode remains routed to
`dds_worker.py`.

## Current limitations

- No automatic alpha-channel image inspection or cutout-vs-smooth-alpha
  classification yet.
- No automatic DXT5nm channel repacking to BC5 yet.
- BC5 must not be enabled for a target client until client compatibility has
  been tested.
- The memory estimate uses declared mip levels and block sizes; it is an
  estimate, not a GPU profiler.
- DirectXTex version, output header and client compatibility must be tested
  against the exact BigWorld/WoT client build.
