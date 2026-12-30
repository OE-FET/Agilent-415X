# Four-point probe and van der Pauw measurements

Legacy Agilent 4155C LabVIEW applications for conductivity measurements using four-point probe configurations, including a van der Pauw variant. This is an independent historical snapshot. For the maintained LabVIEW 2019 SP1 project, use [master](https://github.com/OE-FET/Agilent-415X/tree/master); do not merge this branch into it. Native LabVIEW loading, dependency relinking and hardware operation have not been verified.

## Applications

- `Frontend FPP.vi` and `Frontend FPP_modified.vi`: general four-point probe measurement frontends.
- `Frontend FPP_Ian_modified.vi`, `Frontend FPP_Kee_modified.vi` and `Frontend FPP_LLL_modified.vi`: modified frontends identified with Ian Jacobs (Ian), Keehoon Kang (Kee) and Lianglun Lai (LLL), respectively. Lai's and Kang's VIs are closely related, but the precise derivation and functional differences are unverified.
- `Frontend FPP_vdp_Ian_modified.vi`: Ian Jacobs's van der Pauw frontend.
- The eight `4155C ... FPP.vi` helpers implement SMU configuration, transfer/output sweeps, sampling and measurement data assembly.

## Requirements and earlier versions

Use a compatible LabVIEW installation and Agilent 4155C with its instrument driver. The VIs include LabVIEW 2013 and 2016 binaries; supporting measurement helpers may need to be relinked to a compatible [historical SPA program snapshot](https://github.com/OE-FET/Agilent-415X/tree/historical-spa-4155c-programs). Candidate helper sets are available at [3fe8199](https://github.com/OE-FET/Agilent-415X/tree/3fe8199e8629ac9c322b1b7d75848636f4f8ed53) and [721cede](https://github.com/OE-FET/Agilent-415X/tree/721cedec3e2dc4418be504d5fb561570064ef2ca). The exact linked versions have not been established.

Earlier variations are accessible in the branch's commit history, including a [separate van der Pauw frontend](https://github.com/OE-FET/Agilent-415X/tree/3733a38d845f1fa98604003ca033cb79dd7812e6) and an [earlier implementation set](https://github.com/OE-FET/Agilent-415X/tree/02bb2e3543f78e4941475f65a8f58f73781f6eb4). The [maintained four-point probe frontends](https://github.com/OE-FET/Agilent-415X/tree/master/Custom/Front-ends) are the recommended starting point.
