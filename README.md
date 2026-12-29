# Earlier SPA libraries — historical archive

These are two independent legacy collections recovered from the group's former Google Drive collection (`Agilent 415X (sort)`) and verified against the older history of the [HP 4192A LF Impedance Analyzer repository](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer). They are not replacements for the maintained Agilent 415X project on `master`. Neither the original authorship nor the historical chronology is established.

## HP 4145B

The `HP-4145B/` directory contains the 13 original VIs in `4145B SPA library.llb` (LabVIEW 7.1 writer metadata). Four utility VIs are identical to VIs already preserved in the historical 415X libraries. Original container SHA-256: `e790202fc7cdff315bc24b0691136a481bc11ca8456e8530abe5701019d64737`.

Originally preserved in [impedance repository history](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer/blob/0967f558889fd846fd652cc9ce9ca371967fb1eb/Impedance%20Analysis/4145B%20SPA%20library.llb).

## Current versus time

The `I-vs-Time/` directory contains the 17 original VIs in `I-vs-Time_SPA-Driver.llb`. Writer metadata indicates LabVIEW 6.0.2 for 15 and 7.1 for two. Numbered and date-labelled member names are preserved as in the original LLB: their chronology, dependency references, and precise functional differences have not been verified, so they have not been renamed or collapsed. Original container SHA-256: `9d67930f33f8e0f93f31c6435e0b1bcbd4d72be8a32ea2846278b3bbfac4f276`.

Originally preserved in [impedance repository history](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer/blob/c9b2f593f144d567fe517582837493e27812f245/I%20vs%20Time/I-vs-Time_SPA-Driver.llb).

## Exact restoration

Each library directory contains its own `llb-layout.json`, the original extracted VIs and `restore_llb.py`. Run `python restore_llb.py restored.llb` from within that directory. The restore helper verifies all individual contents and the final archive SHA-256. Each reconstructed LLB was verified byte-for-byte against the original during import. Original source aliases are recorded in its layout manifest. LabVIEW loading, external dependencies, functional comparison, and operation with instruments are not tested.

## Pulsed bias stress instructions

`Documentation/Instructions for pulsed bias stress.doc` is the original binary document found beside the low-noise laboratory SPA libraries. It was also preserved in [impedance repository history](https://github.com/OE-FET/HP-4192A-LF-Impedance-Analyzer/blob/0967f558889fd846fd652cc9ce9ca371967fb1eb/Instructions%20for%20pulsed%20bias%20stress.doc). The original Drive SHA-256 is `dca8e5047109d29c43039700746abf012fb9e621ed9b13d2bf8d682203de2a3f`; the document was not converted or modified.
