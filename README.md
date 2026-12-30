# Agilent 415X Semiconductor Parameter Analyzer

LabVIEW instrument drivers and measurement applications for the Agilent 415X series semiconductor parameter analyzers (SPAs), including the 4155C. The project supports automated electrical characterization of semiconductor devices, with specialized programs for organic electronics, conductivity and thermoelectric experiments.

## Measurement applications

| Application | Start here |
| --- | --- |
| Transistor output and transfer characteristics, voltage/current sweeps | [Frontend v3.0.vi](Custom/Front-ends/Frontend%20v3.0.vi) |
| Four-point probe conductivity and van der Pauw measurements | [Four-point probe frontends](Custom/Front-ends), including Keehoon Kang's and Ian Jacobs's variants |
| Automated measurement sequences, bias stress, pulsed stress and time-dependent sampling | [Text control](Custom/Text%20control) |
| Thermopower, saturation transfer, platinum resistance thermometry and sensor resistance | [Thermoelectrics](Custom/Thermoelectrics) |
| Measurements coordinated with fluid delivery | [Microfluidics](Custom/Microfluidics); see also [SPM pump scripts](https://github.com/OE-FET/SPM-Pump-Scripts/) |
| Temperature readout and auxiliary serial communication | [Temperature readout](Custom/Cryo%20rig) and [Serial port](Custom/Serial%20port) |

## Getting started

1. Use LabVIEW 2019 SP1 (the version in which this project was maintained), NI-VISA and a compatible GPIB interface. The included instrument-driver documentation specifies VISA 5.0 or later.
2. Clone the repository on the default branch and open [Agilent SPA 415X.lvproj](Agilent%20SPA%20415X.lvproj).
3. Select the frontend appropriate to the measurement. Configure the instrument resource, SMU connections, voltage/current ranges, compliance and timing for the device under test.
4. Check that LabVIEW resolves all subVIs and libraries. Review the settings and verify communication with the instrument before enabling outputs or running a sweep.

Read the [installation instructions](Documentation/Installation%20of%20Agilent%20415X%20LabVIEW%20software.docx), [driver documentation](Documentation/Agilent%20415X%20Series%20Readme.html) and [pulsed bias stress instructions](Documentation/Instructions%20for%20pulsed%20bias%20stress.docx).

## Repository organization

- [Driver/New driver](Driver/New%20driver): project-style instrument driver, with configuration, measurement, data transfer and status VIs.
- [Driver/Old driver](Driver/Old%20driver): legacy measurement and instrument-control helpers used by group-developed applications.
- [Custom](Custom): measurement frontends and experiment-specific extensions.
- [Documentation](Documentation): installation and operating instructions.
- [Old versions](Old%20versions): earlier versions included in the project.

The retired DLL-dependent HP4156b wrappers are not needed by the maintained project. The project contains legacy LabVIEW binaries; opening, linking and execution with a modern installation or physical instrument have not been re-validated during archival.

## Scientific context and acknowledgments

The custom software was developed by members of the OE-FET group, building on the instrument driver. Named conductivity variants credit Keehoon Kang (Kee) and Ian Jacobs (Ian); Lianglun Lai's and Steffen Illig's variants are preserved in the historical branches. Exact individual authorship of all VIs is not established. George Nikiforov is credited with original platinum thermometer development based on recollection of the laboratory software; the precise authorship of individual saved revisions is unverified.

For the motivation for platinum resistance thermometry during electrical measurements, see Nikiforov, G. O., Venkateshvaran, D., Mooser, S., Meneau, A., Strobel, T., Kronemeijer, A., Jiang, L., Lee, M. J., and Sirringhaus, H. (2016). [Current-Induced Joule Heating and Electrical Field Effects in Low Temperature Measurements on TIPS Pentacene Thin Film Transistors](https://doi.org/10.1002/aelm.201600163). *Advanced Electronic Materials*, **2**(12), 1600163. The paper discusses self-heating in temperature-dependent device measurements; it does not establish that a particular archived VI was used.

## Historical software

The default branch is the maintained reference. The following branches preserve earlier implementations and specialized variants independently of it. **Check out or inspect these branches separately; do not merge them into `master`.**

| Branch | Scope |
| --- | --- |
| [historical-versions](https://github.com/OE-FET/Agilent-415X/tree/historical-versions) | Earlier SPA measurement libraries, with exact LLB restoration |
| [historical-illig](https://github.com/OE-FET/Agilent-415X/tree/historical-illig) | Steffen Illig's frontend modification |
| [historical-legacy-drivers](https://github.com/OE-FET/Agilent-415X/tree/historical-legacy-drivers) | HP 4145B and current-versus-time programs |
| [historical-instrument-drivers](https://github.com/OE-FET/Agilent-415X/tree/historical-instrument-drivers) | Earlier instrument-driver families |
| [historical-spa-4155c-programs](https://github.com/OE-FET/Agilent-415X/tree/historical-spa-4155c-programs) | Standalone measurement and helper VI collections |
| [historical-four-point-probe](https://github.com/OE-FET/Agilent-415X/tree/historical-four-point-probe) | Conductivity and van der Pauw variants |
| [historical-riccardo-deepak-sweep](https://github.com/OE-FET/Agilent-415X/tree/historical-riccardo-deepak-sweep) | Simultaneous drain- and gate-voltage sweeps |
| [historical-thermoelectrics](https://github.com/OE-FET/Agilent-415X/tree/historical-thermoelectrics) | Earlier thermopower, calibration and thermometry VIs |
| [historical-frontends](https://github.com/OE-FET/Agilent-415X/tree/historical-frontends) | Earlier general-purpose frontends |

Original binaries and earlier revisions remain in Git history. Historical VIs may require relinking to compatible helper libraries and are not confirmed runnable.
