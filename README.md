# Historical Agilent 415X SPA library — snapshot F

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev Mar07.llb`

**Source locations (relative to the former Drive collection):**
- `New SPA program rev Mar07.llb`
- `Low-Noise Rig/ms2343vis/Current version/labview/New SPA program rev Mar07.llb`

**Original LLB SHA-256:** `d2026694c90864e1cdb2dcc4aa6b7940c992ea14cbfbf0e660b401b720f65261`

**Archive members:** 50 (all original filenames and bytes preserved).

March 2007 revision: 11 same-writer binaries differ from E, including eight FPP-related VIs; one member omitted. Functional equivalence not established.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
