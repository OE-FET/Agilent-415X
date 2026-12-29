# Historical instrument driver snapshots

This archival branch preserves the original driver collections recovered from the former Google Drive collection `Agilent 415X (sort)`. The maintained Agilent 415X project is on `master`; these are historical sources, not a tested executable project. Source paths are preserved in each directory's README, and SHA-256 inventories identify the original bytes. Import commits are ordered for comparison, not asserted as original development dates or authorship. Source-provided vendor documentation is retained; redistribution terms of vendor files were not independently determined.

- [HP415xA LabVIEW 7.1](HP415xA/README.md)
- [hp4156b LabVIEW 8.1 LLB](hp4156b/README.md)
- [HP 4155C LabVIEW 8.6](HP%204155C/README.md)
- [Agilent 415X Series project-style driver](Agilent%20415X%20Series/README.md)

## External dependency

Both hp4156b VI collections embed references to `hp4156b_32.dll` in all 65 members. The original Drive copy is `Low-Noise Rig/ms2343vis/Current version/hp4156b_32.dll`, size 60928 bytes, SHA-256 `052de0d0d255158c05e921abbbda7665db2aa6af89dfb187af194c97ee0ccfd6`. It is a 32-bit Windows DLL whose version resource contains an Agilent Technologies copyright notice (1997, 2001; All Rights Reserved). This binary remains in Drive, outside the public Git archive, pending confirmation of redistribution terms. It has not been executed. Other external runtime dependencies and native LabVIEW load/link/instrument operation have not been verified.
