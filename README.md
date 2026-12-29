# Historical Agilent 415X SPA library — snapshot B

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Mar2009.llb`

**Source locations (relative to the former Drive collection):**
- `SPA program Mar2009.llb`

**Original LLB SHA-256:** `cf20775f5f798b3e9b3549a1f108cd0ef97a743f09e9945152b6ccabf397a45c`

**Archive members:** 68 (all original filenames and bytes preserved).

Root March 2009 snapshot predominantly LabVIEW 16: 16 identical members relative to O, 52 different writers; all 52 preserve diagram object identities and signal records; 18 have identical decoded block diagrams and front panels.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
