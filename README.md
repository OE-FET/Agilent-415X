# Historical Agilent 415X SPA library — snapshot O

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Mar2009.llb`

**Source locations (relative to the former Drive collection):**
- `Cryo Rig/SPA labview Programmes/SPA program Mar2009.llb`

**Original LLB SHA-256:** `71dc8b843653a67684b73ad4ed042de6582b5f32a27159df13da5b7c6b09ead8`

**Archive members:** 68 (all original filenames and bytes preserved).

Cryo Rig Programmes snapshot: 63 identical members relative to N; five changed binaries retain diagram structures after accounting for layout differences.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
