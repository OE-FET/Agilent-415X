# Historical Agilent 415X SPA library — snapshot L

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev2 Mar07.llb`

**Source locations (relative to the former Drive collection):**
- `Testing Rig/New SPA program rev2 Mar07.llb`
- `Low-Noise Rig/ms2343vis/Current version/labview/New SPA program rev2 Mar07.llb`

**Original LLB SHA-256:** `0f2d5199f737811c581a15018ab2a51857a2d2e140793450ca188ed596152679`

**Archive members:** 53 (all original filenames and bytes preserved).

LabVIEW 13 copy of rev2: 17 members identical to M and 36 written by a different LabVIEW version; same inventory.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
