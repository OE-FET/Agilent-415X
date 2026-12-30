# Historical Agilent 415X frontends

Earlier standalone versions of `Frontend.vi`, a LabVIEW user interface for automated Agilent 4155C/415X semiconductor parameter analyzer measurements. This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

## Versions and dependencies

The VIs configure measurements through group-developed SPA helper VIs. The three variants (LabVIEW 2013/2013 SP1) are available under the same filename in these snapshots:

| Variant | Candidate compatible helper libraries |
| --- | --- |
| [2015 snapshot](https://github.com/OE-FET/Agilent-415X/tree/0c8a87a8f53f8ddd4768e75b172a30604a9c47a6) | [Standalone SPA helpers](https://github.com/OE-FET/Agilent-415X/tree/bfafec44151f566de23053b00d5324e1f56abb16) |
| [2017 snapshot](https://github.com/OE-FET/Agilent-415X/tree/3ce5d2bb5d05a89c9054506f41425d14940d0250) | [March 2009 SPA library](https://github.com/OE-FET/Agilent-415X/tree/87f5307b7459dfe44eb03e496d9b07b38d12b205) |
| [2018 snapshot](https://github.com/OE-FET/Agilent-415X/tree/7dc76cfdb28b83205176633e11ae21694b128c4d) | [March 2007 rev2](https://github.com/OE-FET/Agilent-415X/tree/14beca0e1f61d5e17522f5bbcb83056b85ef444d) or [alternative revision](https://github.com/OE-FET/Agilent-415X/tree/d6f7c9702b09132d197a81654f1734316fca538a) |

All 14 identified project-specific helper names occur in the corresponding candidate libraries; exact linked revisions are unknown. Open the frontend in compatible LabVIEW with NI-VISA and the relevant helper set, resolving any missing dependencies, including LabVIEW's standard `compatOverwrite.vi` where required.

The variants share a closely related measurement lineage, but configuration, saved diagrams and links differ. Do not assume functional equivalence. For current measurements, start with [Frontend v3.0.vi](https://github.com/OE-FET/Agilent-415X/blob/master/Custom/Front-ends/Frontend%20v3.0.vi).
