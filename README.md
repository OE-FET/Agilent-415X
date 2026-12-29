# Historical Agilent 415X SPA library — snapshot A

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Feb2008.llb`

**Source locations (relative to the former Drive collection):**
- `SPA program Feb2008.llb`

**Original LLB SHA-256:** `61402e2d05a6f1c7e35f9b390310a918917d26253f9284687d07f8db1cc7ef02`

**Archive members:** 60 (all original filenames and bytes preserved).

February 2008-labelled feature set, subsequently resaved in LabVIEW 10 and 16. Comparison with C shows different member inventories, not a proven direct parent.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
