# Historical Agilent 415X SPA library — snapshot G

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program May2012.llb`

**Source locations (relative to the former Drive collection):**
- `SPA program May2012.llb`

**Original LLB SHA-256:** `5519d055f4ac7405f997d24d6f1fea517554ccaa74d56729d9401137d7b629af`

**Archive members:** 66 (all original filenames and bytes preserved).

May 2012-labelled LabVIEW 10 snapshot: same member inventory as I, 29 identical and 37 different writer versions. Not necessarily a direct descendant of H.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
