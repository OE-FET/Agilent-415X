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

## Verification and limitations

Every original binary was checked against the source SHA-256 and corresponding Git blob ID. `SHA256SUMS` lists the current archival snapshot; earlier exact files are preserved in Git history under the same filename. All historical files are retained without modifying their internal VI dependency links. The old and new drivers are archived separately or maintained in the existing repository; this branch is an archival collection, not a guaranteed runnable project. Native LabVIEW loading, VI Compare, dependency resolution, execution and hardware behavior have not been tested. Resource serialization differences alone are not proof of functional differences.
