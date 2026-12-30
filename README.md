# Historical Agilent/HP instrument drivers

Earlier LabVIEW drivers for the HP/Agilent 415X series semiconductor parameter analyzers, for reference and compatibility with older measurement applications. This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

| Driver | Description |
| --- | --- |
| [HP415xA](HP415xA/README.md) | Legacy LabVIEW 7.1 instrument-control VIs |
| [HP 4155C](HP%204155C/README.md) | Standalone LabVIEW 8.6 VI |
| [Agilent 415X Series](Agilent%20415X%20Series/README.md) | Project-style instrument driver for configuring and running sweeps, sampling and stress measurements |

## Retired drivers

The DLL-dependent HP4156b drivers for [LabVIEW 7.1](https://github.com/OE-FET/Agilent-415X/tree/5dfe60fc38d69e85fa896256561e9e85013d1e27) and [8.1](https://github.com/OE-FET/Agilent-415X/tree/3c7e5d4824832acade5280938b90260ee86f2879) remain available in Git history for reference only. Their proprietary 32-bit `hp4156b_32.dll` is not included, and the maintained project does not depend on them.

Vendor redistribution terms have not been independently established.
