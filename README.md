# Historical Agilent 415X SPA library — snapshot P

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Mar2009.llb`

**Source locations (relative to the former Drive collection):**
- `Cryo Rig/conductivityvi/SPA program Mar2009.llb`
- `Low-Noise Rig/ms2343vis/conductivityvi/SPA program Mar2009.llb`

**Original LLB SHA-256:** `33f90a11aa9f95d1af2ad20d46dcf762643dccc322b713b49e67fa10b178986f`

**Archive members:** 66 (all original filenames and bytes preserved).

Conductivity variant: 33 identical members relative to Q, 32 newer-format changed diagrams retain object identities and signal records; one Kee frontend absent. Preserve default-data differences.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
