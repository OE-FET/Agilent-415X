# Steffen Illig's Agilent 415X measurement library

A variant of the March 2007 rev2 SPA program library, with a modified general-purpose `Frontend.vi`. The remaining 52 library members are identical to the corresponding March 2007 revision. The library provides transistor transfer/output measurements, four-point probe measurements, sampling, quasi-static capacitance–voltage measurement and related analyzer controls.

This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

Use LabVIEW compatible with the original 7.1 VIs, the instrument and compatible GPIB/VISA communication support. The precise behavior of the modified frontend is unverified.

## Restoring the original VI library

The extracted VIs and controls can be inspected individually. To reconstruct the original LabVIEW library (LLB) byte-for-byte, run with Python 3 from the library directory:

```sh
python restore_llb.py restored.llb
```

The helper uses `llb-layout.json`, verifies every member and the output hash, and refuses to overwrite an existing file. Exact restoration was verified during archival. This does not establish runtime compatibility.
