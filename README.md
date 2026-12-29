# Historical Agilent 415X SPA library — snapshot N

This is an archival checkout, not the maintained LabVIEW 2019 SP1 project on `master`. The Git parent/order records the archival import, not verified original development chronology or authorship.

**Original library:** `SPA program Mar2009.llb`

**Source locations (relative to the former Drive collection):**
- `Cryo Rig/SPA program Mar2009.llb`

**Original LLB SHA-256:** `0dd2969affbfa4620b5d1801aad45598a47df3e52c92ffd60aedd364933d4be9`

**Archive members:** 68 (all original filenames and bytes preserved).

Cryo Rig snapshot: 65 identical members relative to Q, two non-identical shared members and added Text control2.vi. This filename is not proven equivalent to Text control_2.vi.

## Exact restoration

The extracted VIs and controls are the source files. `llb-layout.json` retains the original member inventory, byte hashes, storage offsets, compression metadata and compressed container-only bytes; it does not retain duplicate VI payloads. To recreate the original LLB, run with Python 3:

```sh
python restore_llb.py restored.llb
````

The helper verifies every member and refuses to overwrite an existing output; the resulting LLB must match the original SHA-256. Restoration was tested against the downloaded original. Standalone VI dependency relinking, actual LabVIEW loading, functional VI Compare and instrument testing have not been performed. Do not treat suspected save-version/layout-only differences as proven functional equivalence.
