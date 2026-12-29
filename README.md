# Historical Agilent 415X SPA library — snapshot D

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `New SPA program rev2 Mar07 Mod Feb14-illig.llb`

**Source locations (relative to the former Drive collection):**
- `New SPA program rev2 Mar07 Mod Feb14-illig.llb`
- `Low-Noise Rig/ms2343vis/Current version/labview/New SPA program rev2 Mar07 Mod Feb14-illig.llb`

**Original LLB SHA-256:** `ffaf4f178adb37b9568b143e28268f89060c11d484b1c3a98e1e092973ba4cdb`

**Archive members:** 53 (all original filenames and bytes preserved).

Steffen Illig-labelled derivative of M: 52 of 53 members identical; only Frontend.vi differs (same LabVIEW 7.1 writer, diagram/panel/default data changes; precise behavior unverified).

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
