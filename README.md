# Riccardo–Deepak simultaneous drain- and gate-voltage sweep

Historical LabVIEW application for an Agilent 415X-series semiconductor parameter analyzer (SPA). The filename identifies the Riccardo–Deepak simultaneous drain-voltage (Vd) and gate-voltage (Vg) sweep; the precise individual authorship is not independently established. The maintained project is on the [master branch](https://github.com/OE-FET/Agilent-415X/tree/master).

## Snapshot: 2015-08-24

Original path relative to Google Drive's `Agilent 415X (sort)` collection:

`Cryo Rig/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep Folder/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi`

The original VI bytes are preserved under the stable filename `Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi`. The recorded source modification date is used for archival ordering; neither original development chronology nor historical Git commit dates are asserted. All three copies report LabVIEW 2013 writer metadata. Compared with the 2015-08-21 snapshot, the decoded block diagram and default data match, while the front panel, dependency-link records and other resources differ. The recovered supporting-file tree from this copy is included without relinking.

## Original dependency snapshot

The final recovered sweep folder contains 65 supporting files, byte-distinct from the maintained repository and the reviewed archival snapshots:

- `SPA labview Programmes/`: 58 VIs and one `.lvlib` project-style Agilent 415X instrument-driver library. Of 58 same-name comparisons to the maintained driver, 27 decoded block diagrams and 25 front panels match; no decoded default-data sections match. Writer versions differ, so functional equivalence is not established.
- `Desktop/Auke/SPA 4155C Programs/`: six LabVIEW 2013 helper VIs. Their decoded block-diagram, front-panel and default-data resources match corresponding archived Cryo standalone helper VIs, but the exact binaries differ.

These paths are retained relative to the original `Cryo Rig/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep Folder`. Internal VI references have not been edited. Earlier sweep copies reference the original SPA program LLB and other libraries, while the final copy includes references to the recovered Desktop/Auke path. This is an archival snapshot, not a guaranteed self-contained or runnable project. Vendor driver redistribution terms have not been independently established.

## Recovered sweep versions

- 2015-08-18: `Cryo Rig/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi` — SHA-256 `1b770d1d7c3afe4524d2678c8cb0cf0e047ec1c1e3bf73718d091e11a0943d11`
- 2015-08-21: `Cryo Rig/SPA labview Programmes/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi` — SHA-256 `6b717479bb8f6504e99a9faafcc917399d158130891d4bb9e4bf380653e81e09`
- 2015-08-24: `Cryo Rig/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep Folder/Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi` — SHA-256 `93d7aa51c10ab9ac3156e0b70dfdf58676abceb9741da82594ee84a7d615eef3`

The three sweep copies differ from the maintained saturation-transfer VI and are archived as a separate development line. The earlier sweep binaries remain in the first two archival commits; only the latest occupies the working tree.

## Verification

`SHA256SUMS` identifies the original source bytes in this snapshot. All recovered file contents were hashed against the Drive inventory and their Git blob IDs verified before archiving. Serialized resource comparison is not equivalent to native LabVIEW VI Compare; native load/link, execution and hardware behavior were not tested.
