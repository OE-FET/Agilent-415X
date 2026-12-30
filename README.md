# Historical standalone Agilent 415X frontends

This archival branch preserves original recovered standalone `Frontend.vi` files controlling the Agilent 4155C/415X semiconductor parameter analyzer through group-developed LabVIEW helper VIs. These are distinct binaries, not replacements for the maintained frontends on [master](https://github.com/OE-FET/Agilent-415X/tree/master).

## Source snapshots

Original paths are relative to the recovered `Agilent 415X (sort)` Drive folder. The sequence follows observed file modification timestamps (UTC); these are not verified historical development dates or Git author dates. Exact authorship, original development sequence, and functional equivalence are not established. Each import stores the original binary under the unchanged name `Frontend.vi`; only the most recently imported binary occupies this branch's working tree. 

| Source modified (UTC) | Original relative path | LabVIEW writer | Bytes | Import commit |
| --- | --- | --- | ---: | --- |
| 2015-03-18T07:46:21.383Z | `Cryo Rig/SPA labview Programmes/Frontend.vi` | 2013 SP1 | 76800 | [0c8a87a](https://github.com/OE-FET/Agilent-415X/tree/0c8a87a8f53f8ddd4768e75b172a30604a9c47a6) |
| 2017-05-18T08:52:32.000Z | `Low-Noise Rig/ms2343vis/Current version/Frontend.vi` | 2013 SP1 | 131528 | This import |

## Observed differences

- **2015-03-18:** Import the 2015 Cryo Rig file as an original standalone snapshot. The dependency records, decoded diagram and panel are present; the default-data resource is only 216 bytes, and the node/subobject identity records found in the later files are absent. Native loading and the reason for these serialization differences are unverified.
- **2017-05-18:** The 2017 Low-Noise file preserves a closely related diagram and panel, with substantially larger default data (15,683 bytes versus 216), additional identity records, and links to SPA program Mar2009.llb instead of the Cryo standalone folder. The source modification date does not demonstrate original development order.

## Dependencies and opening a snapshot

All 14 explicitly identified project-specific helper VI names exist in the relevant historical archives. The saved link records identify the following source directory or LLB names, and the corresponding candidate dependency snapshots are already preserved within this repository. The exact linked binary versions cannot be determined from names alone.

| Source snapshot | Saved dependency path components | Candidate archive(s) containing all 14 names |
| --- | --- | --- |
| 2015-03-18 | `SPA 4155C Programs` | [Cryo standalone programmes](https://github.com/OE-FET/Agilent-415X/tree/bfafec44151f566de23053b00d5324e1f56abb16) |
| 2017-05-18 | `SPA labview Programmes / SPA program Mar2009.llb` | [Cryo Programmes Mar2009 library](https://github.com/OE-FET/Agilent-415X/tree/87f5307b7459dfe44eb03e496d9b07b38d12b205) |

The detected helper names are:

- `4155C Config Chart Colours.vi`
- `4155C Config Sampling Measurements.vi`
- `4155C Filename.vi`
- `4155C Generate Logfile.vi`
- `4155C Get Filename.vi`
- `4155C Initialise.vi`
- `4155C Make Big 2d array.vi`
- `4155C Output.vi`
- `4155C QSCV.vi`
- `4155C Shutdown.vi`
- `4155C Split array.vi`
- `4155C Take Sample.vi`
- `4155C Transfer.vi`
- `4155C Write array to file.vi`

A standard LabVIEW compatibility VI, `compatOverwrite.vi`, is also referenced. These are historical application binaries, not standalone executables. Use a licensed compatible LabVIEW development environment, NI-VISA and the appropriate Agilent hardware. Retrieve the candidate historical helper snapshot in an isolated working copy before opening a recovered frontend, resolve any missing links and check instrument configuration and safe operating limits. The historical driver archives and current maintained project remain separate, and their existing copies are not duplicated on this archival branch. Exact dependency relinking, native LabVIEW loading, execution and hardware operation have not been tested.

## Verification

`SHA256SUMS` verifies the original `Frontend.vi` in the current checkout. Each earlier source binary is preserved in its own import commit; use the corresponding manifest in that commit. The original bytes are not modified or resaved. Binary resource inspection and comparison of archive trees do not establish a runnable instrument system.
