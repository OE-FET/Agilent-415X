# hp4156b LabVIEW 8.1 LLB

Original source locations relative to `Agilent 415X (sort)`:

- `Cryo Rig/SPA labview Programmes/4156B/hp4156b.llb`

The original hp4156b.llb contains 65 LabVIEW 8.1 VIs. Every member corresponds to a loose LabVIEW 7.1 driver file by original name or the three documented aliases; all 65 have identical decoded icon resources, but none has identical binary contents, decoded block diagram, panel or serialized default data. Older-format differences may include conversion effects; functionality is untested. To handle nonportable original members, three extraction names encode reserved characters with percent escapes; llb-layout.json retains the precise original member names and layout. Run `python restore_llb.py restored.llb` in this directory to reconstruct the original LLB. The reconstructed container was verified byte-for-byte against SHA-256 `6e47c70147f17550b6debecbcc6db9db6fd04cbabd6e429fc6ecc4f8f83de52b`. The older loose version is preserved at the prior commit, not duplicated here.

The archive preserves original bytes. Runtime, dependency relinking, native LabVIEW VI Compare and hardware operation were not tested.
## External dependency

Both hp4156b VI collections embed references to `hp4156b_32.dll` in all 65 members. The original Drive copy is `Low-Noise Rig/ms2343vis/Current version/hp4156b_32.dll`, size 60928 bytes, SHA-256 `052de0d0d255158c05e921abbbda7665db2aa6af89dfb187af194c97ee0ccfd6`. It is a 32-bit Windows DLL whose version resource contains an Agilent Technologies copyright notice (1997, 2001; All Rights Reserved). This binary remains in Drive, outside the public Git archive, pending confirmation of redistribution terms. It has not been executed. Other external runtime dependencies and native LabVIEW load/link/instrument operation have not been verified.

