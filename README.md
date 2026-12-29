# Historical Agilent 415X SPA library — snapshot I

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Mar2009.llb`

**Source locations (relative to the former Drive collection):**
- `SPA program Mar2009 (2).llb`
- `New Folder/SPA program Mar2009.llb`
- `Low-Noise Rig/ms2343vis/Current version/labview/New Folder/SPA program Mar2009.llb`

**Original LLB SHA-256:** `9c206cb976b2a9e229d22b6b5cf545ef3691711d608b1441005082dd4a2bd9fa`

**Archive members:** 66 (all original filenames and bytes preserved).

March 2009 original LabVIEW 7.1 family: stress and current sampling features, 15 additional files and two omitted relative to M; Text control.vi references these routines.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
