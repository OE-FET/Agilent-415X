# Historical Agilent 415X SPA library — snapshot M

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev2 Mar07.llb`

**Source locations (relative to the former Drive collection):**
- `New Folder/New SPA program rev2 Mar07.llb`

**Original LLB SHA-256:** `822585154872d5069244889a651444a7f81ddd7785f30cd8e9904ff6be41a22a`

**Archive members:** 53 (all original filenames and bytes preserved).

March 2007 rev2: new display configuration and 300 nm frontends relative to E; output and transfer VIs reference the added display VI.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
