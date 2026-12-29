# Earlier SPA libraries — historical archive

These are two independent legacy collections recovered from the group's former Google Drive collection (`Agilent 415X (sort)`) and verified against the older history of the [HP 4192A LF Impedance Analyzer repository](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer). They are not replacements for the maintained Agilent 415X project on `master`. Neither the original authorship nor the historical chronology is established.

## HP 4145B

The `HP-4145B/` directory contains the 13 original VIs in `4145B SPA library.llb` (LabVIEW 7.1 writer metadata). Four utility VIs are identical to VIs already preserved in the historical 415X libraries. Original container SHA-256: `e790202fc7cdff315bc24b0691136a481bc11ca8456e8530abe5701019d64737`.

Originally preserved in [impedance repository history](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer/blob/0967f558889fd846fd652cc9ce9ca371967fb1eb/Impedance%20Analysis/4145B%20SPA%20library.llb).

## Exact restoration

Each library directory contains its own `llb-layout.json`, the original extracted VIs and `restore_llb.py`. Run `python restore_llb.py restored.llb` from within that directory. The restore helper verifies all individual contents and the final archive SHA-256. Each reconstructed LLB was verified byte-for-byte against the original during import. Original source aliases are recorded in its layout manifest. LabVIEW loading, external dependencies, functional comparison, and operation with instruments are not tested.
