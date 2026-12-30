# Historical four-point probe conductivity VIs

Legacy LabVIEW virtual instruments (VIs) used with the Agilent 4155C semiconductor parameter analyzer for four-point probe (FPP) conductivity measurements in the OE-FET group's Cryo and Low-Noise Rigs. The `vdp` filename denotes a van der Pauw measurement variant. This branch is an archive, not an update to the maintained LabVIEW 2019 SP1 project on `master`.

Files are unchanged binary originals. The snapshots follow a comparison-oriented import order, not a verified development timeline. Source file modification dates are recorded as observed, not claimed as original development dates. The user's attribution identifies LLL as Lianglun Lai; the precise relationship between Lai's and Kee's frontends is not established. Ian's and Kee's variants retain their original identifiers and filenames.

## Cryo Rig conductivity snapshot

Preserves all 13 original VIs in `Cryo Rig/conductivityvi`, including the eight FPP measurement/configuration helpers and five frontends. This is the recovered LabVIEW 2013 rig collection, with source modification dates spanning 2016–2019 (not necessarily the dates of development). The preceding [standalone root import](https://github.com/OE-FET/Agilent-415X/tree/3733a38d845f1fa98604003ca033cb79dd7812e6) contains a different binary for the van der Pauw Ian filename. No functional equivalence or direct lineage is assumed.

The corresponding original Cryo conductivity SPA 4155C Programs subdirectory was separately preserved in [the historical standalone SPA 4155C archive](https://github.com/OE-FET/Agilent-415X/tree/3fe8199e8629ac9c322b1b7d75848636f4f8ed53); it is not duplicated here.

## Source provenance

Original paths are relative to `Agilent 415X (sort)` in Google Drive. Modification times are UTC.

| Original path | Source modified (UTC) | Bytes |
| --- | --- | ---: |
| `Cryo Rig/conductivityvi/4155C Config Sampling Measurements FPP.vi` | 2017-10-13T16:09:10.000Z | 31098 |
| `Cryo Rig/conductivityvi/4155C Make Big 2d array FPP.vi` | 2017-10-13T16:09:10.000Z | 25967 |
| `Cryo Rig/conductivityvi/4155C Output-FPP Config SMUs.vi` | 2017-10-13T16:09:10.000Z | 30452 |
| `Cryo Rig/conductivityvi/4155C Output-FPP.vi` | 2017-10-13T16:09:10.000Z | 35244 |
| `Cryo Rig/conductivityvi/4155C Sample Config SMUs FPP.vi` | 2017-10-13T16:09:10.000Z | 23240 |
| `Cryo Rig/conductivityvi/4155C Take Sample FPP.vi` | 2017-10-13T16:09:10.000Z | 19597 |
| `Cryo Rig/conductivityvi/4155C Transfer-FPP Config SMUs.vi` | 2017-10-13T16:09:10.000Z | 30474 |
| `Cryo Rig/conductivityvi/4155C Transfer-FPP.vi` | 2017-10-13T16:09:10.000Z | 35370 |
| `Cryo Rig/conductivityvi/Frontend FPP_Ian_modified.vi` | 2018-02-16T18:37:18.000Z | 105669 |
| `Cryo Rig/conductivityvi/Frontend FPP_Kee_modified.vi` | 2019-02-13T16:03:26.000Z | 105993 |
| `Cryo Rig/conductivityvi/Frontend FPP_modified.vi` | 2016-11-09T22:15:28.000Z | 102501 |
| `Cryo Rig/conductivityvi/Frontend FPP_vdp_Ian_modified.vi` | 2019-05-10T00:14:48.000Z | 107001 |
| `Cryo Rig/conductivityvi/Frontend FPP.vi` | 2017-10-13T15:57:24.000Z | 101672 |

See `SHA256SUMS` for byte verification. Native LabVIEW loading, dependency relinking, runtime behavior and hardware operation have not been tested.
