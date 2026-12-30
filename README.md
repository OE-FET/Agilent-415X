# Historical standalone Agilent 415X frontends

This archival branch preserves original recovered standalone `Frontend.vi` files controlling the Agilent 4155C/415X semiconductor parameter analyzer through group-developed LabVIEW helper VIs. These are distinct binaries, not replacements for the maintained frontends on [master](https://github.com/OE-FET/Agilent-415X/tree/master).

## Source snapshots

Original paths are relative to the recovered `Agilent 415X (sort)` Drive folder. The sequence follows observed file modification timestamps (UTC); these are not verified historical development dates or Git author dates. Exact authorship, original development sequence, and functional equivalence are not established. Each import stores the original binary under the unchanged name `Frontend.vi`; only the most recently imported binary occupies this branch's working tree. 

| Source modified (UTC) | Original relative path | LabVIEW writer | Bytes | Import commit |
| --- | --- | --- | ---: | --- |
| 2015-03-18T07:46:21.383Z | `Cryo Rig/SPA labview Programmes/Frontend.vi` | 2013 SP1 | 76800 | [0c8a87a](https://github.com/OE-FET/Agilent-415X/tree/0c8a87a8f53f8ddd4768e75b172a30604a9c47a6) |
| 2017-05-18T08:52:32.000Z | `Low-Noise Rig/ms2343vis/Current version/Frontend.vi` | 2013 SP1 | 131528 | [3ce5d2b](https://github.com/OE-FET/Agilent-415X/tree/3ce5d2bb5d05a89c9054506f41425d14940d0250) |
| 2018-06-20T09:21:48.842Z | `Frontend.vi` | 2013 | 130884 | This import |

## Observed differences

- **2015-03-18:** Import the 2015 Cryo Rig file as an original standalone snapshot. The dependency records, decoded diagram and panel are present; the default-data resource is only 216 bytes, and the node/subobject identity records found in the later files are absent. Native loading and the reason for these serialization differences are unverified.
- **2017-05-18:** The 2017 Low-Noise file preserves a closely related diagram and panel, with substantially larger default data (15,683 bytes versus 216), additional identity records, and links to SPA program Mar2009.llb instead of the Cryo standalone folder. The source modification date does not demonstrate original development order.
- **2018-06-20:** The 2018 root copy shares NUID, SUID, BNID and connector-panel records with the 2017 Low-Noise copy. Printable diagram strings match, but decoded diagram, panel, defaults and dependency-link records differ. The root copy's panel contains Drain voltage /V where the Low-Noise copy contains Gate voltage /V; references point to New SPA program rev2 Mar07.llb. The writer version changes from 2013 SP1 to 2013; functional equivalence and the origin of serialized changes are not established.

The 2017 and 2018 decoded block diagrams contain 140,650 and 140,646 bytes and their front panels 151,375 and 151,325 bytes, respectively. Approximately 99% of sampled 32-byte diagram windows (stride 64 bytes) from either file occur somewhere in the other; this is a byte-level containment measure rather than a semantic LabVIEW comparison. Both default-data sections contain 15,683 bytes but are not identical. The 2015 copy has 139,037 diagram bytes and 147,276 panel bytes, with about 90% of sampled diagram windows occurring in either later copy. This supports a closely related development lineage but does not establish whether the differences represent actual functional changes, configuration changes or resaves.

## Dependencies and opening a snapshot

All 14 explicitly identified project-specific helper VI names exist in the relevant historical archives. The saved link records identify the following source directory or LLB names, and the corresponding candidate dependency snapshots are already preserved within this repository. The exact linked binary versions cannot be determined from names alone.

The [historical-spa-4155c-programs](https://github.com/OE-FET/Agilent-415X/tree/historical-spa-4155c-programs) branch preserves four original standalone VI directories from the group's cryogenic and low-noise setups. All 290 original file occurrences represent 139 distinct VI binaries: seven were already present in the earlier LLB snapshots. Each import commit preserves original filenames and bytes and includes a SHA-256 inventory; all four Git trees were checked against the Drive inventories.

| Original snapshot | VIs | Archive commit |
| --- | ---: | --- |
| Cryo standalone SPA 4155C Programs | 71 | [600a126](https://github.com/OE-FET/Agilent-415X/tree/600a1261bc681f1e4ac2953ebda3443eaf31ccad) |
| Cryo conductivity SPA 4155C Programs | 73 | [3fe8199](https://github.com/OE-FET/Agilent-415X/tree/3fe8199e8629ac9c322b1b7d75848636f4f8ed53) |
| Cryo SPA labview Programmes | 73 | [bfafec4](https://github.com/OE-FET/Agilent-415X/tree/bfafec44151f566de23053b00d5324e1f56abb16) |
| Low-Noise conductivity SPA 4155C Programs | 73 | [721cede](https://github.com/OE-FET/Agilent-415X/tree/721cedec3e2dc4418be504d5fb561570064ef2ca) |

The two Cryo conductivity/programmes directories share 70 of 73 VIs byte-for-byte; the three binary differences have identical decoded diagram, front panel and default-data sections and differ in metadata/link records. The Low-Noise directory shares 50 of 73 VIs with Cryo conductivity; the other 23 were written by LabVIEW 16 rather than 13. The standalone Cryo snapshot contains distinct same-writer diagram, panel and default-data changes as well as differences in writer versions and membership. No precise original chronology, authorship, functional equivalence or valid dependency relinking is claimed. Archive commits follow a comparison-oriented import sequence rather than a verified historic development timeline. The maintained project remains on `master`.

## Historical instrument drivers

The [historical-instrument-drivers](https://github.com/OE-FET/Agilent-415X/tree/historical-instrument-drivers) branch initially consolidated nine original source directories (329 file occurrences). The three 65-file hp4156b loose folders and three one-file HP 4155C folders were exact duplicates. The DLL-dependent hp4156b LabVIEW 7.1 and 8.1 collections have since been retired from the branch working tree; their original snapshots remain in Git history. The 8.1 LLB (65 VIs) can still be reconstructed byte-for-byte from the extracted VIs and compact layout record at its import commit.

| Original snapshot | Files / internal VIs | Verified import |
| --- | ---: | --- |
| HP415xA LabVIEW 7.1 | 60 | [b7a6181](https://github.com/OE-FET/Agilent-415X/tree/b7a618115c5ff6a2d400366e30acefa13156f24b) |
| hp4156b LabVIEW 7.1 (retired; Git history only) | 65 | [5dfe60f](https://github.com/OE-FET/Agilent-415X/tree/5dfe60fc38d69e85fa896256561e9e85013d1e27) |
| hp4156b LabVIEW 8.1 LLB (retired; Git history only) | 65 | [3c7e5d4](https://github.com/OE-FET/Agilent-415X/tree/3c7e5d4824832acade5280938b90260ee86f2879) |
| HP 4155C LabVIEW 8.6 | 1 | [275e593](https://github.com/OE-FET/Agilent-415X/tree/275e5935cbfb29379195479fc6f30ce766bf7764) |
| Agilent 415X Series project-style driver | 70 | [2438fbe](https://github.com/OE-FET/Agilent-415X/tree/2438fbecd852855288796a0e160ae17373c0b563) |

The source Agilent 415X Series readme identifies revision 2.0 as based on revision 1.1 of the HP415xA driver. Same-name VI pairs show changes across writer versions, but the archived data does not prove functional equivalence. All original source locations, names (including nonportable LLB names), SHA-256 inventories and the vendor revision documentation are preserved. The original proprietary 32-bit Agilent DLL referenced by both hp4156b versions was never added to the public repository and is being retired along with those obsolete wrappers. The maintained project and other historical driver families remain unchanged. Native LabVIEW load/link, runtime and hardware testing were not performed.

## Historical Riccardo–Deepak simultaneous sweep

The [historical-riccardo-deepak-sweep](https://github.com/OE-FET/Agilent-415X/tree/historical-riccardo-deepak-sweep) branch preserves three distinct LabVIEW 2013 versions of the Riccardo–Deepak simultaneous drain- and gate-voltage sweep. These do not match the maintained saturation-transfer VI and are retained as a separate development line. The final snapshot includes the original 65 supporting files (58 instrument-driver VIs, one project-style driver library, and six Auke SPA 4155C helper VIs) in their original relative directory layout.

| Source modification date | Original VI bytes | Verified archival commit |
| --- | ---: | --- |
| 2015-08-18 | 48,508 | [af7f5c3](https://github.com/OE-FET/Agilent-415X/tree/af7f5c307bd1bc76f674371fb215c1b5a23bfa7c) |
| 2015-08-21 | 48,548 | [352a505](https://github.com/OE-FET/Agilent-415X/tree/352a50520668f316a51e5a9ebd77c02c2b4ead9c) |
| 2015-08-24 | 47,920 | [4c45cf7](https://github.com/OE-FET/Agilent-415X/tree/4c45cf75011ea35d40f4d6417c542887343dd46b) |

The first two recovered copies differ in decoded block diagram and front-panel resources; the second and third share the decoded block diagram and default data but differ in front-panel and dependency-link resources. Source modification dates are used for archival ordering, not claimed as original development or commit dates. All 68 distinct source binaries were verified against their original SHA-256 values and archived Git blob IDs. The earlier sweep versions remain in Git history; the latest and its original dependencies occupy the final archive tree. Native LabVIEW loading, dependency relinking, execution and hardware operation have not been tested.

## Historical thermoelectric measurements

The [historical-thermoelectrics](https://github.com/OE-FET/Agilent-415X/tree/historical-thermoelectrics) branch preserves the recovered earlier thermoelectric measurement VIs. The maintained files remain under [Custom/Thermoelectrics](Custom/Thermoelectrics).

### Saturation transfer

Three LabVIEW 2013 snapshots of `Saturation transfer-v2.vi` share internal identity and connector-panel records with the maintained LabVIEW 2016 VI. The source file modification dates give the archival ordering, not verified original development dates.

| Source modification date | Source rig | Verified archival commit |
| --- | --- | --- |
| 2016-12-06 | Low-Noise | [af0ec4c](https://github.com/OE-FET/Agilent-415X/tree/af0ec4c4826d97eab8e02df2dfa3a5e63fa72d87) |
| 2018-04-19 | Cryo | [fc52e55](https://github.com/OE-FET/Agilent-415X/tree/fc52e554cbb07ac12bbe20565bdd78f6fc551a90) |
| 2019-02-14 | Cryo (SPA labview Programmes) | [6d942df](https://github.com/OE-FET/Agilent-415X/tree/6d942df1f26cf16b3455b57dee19eb76dac366c7) |

The 2018 and 2019 copies represent the same measurement implementation, as confirmed by the user; the decoded default-data resource differs only in seven bytes encoding an initialization value that changed from 0.001 to 0.01. Other serialized resource differences do not establish changed measurement logic. The 2016 snapshot has additional resource differences whose precise functional significance is unverified. All three binaries are byte-verified in Git history under a stable filename; only the latest historical snapshot is present in the archival working tree. LabVIEW loading, dependency resolution and hardware execution have not been tested.

## Historical standalone frontends

The [historical-frontends](https://github.com/OE-FET/Agilent-415X/tree/historical-frontends) branch preserves three recovered standalone `Frontend.vi` binaries distinct from those already archived and from the maintained frontends on `master`. Each replaces the same filename in source modification-date order, with all original bytes retained and verified in Git history.

| Source modified (UTC) | Original source | LabVIEW writer | Verified import |
| --- | --- | --- | --- |
| 2015-03-18 | Cryo Rig/SPA labview Programmes | 2013 SP1 | [0c8a87a](https://github.com/OE-FET/Agilent-415X/tree/0c8a87a8f53f8ddd4768e75b172a30604a9c47a6) |
| 2017-05-18 | Low-Noise Rig/ms2343vis/Current version | 2013 SP1 | [3ce5d2b](https://github.com/OE-FET/Agilent-415X/tree/3ce5d2bb5d05a89c9054506f41425d14940d0250) |
| 2018-06-20 | Root of Agilent 415X (sort) | 2013 | [7dc76cf](https://github.com/OE-FET/Agilent-415X/tree/7dc76cfdb28b83205176633e11ae21694b128c4d) |

The 2017 and 2018 files share internal node and connector-panel identity records and identical printable diagram strings, but differ in serialized diagram, panel, defaults, graph axis labels and dependency links. The 2015 file is closely related, with fewer identity records and a much smaller default-data section. The snapshots' exact development order and functional equivalence remain unverified. All 14 identified project-specific helper VI names exist in candidate historical archives documented in the branch README; native LabVIEW loading, relinking and hardware operation have not been tested. No maintained VI was changed.
