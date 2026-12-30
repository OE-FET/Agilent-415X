# Thermoelectric characterization

Earlier LabVIEW VIs for thermoelectric measurements, sensor calibration, temperature-dependent device characterization and measurement timing. Most are intended for the Agilent 415X series semiconductor parameter analyzer. The [maintained thermoelectric applications](https://github.com/OE-FET/Agilent-415X/tree/master/Custom/Thermoelectrics) are the recommended starting point.

## Measurement applications

| Application | VI(s) |
| --- | --- |
| Saturation transfer characteristics | [Saturation transfer-v2.vi](Saturation%20transfer-v2.vi) |
| Thermopower and thermal-voltage sampling | [Thermopower](Thermopower), including `Thermopower-Sampling.vi` and the `Thermopower-v2` variants |
| Sensor resistance sweeps and time sampling | [Sensor resistance and Seebeck](Sensor%20resistance%20and%20Seebeck), including source-voltage and autorange variants |
| Seebeck sensor calibration | `Seebeck-Sensor-Calibration.vi` — uses two Keithley 2400 sourcemeters for heater and sensor control, including four-point sensor resistance and heater power measurements |
| Platinum resistance thermometry | [Platinum thermometer](Platinum%20thermometer) — I–V measurements for thermometry and self-heating studies |
| Measurement timing | [Measurement timing](Measurement%20timing) — analyzer timing/configuration helpers |

The archived saturation-transfer copies include a difference in a saved initialization value, not a confirmed change to the measurement algorithm. Several thermopower and sensor-resistance variants have distinct diagrams, defaults or dependency references; the precise functional differences are not established. The most recent maintained thermopower implementation includes the heater-zero-voltage variant.

## Requirements

The historical VIs were saved in LabVIEW 2013/2013 SP1 and 2016. Use a compatible LabVIEW installation, the relevant instrument driver and appropriate electrical/thermal sensing hardware. The different calibration and measurement applications are not interchangeable; check their instrument references and measurement settings before use. Some subVIs may require relinking to the relevant historical SPA helper library.

## Scientific context

The platinum thermometer programs are attributed to the original development work of Gueorgui O. (George) Nikiforov, based on Dimitrios Simatos's recollection. The authorship of individual revisions and the timing VIs is not established.

Nikiforov, G. O., Venkateshvaran, D., Mooser, S., Meneau, A., Strobel, T., Kronemeijer, A., Jiang, L., Lee, M. J., and Sirringhaus, H. (2016). [Current-Induced Joule Heating and Electrical Field Effects in Low Temperature Measurements on TIPS Pentacene Thin Film Transistors](https://doi.org/10.1002/aelm.201600163). *Advanced Electronic Materials*, **2**(12), 1600163.

This study used embedded platinum resistance thermometry to investigate the effect of Joule heating on low-temperature electrical characterization of thin-film transistors. It explains the motivation for measuring actual device temperature rather than relying only on the cryostat temperature; it does not establish that any particular VI in this branch was used in the study.

This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.
