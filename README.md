# Historical thermoelectric measurement VIs

This branch archives software collected from the organic electronics group's laboratory computers for thermoelectric characterization with Agilent 415X-series semiconductor parameter analyzers (SPAs). The maintained software remains on [master](https://github.com/OE-FET/Agilent-415X/tree/master/Custom/Thermoelectrics).

## Saturation transfer

The archived `Saturation transfer-v2.vi` is a historical member of the same VI lineage as the [maintained LabVIEW 2016 version](https://github.com/OE-FET/Agilent-415X/blob/master/Custom/Thermoelectrics/Saturation%20transfer-v2.vi), first imported into Git on [2020-12-13](https://github.com/OE-FET/Agilent-415X/commit/7e361e7e330e97d75ebb4cf5f22e5cf74313b048). All recovered Drive snapshots report LabVIEW 2013 writer metadata and share internal VI identity and connector-panel records with the maintained copy. The source file modification dates establish the archival ordering, not verified historical development dates. No original author or commit date is inferred. The existing `v2` filename is kept to match the maintained VI; the source copy suffix `(1)` is recorded below rather than retained as a duplicate file.

### Current archival snapshot: 2019-02-14

The user confirmed this is the same measurement implementation as the 2018 Cryo copy, not a separate code variant. The 6,729-byte decoded default-data resource differs at just seven contiguous bytes (offsets 4600–4606, zero-based); these belong to a big-endian IEEE-754 double at offset 4599, changed from 0.001 to 0.01. The user identified this as an initialization value. Other saved VI resources differ, including panel, diagram and dependency-link records; these are not evidence of a changed measurement algorithm. The identity of the initialized control and its units were not determined.

| Source modification date | Original Google Drive path relative to `Agilent 415X (sort)` | Bytes | SHA-256 |
| --- | --- | ---: | --- |
| 2016-12-06 | `Low-Noise Rig/ms2343vis/Current version/Saturation transfer-v2.vi` | 82706 | `7a7908443d67db23a7fc5874565d3189a401cab12cb92e6c5ac502743dbe1517` |
| 2018-04-19 | `Cryo Rig/Saturation transfer-v2.vi` | 83842 | `bc5e03f50bd2bf37b7ea26ea31eeefcef75949ae17514eb1e5a5278b5070eebe` |
| 2019-02-14 | `Cryo Rig/SPA labview Programmes/Saturation transfer-v2(1).vi` | 82665 | `774e7f8ece107797f537298c73b896303c51d08e28f84d5ef2a5b82fa01fc212` |

## Thermopower

The source collection contains earlier thermopower measurement VIs. According to the original repository consolidator's recollection, laboratory group members identified the thermoelectric files they considered the latest, and those selections were consolidated into the existing project. The maintained [thermoelectric folder](https://github.com/OE-FET/Agilent-415X/tree/master/Custom/Thermoelectrics), including [the heat0V variant](https://github.com/OE-FET/Agilent-415X/blob/master/Custom/Thermoelectrics/Thermopower-v2-SMU1norangespec-heat0V.vi), remains authoritative for the maintained software. Individual historical authorship, the purpose of the range-related modification, and precise development order remain unknown. The recovered binaries are preserved without changing the maintained branch.

The import sequence follows observed source modification times (UTC), not a verified original development chronology. Distinct variants with uncertain lineage remain accessible under their original filenames; the two same-named `Thermopower-v2.vi` files are separated by source collection (`ij255` and `ms2343vis`) rather than assumed to supersede one another. The recovered `- Copy` filename is retained because supersession and functional equivalence are unproven. These are archival binaries, not dependency-relinked runnable projects. LabVIEW writer versions describe serialized format, not the date of development.

| Source modified (UTC) | Original Drive path relative to `Agilent 415X (sort)` | Archive path | LabVIEW writer | Bytes | Import commit |
| --- | --- | --- | --- | ---: | --- |
| 2017-03-08T10:14:41.589Z | `Cryo Rig/SPA labview Programmes/Thermopower-Sampling.vi` | `Thermopower/Thermopower-Sampling.vi` | 2013 SP1 | 86112 | [9922ebe](https://github.com/OE-FET/Agilent-415X/tree/9922ebeb0f0e52b5acee8ac91ed33df46d435c40) |
| 2018-12-02T12:14:30.994Z | `Low-Noise Rig/ij255/Thermopower-v2.vi` | `Thermopower/ij255/Thermopower-v2.vi` | 2013 | 102886 | [4f450b7](https://github.com/OE-FET/Agilent-415X/tree/4f450b761a92309cc614924254451e5bd1d8e2f1) |
| 2019-02-18T18:00:55.351Z | `Low-Noise Rig/ms2343vis/Current version/Thermopower-v2.vi` | `Thermopower/ms2343vis/Thermopower-v2.vi` | 2016 | 133394 | [1aad499](https://github.com/OE-FET/Agilent-415X/tree/1aad4993a61d0db1d78274220bdaf9b46a572bcd) |
| 2019-02-18T18:12:39.481Z | `Low-Noise Rig/ms2343vis/Current version/Thermopower-v2_SMU1noRangespec.vi` | `Thermopower/ms2343vis/Thermopower-v2_SMU1noRangespec.vi` | 2016 | 132570 | [f82dbaf](https://github.com/OE-FET/Agilent-415X/tree/f82dbaf91a2d73ffe6621a8b0b8a716e75461bb5) |
| 2019-02-18T18:26:20.000Z | `Low-Noise Rig/ms2343vis/Current version/Thermopower-v2-SMU1norangespec.vi` | `Thermopower/ms2343vis/Thermopower-v2-SMU1norangespec.vi` | 2013 | 129742 | [b0cb246](https://github.com/OE-FET/Agilent-415X/tree/b0cb246aef8d38bc7dee25d407c03709f83714a9) |
| 2019-03-05T17:13:07.680Z | `Low-Noise Rig/ms2343vis/Current version/Thermopower-v2 - Copy.vi` | `Thermopower/ms2343vis/Thermopower-v2 - Copy.vi` | 2016 | 132769 | This import |

### Resource comparisons

- **`Thermopower/Thermopower-Sampling.vi`:** The Cryo sampling program has a substantially smaller decoded block diagram (95,399 bytes) than the other recovered thermopower frontends (approximately 183–185 kB). Its panel and default-data resources also differ. Treat it as a separate implementation; precise functionality remains unverified.
- **`Thermopower/ij255/Thermopower-v2.vi`:** The ij255 copy has matching decoded default data, type-map and connector-panel resources with the maintained repository's old `Thermopower-v2-SMU1ar-withnVmeter.vi`, but different saved diagrams, panels and dependency links; it is not an exact duplicate. Its relationship to the Low-Noise ms2343vis copy of the same name is not established.
- **`Thermopower/ms2343vis/Thermopower-v2.vi`:** The ms2343vis base copy was stored by LabVIEW 2016. Preserve it separately from the LabVIEW 2013 ij255 same-name file because identity, diagrams, panels and defaults differ and direct lineage is not established.
- **`Thermopower/ms2343vis/Thermopower-v2_SMU1noRangespec.vi`:** The underscore-named `SMU1noRangespec` variant shares the decoded dependency-link records LIbd and LIvi and connector-panel resource with the ms2343vis base copy, but differs in decoded diagram, panel and default data even though both report LabVIEW 2016.
- **`Thermopower/ms2343vis/Thermopower-v2-SMU1norangespec.vi`:** The hyphen-named `SMU1norangespec` copy reports LabVIEW 2013. Its NUID, SUID, BNID and connector-panel resources match the existing LabVIEW 2016 copy in `Old versions/Thermoelectrics`, but the stored diagram, panel and defaults differ. The specific meaning of the range-related modification is not established.
- **`Thermopower/ms2343vis/Thermopower-v2 - Copy.vi`:** The March `- Copy` binary was saved in LabVIEW 2016. It differs in decoded diagrams, panels and default data from the other two recovered LabVIEW 2016 files. Its filename suggests a copy operation, but direct derivation, supersession and functional differences have not been established.

All imported binary bytes are unchanged; SHA-256 checksums of this tree are recorded in `SHA256SUMS`. The related maintained and old versions have distinct binary contents. Differences in serialized resources do not establish functional differences or support changing the maintained code.

## Sensor resistance and Seebeck sensor calibration

These recovered programs concern thermoelectric sensor calibration and resistance measurements in the Cryo and Low-Noise Rigs. The maintained reference remains the [Agilent 415X thermoelectric folder](https://github.com/OE-FET/Agilent-415X/tree/master/Custom/Thermoelectrics); related older programs remain in [Old versions/Thermoelectrics](https://github.com/OE-FET/Agilent-415X/tree/master/Old%20versions/Thermoelectrics). No changes to those files are made in this archive. The import sequence follows original source modification times (UTC), not a verified development chronology. Because the two same-named sampling VIs are not byte-identical and exhibit different internal identities and resource contents, preserve them separately by source rig, retaining original filenames. The sweep and calibration implementations and the named sampling variants are also independently retained. Individual authorship and exact historical relationships are not established.

| Source modified (UTC) | Original path relative to `Agilent 415X (sort)` | Archive path | LabVIEW writer | Bytes | Import commit |
| --- | --- | --- | --- | ---: | --- |
| 2016-04-29T09:23:09.677Z | `Cryo Rig/SPA labview Programmes/Sensor-Resistance-Sweep.vi` | `Sensor resistance and Seebeck/Cryo/Sensor-Resistance-Sweep.vi` | 2013 SP1 | 95151 | [984b201](https://github.com/OE-FET/Agilent-415X/tree/984b2012e177b465affae555b021b13238003813) |
| 2016-04-29T13:17:51.990Z | `Cryo Rig/SPA labview Programmes/Sensor-Resistance-Sampling.vi` | `Sensor resistance and Seebeck/Cryo/Sensor-Resistance-Sampling.vi` | 2013 SP1 | 82990 | [d746e3d](https://github.com/OE-FET/Agilent-415X/tree/d746e3d46a05265d60478566a679bb3c5d520570) |
| 2016-07-21T12:10:18.000Z | `Cryo Rig/SPA labview Programmes/Seebeck-Sensor-Calibration.vi` | `Sensor resistance and Seebeck/Cryo/Seebeck-Sensor-Calibration.vi` | 2013 SP1 | 44374 | [78dd1d0](https://github.com/OE-FET/Agilent-415X/tree/78dd1d070774902f3867f884181468da93ac3bc9) |
| 2016-10-28T13:40:20.000Z | `Low-Noise Rig/ms2343vis/Current version/Sensor-Resistance-Sampling.vi` | `Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling.vi` | 2013 SP1 | 86214 | [b3012bd](https://github.com/OE-FET/Agilent-415X/tree/b3012bdc3abe5c9fcaeb684065fd2278c57f09a1) |
| 2017-05-14T18:15:52.000Z | `Low-Noise Rig/ms2343vis/Current version/Sensor-Resistance-Sampling_Source_voltage.vi` | `Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling_Source_voltage.vi` | 2013 SP1 | 94897 | [44573ef](https://github.com/OE-FET/Agilent-415X/tree/44573ef4d321d1f64c5caa3017066b8db8aaae77) |
| 2019-02-20T09:28:44.000Z | `Low-Noise Rig/ms2343vis/Current version/Sensor-Resistance-Sampling_withg_SMU1ar.vi` | `Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling_withg_SMU1ar.vi` | 2013 | 88191 | This import |

### Resource comparisons

- **`Sensor resistance and Seebeck/Cryo/Sensor-Resistance-Sweep.vi`:** Embedded labels and dependency links refer to sweep configuration and two-point platinum/gold sensor resistance (SMU1 and SMU2), heater voltage and power. Preserve as a distinct sweep implementation, not a superseded sampling version.
- **`Sensor resistance and Seebeck/Cryo/Sensor-Resistance-Sampling.vi`:** The decoded Cryo and Low-Noise same-name sampling diagrams match approximately 89.439% and panels 99.018% by the sequence-alignment metric below. The two share a connector-panel resource but differ in internal identity, diagram, dependency links and default-data resources despite both reporting LabVIEW 2013 SP1. Direct derivation and functional equivalence are not established.
- **`Sensor resistance and Seebeck/Cryo/Seebeck-Sensor-Calibration.vi`:** Embedded labels identify two Keithley 2400 sourcemeters (heater and sensor) and four-point sensor resistance, heater voltage/current and heater power measurements. The markedly different diagram and panel resources and instrument references support treating it as an independent calibration implementation.
- **`Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling.vi`:** The corresponding LabVIEW 2016 `Old versions/Thermoelectrics/Sensor-Resistance-Sampling.vi` shares NUID, SUID, BNID and connector-panel resources. Its decoded diagram/panel similarity is 99.965%/99.893%; diagram length increases by 20 bytes and panel by 8 bytes. Default data and dependency serialization differ.
- **`Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling_Source_voltage.vi`:** The corresponding LabVIEW 2016 `Old versions/Thermoelectrics/Sensor-Resistance-Sampling_Source_voltage.vi` shares NUID, SUID, BNID and connector-panel resources. Its decoded diagram/panel similarity is 99.960%/99.880%; diagram length increases by 26 bytes and panel by 12 bytes. Default data and dependency serialization differ.
- **`Sensor resistance and Seebeck/Low-Noise/Sensor-Resistance-Sampling_withg_SMU1ar.vi`:** The corresponding maintained LabVIEW 2016 `Custom/Thermoelectrics/Sensor-Resistance-Sampling_withg_SMU1ar.vi` shares NUID, SUID, BNID and connector-panel resources. Its decoded diagram/panel similarity is 99.966%/99.898%; diagram length increases by 20 bytes and panel by 8 bytes. Default data and dependency serialization differ.

Similarity percentages are descriptive byte-sequence alignment ratios (Python SequenceMatcher with autojunk enabled) for decoded LabVIEW resources, not semantic code equivalence or measurements of program functionality. The very close diagrams and panels, matched identity and repeated pattern of small diagram/panel length increases across the three Low-Noise source/repository pairs support a probable LabVIEW 2013-to-2016 conversion or resave; they do not establish that all differences arose from conversion, especially given the distinct serialized default-data records. Embedded labels and dependency references identify apparent measurement roles but are not substitutes for native LabVIEW inspection, dependency relinking or instrument tests.

## Platinum thermometer and measurement timing

The recovered platinum thermometer files are attributed to the original development work of Gueorgui O. (George) Nikiforov, based on Dimitrios Simatos's recollection of the laboratory software. The authorship of these particular saved revisions and any subsequent modifications is not independently established. The timing VIs have unknown authorship. The related publication is:

- Nikiforov, G. O., Venkateshvaran, D., Mooser, S., Meneau, A., Strobel, T., Kronemeijer, A., Jiang, L., Lee, M. J., and Sirringhaus, H. (2016). [Current-Induced Joule Heating and Electrical Field Effects in Low Temperature Measurements on TIPS Pentacene Thin Film Transistors](https://doi.org/10.1002/aelm.201600163). *Advanced Electronic Materials*, **2**(12), 1600163.

The study measured the channel temperature of TIPS-pentacene thin-film transistors during current–voltage measurements using an embedded platinum resistance thermometer at cryostat base temperatures from 20 to 300 K. It provides scientific context for the thermometer programs and the risk of self-heating bias in temperature-dependent electrical measurements, but does not independently identify the author of an individual VI or demonstrate that any particular recovered binary was used in the published experiments.

The Cryo and Low-Noise thermometer variants are preserved in separate source-rig directories; the two timing VIs are preserved in their own group. All recovered files report LabVIEW 2013 SP1 writer metadata. Original modification timestamps determine import order, not a verified development chronology. The maintained software is unchanged.

| Source modified (UTC) | Original path relative to `Agilent 415X (sort)` | Archive path | LabVIEW writer | Bytes | Import commit |
| --- | --- | --- | --- | ---: | --- |
| 2016-01-29T11:31:25.579Z | `Cryo Rig/SPA labview Programmes/Pt_Thermometer_IVcurves.vi` | `Platinum thermometer/Cryo/Pt_Thermometer_IVcurves.vi` | 2013 SP1 | 146487 | This import |

### Resource comparisons

- **`Platinum thermometer/Cryo/Pt_Thermometer_IVcurves.vi`:** The Cryo `Pt_Thermometer_IVcurves.vi` has a substantially different decoded block diagram (25,756 bytes) from the Low-Noise copy (21,511 bytes), despite both reporting LabVIEW 2013 SP1. Their diagram and front-panel byte-sequence alignment ratios are 57.791% and 74.308%; the connector-panel record matches but the NUID, SUID and BNID identity records differ. Both include hot/cold platinum thermometer references; the Cryo copy labels SMU1/SMU2 as hot and SMU3/SMU4 as cold (SMU: source-measure unit). The Cryo copy also differs substantially from the maintained LabVIEW 2016 thermometer VI. These differences justify preserving the Cryo version independently; exact circuit configuration and functional differences are unverified.

As above, similarity percentages describe serialized byte sequences, not functional equivalence; the native LabVIEW programs and hardware have not been tested. The four original files are distinct from the previously inspected repository binaries.

## Verification and limitations

Every original binary was checked against the source SHA-256 and corresponding Git blob ID. `SHA256SUMS` lists the current archival snapshot; earlier exact files are preserved in Git history under the same filename. All historical files are retained without modifying their internal VI dependency links. The old and new drivers are archived separately or maintained in the existing repository; this branch is an archival collection, not a guaranteed runnable project. Native LabVIEW loading, VI Compare, dependency resolution, execution and hardware behavior have not been tested. Resource serialization differences alone are not proof of functional differences.
