# Historical instrument driver snapshots

This archival branch preserves the remaining original driver collections recovered from the former Google Drive collection `Agilent 415X (sort)`. The maintained Agilent 415X project is on `master`; these are historical sources, not a tested executable project. Source paths are preserved in each directory's README, and SHA-256 inventories identify the original bytes. Import commits are ordered for comparison, not asserted as original development dates or authorship. Source-provided vendor documentation is retained; redistribution terms of vendor files were not independently determined.

- [HP415xA LabVIEW 7.1](HP415xA/README.md)
- [HP 4155C LabVIEW 8.6](HP%204155C/README.md)
- [Agilent 415X Series project-style driver](Agilent%20415X%20Series/README.md)

## Retired hp4156b wrappers

The DLL-dependent hp4156b wrapper collections for LabVIEW 7.1 (65 VIs) and 8.1 (65 VIs) have been retired by decision of the repository maintainer. The 8.1 collection and its restoration metadata have been removed from this branch's working tree; the 7.1 collection was already superseded there. Both original snapshots remain available in Git history at [5dfe60f (7.1)](https://github.com/OE-FET/Agilent-415X/tree/5dfe60fc38d69e85fa896256561e9e85013d1e27) and [3c7e5d4 (8.1)](https://github.com/OE-FET/Agilent-415X/tree/3c7e5d4824832acade5280938b90260ee86f2879).

All 65 members of each collection reference the proprietary 32-bit `hp4156b_32.dll`, which is intentionally excluded from the archive and is being retired with these wrappers. The maintained project and other historical driver families are unaffected. No native LabVIEW loading, relinking, runtime or hardware operation was verified.
