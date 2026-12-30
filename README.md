# Riccardo–Deepak simultaneous drain- and gate-voltage sweep

Historical application for the Agilent 415X semiconductor parameter analyzer, intended for simultaneous sweeps of drain voltage (Vd) and gate voltage (Vg). The [sweep VI](Riccardo-Deepak-Vd-Vg-Simultaneous-Sweep.vi) is distinct from the maintained saturation-transfer measurement.

## Requirements

The application was saved in LabVIEW 2013. The branch includes the Agilent 415X project-style driver VIs and six additional measurement helpers. Because the native dependency links have not been edited, load the application in a compatible LabVIEW installation, resolve the subVI references and check the SMU configuration, voltage ranges, compliance and measurement settings before use. The presence of the helper files does not prove a self-contained runnable project.

Three original variants are preserved in the branch history. Riccardo and Deepak are identified by the VI filename, but precise individual authorship is unconfirmed. Vendor driver redistribution terms have not been independently established.

This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.
