# Historical Agilent 415X SPA library — snapshot R

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev2 Mar07.llb`

**Source locations (relative to the former Drive collection):**
- `Low-Noise Rig/ms2343vis/Current version/labview/New Folder/New SPA program rev2 Mar07.llb`

**Original LLB SHA-256:** `1fb347849f6093262d353b99e5f2ab49408bacf49c5e7b8317e0654aaf5eb902`

**Archive members:** 53 (all original filenames and bytes preserved).

LabVIEW 13.0.1 copy of rev2: 17 of 53 members identical to L; 35 directly comparable diagram structures retain object identities and signal records. One old-format member is unresolved.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
