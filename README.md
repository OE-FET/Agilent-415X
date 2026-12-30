# Historical Agilent 415X SPA measurement libraries

Earlier group-developed LabVIEW libraries for semiconductor parameter analyzer control, including transistor output and transfer measurements, quasi-static capacitance–voltage, four-point probe measurements, voltage/current/pulsed stress, sampling and data export. Open the appropriate `Frontend.vi`, `Frontend FPP.vi` or text-control VI for the intended measurement.

The branch preserves 17 distinct historical LLB snapshots in its commit history, including March 2007 and March 2009 library families. The branch tip contains the March 2009 library family, largely saved in LabVIEW 2016. Steffen Illig's separate variant is on [historical-illig](https://github.com/OE-FET/Agilent-415X/tree/historical-illig). Use a LabVIEW installation compatible with the selected snapshot, the analyzer and compatible communication support.

This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

## Restoring the original VI library

The extracted VIs and controls can be inspected individually. To reconstruct the original LabVIEW library (LLB) byte-for-byte, run with Python 3 from the library directory:

```sh
python restore_llb.py restored.llb
```

The helper uses `llb-layout.json`, verifies every member and the output hash, and refuses to overwrite an existing file. Exact restoration was verified during archival. This does not establish runtime compatibility.
