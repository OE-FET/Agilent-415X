# Historical Agilent 415X SPA library — snapshot C

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev2 Mar07.llb`

**Source locations (relative to the former Drive collection):**
- `New SPA program rev2 Mar07.llb`

**Original LLB SHA-256:** `3ec17e42acaa2cf2f3b89056963f79080dc743997dedd05f0b3462f36de781f3`

**Archive members:** 56 (all original filenames and bytes preserved).

Root rev2 snapshot predominantly saved with LabVIEW 16; three named Ian/Kee frontends present relative to M. Retain each original member.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
