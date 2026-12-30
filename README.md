# Agilent-415X
A LabVIEW based driver for Agilent 415X series Semiconductor Parameter Analyzers. Created with LabVIEW 2019 SP1.

- The "Driver" folder contains the official NI VI files, and their modified versions. The "Custom" folder contains the custom VI files written by the OE-FET group, which are organized in sub-folders based on their category and application.

- The "Microfluidics" folder contains VIs which combine Agilent 4155/4156 SPAs with SPM pump with the SPM OEM syringe pump from [Advanced Microfluidics](https://amf.ch/). The scripts intended to be run with the custom *pump-specific* VI are in the [SPM Pump Scripts](https://github.com/OE-FET/SPM-Pump-Scripts/) repository.

## Historical SPA libraries

The [historical-versions](https://github.com/OE-FET/Agilent-415X/tree/historical-versions) branch preserves 17 distinct legacy LabVIEW library (LLB) snapshots from the group's laboratory computers; [historical-illig](https://github.com/OE-FET/Agilent-415X/tree/historical-illig) preserves Steffen Illig's single-`Frontend.vi` modification separately. The existing LabVIEW 2019 SP1 project on `master` remains the maintained reference. The original code was developed by members of the OE-FET group; legacy filenames also identify Ian and Kee's four-point probe frontends. Exact individual authorship and original commit dates are not established.

Each archive commit contains the original individual VIs and controls at stable filenames. Identical files share Git blobs: 1,082 member occurrences (1,072 VIs and 10 controls) across 18 distinct LLBs are represented by 508 distinct original binaries (502 VI binaries and six control binaries). The snapshot order is an archival reconstruction based on shared code and stored LabVIEW writer versions, not a verified development chronology.

The original LLB can also be restored byte-for-byte from each checkout: `python restore_llb.py restored.llb`. The compact `llb-layout.json` preserves original source aliases, per-member SHA-256 hashes, layout and container-only bytes without retaining duplicate VI payloads. Every restored archive was compared byte-for-byte with its original and every archived Git tree was verified against the member manifest. The layout preserves the original container and metadata; standalone VI dependency relinking, LabVIEW runtime behavior and hardware testing have not been verified.

| Snapshot | Members | Archived commit |
| --- | ---: | --- |
| New SPA program-2 | 49 | [ef75a12](https://github.com/OE-FET/Agilent-415X/tree/ef75a12c64fc821b1c4e4915c7629c48820e2766) |
| New SPA program | 51 | [6d2100a](https://github.com/OE-FET/Agilent-415X/tree/6d2100a6ff366fe946091a9998e3d5ba8fe14197) |
| New SPA program rev Mar07 | 50 | [ba965d6](https://github.com/OE-FET/Agilent-415X/tree/ba965d654ccf30db8d7556fdb734385606d37fa8) |
| New SPA program rev2 Mar07 (New Folder) | 53 | [14beca0](https://github.com/OE-FET/Agilent-415X/tree/14beca0e1f61d5e17522f5bbcb83056b85ef444d) |
| New SPA program rev2 Mar07 Mod Feb14-illig | 53 | [596627c](https://github.com/OE-FET/Agilent-415X/tree/596627ca6bca50e8670e03f0ba8e65e91048df05) |
| New SPA program rev2 Mar07 (Testing / Low-Noise) | 53 | [b173484](https://github.com/OE-FET/Agilent-415X/tree/b1734844b4b765294b00216edf717636455e062d) |
| New SPA program rev2 Mar07 (Low-Noise, New Folder) | 53 | [d6f7c97](https://github.com/OE-FET/Agilent-415X/tree/d6f7c9702b09132d197a81654f1734316fca538a) |
| New SPA program rev2 Mar07 (root) | 56 | [f4b33c2](https://github.com/OE-FET/Agilent-415X/tree/f4b33c21fa8f4848b4c5c628f7e6fb9ae30ab211) |
| SPA program Feb2008 | 60 | [891acf3](https://github.com/OE-FET/Agilent-415X/tree/891acf3256e5defa5d70bcc210c5f72e915b6aa0) |
| SPA program Mar2009 (original 7.1) | 66 | [e86b8ea](https://github.com/OE-FET/Agilent-415X/tree/e86b8eadc76495a6b8730f32ff60bbc082ae7a95) |
| SPA program Apr2011 | 67 | [803a4b7](https://github.com/OE-FET/Agilent-415X/tree/803a4b708537daa4dcb6a78a8186cf38a6bbb154) |
| SPA program May2012 | 66 | [c621268](https://github.com/OE-FET/Agilent-415X/tree/c6212680f34ccb37643dbc179096a8f39152858d) |
| SPA program Mar2009 (Low-Noise) | 67 | [c8f4700](https://github.com/OE-FET/Agilent-415X/tree/c8f4700b4247ad1b1207675bb4e1a513c24f3415) |
| SPA program Mar2009 (conductivity) | 66 | [7230a06](https://github.com/OE-FET/Agilent-415X/tree/7230a0684ea48285549220fd19f748a96982a7d6) |
| SPA program Mar2009 (Cryo) | 68 | [97bd113](https://github.com/OE-FET/Agilent-415X/tree/97bd11377643c0af7078abdc8dca2ade9ec1e465) |
| SPA program Mar2009 (Testing) | 68 | [ae131c0](https://github.com/OE-FET/Agilent-415X/tree/ae131c01c8f811640e1156736d3b60b94a16d57d) |
| SPA program Mar2009 (Cryo Programmes) | 68 | [87f5307](https://github.com/OE-FET/Agilent-415X/tree/87f5307b7459dfe44eb03e496d9b07b38d12b205) |
| SPA program Mar2009 (root, LabVIEW 16) | 68 | [8bdff36](https://github.com/OE-FET/Agilent-415X/tree/8bdff36b0d0a5fa2e36394ca3f228e5398be8886) |

The March 2007 rev2 family introduced additional display configuration and specialized frontends. The March 2009 family expanded current/voltage/pulsed stress and sampling functionality. Several LabVIEW 10, 13 and 16 copies appear to be upgrades or rig-specific resaves; matching diagram structures do not prove identical functionality or default instrument settings. Distinct binaries and configurations were therefore preserved rather than discarded.

## Earlier instrument and current-versus-time libraries

The [historical-legacy-drivers](https://github.com/OE-FET/Agilent-415X/tree/historical-legacy-drivers) branch preserves the original HP 4145B SPA library (13 VIs), the current-versus-time SPA driver library (17 VIs), and the original pulsed bias stress instructions. Both libraries were restored byte-for-byte from the extracted VI collections and their compact layout records. They are independent archival collections, not replacements for the maintained 415X project. Their original copies were also identified in older history of the [HP 4192A LF Impedance Analyzer repository](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer).

## Historical standalone SPA 4155C programs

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
