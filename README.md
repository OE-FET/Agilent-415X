# Historical Agilent 415X SPA library — snapshot E

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program.llb`

**Source locations (relative to the former Drive collection):**
- `New SPA program.llb`
- `Low-Noise Rig/ms2343vis/Current version/labview/New SPA program.llb`

**Original LLB SHA-256:** `4fe727f4ca854fa8e8bca5941c172e98920eb73a77f868a6a6ef1f8bae42b9fa`

**Archive members:** 51 (all original filenames and bytes preserved).

New SPA program: 45 members unchanged relative to J; two members added, four same-writer binaries differ.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
