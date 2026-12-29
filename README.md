# Historical Agilent 415X SPA library — snapshot H

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Apr2011.llb`

**Source locations (relative to the former Drive collection):**
- `SPA program Apr2011.llb`

**Original LLB SHA-256:** `85d00aeb54ab90e9990106281f1f0b05cc195919f0367644fc01edaeaee36533`

**Archive members:** 67 (all original filenames and bytes preserved).

April 2011-labelled LabVIEW 10 snapshot; compared with I, 12 identical members, 54 different writer versions, and Text control_2.vi added.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
