# Historical four-point probe conductivity VIs

Legacy LabVIEW virtual instruments (VIs) used with the Agilent 4155C semiconductor parameter analyzer for four-point probe (FPP) conductivity measurements in the OE-FET group's Cryo and Low-Noise Rigs. The `vdp` filename denotes a van der Pauw measurement variant. This branch is an archive, not an update to the maintained LabVIEW 2019 SP1 project on `master`.

Files are unchanged binary originals. The snapshots follow a comparison-oriented import order, not a verified development timeline. Source file modification dates are recorded as observed, not claimed as original development dates. The user's attribution identifies LLL as Lianglun Lai; the precise relationship between Lai's and Kee's frontends is not established. Ian's and Kee's variants retain their original identifiers and filenames.

## Recovered snapshots

The three original source collections contain 27 VI occurrences (11 frontends and 16 measurement/configuration helpers) representing 26 unique binaries. One file, `Frontend FPP_modified.vi`, is byte-identical in the two rigs and shares a Git blob.

| Original source | Occurrences | Archived snapshot |
| --- | ---: | --- |
| Standalone root van der Pauw Ian frontend | 1 | [3733a38](https://github.com/OE-FET/Agilent-415X/tree/3733a38d845f1fa98604003ca033cb79dd7812e6) |
| Cryo Rig conductivityvi | 13 | [02bb2e3](https://github.com/OE-FET/Agilent-415X/tree/02bb2e3543f78e4941475f65a8f58f73781f6eb4) |
| Low-Noise Rig ms2343vis/conductivityvi | 13 | This import |

The final working tree contains all 13 original Low-Noise VIs plus the separately named Cryo-only `Frontend FPP_Ian_modified.vi` (14 files). Its retention avoids dropping an independently named variant; it was not demonstrated to work with the Low-Noise helper versions. All prior same-name binaries remain recoverable at the corresponding historical commits. File names remain unchanged to preserve potential VI references; no runtime compatibility or verified supersession is asserted. The separately archived Cryo and Low-Noise SPA 4155C Programs dependencies can be inspected in their original [Cryo](https://github.com/OE-FET/Agilent-415X/tree/3fe8199e8629ac9c322b1b7d75848636f4f8ed53) and [Low-Noise](https://github.com/OE-FET/Agilent-415X/tree/721cedeec3e2dc4418be504d5fb561570064ef2ca) source snapshots.

## Binary comparison findings

- The Kee and Lianglun Lai (`LLL`) Low-Noise frontends were both written in LabVIEW 2016; their internal identity, dependency-link and default-data resources match. Thirty-six internal resources match, while five differ, including the block diagram and front panel. This supports close relatedness, but does not prove direct derivation or establish that functional changes were minor.
- The same-named Cryo and Low-Noise van der Pauw Ian frontends share the decoded block diagram and internal identity and dependency links, but differ in front-panel and default-data records. The standalone root copy has different identity records from both of them and is independently preserved in the first import.
- The eight same-named helper pairs were written in LabVIEW 2013 (Cryo) and LabVIEW 2016 (Low-Noise); all 16 helper binaries are distinct, with decoded diagram, panel and default-data differences. A change in stored LabVIEW version does not establish functional equivalence.
- Exact file identity was determined by SHA-256, with Git blob IDs independently calculated and checked during import. The earlier resource-level comparison is descriptive, not a source-code reconstruction or hardware test.

## Source provenance

Original paths are relative to `Agilent 415X (sort)` in Google Drive. Modification times are UTC. The source tables and SHA-256 manifests at both earlier commits preserve the original inventories separately. The Cryo-only file is explicitly carried forward here; all other files listed below are from Low-Noise.

| Original path | Source modified (UTC) | Bytes |
| --- | --- | ---: |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Config Sampling Measurements FPP.vi` | 2017-07-14T18:08:32.827Z | 31374 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Make Big 2d array FPP.vi` | 2017-07-14T18:08:33.111Z | 27523 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Output-FPP Config SMUs.vi` | 2017-07-14T18:08:33.183Z | 30592 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Output-FPP.vi` | 2017-07-14T18:08:33.215Z | 35392 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Sample Config SMUs FPP.vi` | 2017-07-14T18:08:32.888Z | 23368 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Take Sample FPP.vi` | 2017-07-14T18:08:33.045Z | 19701 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Transfer-FPP Config SMUs.vi` | 2017-07-14T18:08:32.852Z | 30638 |
| `Low-Noise Rig/ms2343vis/conductivityvi/4155C Transfer-FPP.vi` | 2017-07-14T18:08:32.660Z | 35530 |
| `Cryo Rig/conductivityvi/Frontend FPP_Ian_modified.vi` | 2018-02-16T18:37:18.000Z | 105669 |
| `Low-Noise Rig/ms2343vis/conductivityvi/Frontend FPP_Kee_modified.vi` | 2018-05-13T19:29:40.739Z | 106497 |
| `Low-Noise Rig/ms2343vis/conductivityvi/Frontend FPP_LLL_modified.vi` | 2018-10-09T13:52:02.062Z | 106525 |
| `Low-Noise Rig/ms2343vis/conductivityvi/Frontend FPP_modified.vi` | 2016-11-09T22:15:28.000Z | 102501 |
| `Low-Noise Rig/ms2343vis/conductivityvi/Frontend FPP_vdp_Ian_modified.vi` | 2019-03-28T16:55:28.169Z | 107097 |
| `Low-Noise Rig/ms2343vis/conductivityvi/Frontend FPP.vi` | 2018-05-15T15:15:25.993Z | 103304 |

See `SHA256SUMS` for this tree's byte verification. Native LabVIEW loading, dependency relinking, runtime behavior and hardware operation have not been tested.
