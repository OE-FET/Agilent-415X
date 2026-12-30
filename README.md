# Earlier semiconductor parameter analyzer applications

Legacy measurement libraries for HP semiconductor parameter analyzers. This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

## Applications

- [HP-4145B](HP-4145B): LabVIEW 7.1 library for the HP 4145B, including `G4145BFrontend.vi`, output and transfer curves, current and time stress measurement, and initialization.
- [I-vs-Time](I-vs-Time): current-versus-time measurement implementations, including earlier numbered variants, using LabVIEW 6.0.2 and 7.1.
- [Pulsed bias stress instructions](Documentation/Instructions%20for%20pulsed%20bias%20stress.doc): operating reference for historical stress measurements.

Original authorship is unconfirmed. Select a compatible LabVIEW installation and instrument interface.

## Restoring the original VI library

The extracted VIs and controls can be inspected individually. To reconstruct the original LabVIEW library (LLB) byte-for-byte, run with Python 3 from the library directory:

```sh
python restore_llb.py restored.llb
```

The helper uses `llb-layout.json`, verifies every member and the output hash, and refuses to overwrite an existing file. Exact restoration was verified during archival. This does not establish runtime compatibility.
