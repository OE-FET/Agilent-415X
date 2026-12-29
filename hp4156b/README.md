# hp4156b LabVIEW 7.1

Original source locations relative to `Agilent 415X (sort)`:

- `Cryo Rig/SPA labview Programmes/4155C`
- `Cryo Rig/conductivityvi/4155C`
- `Low-Noise Rig/ms2343vis/conductivityvi/4155C`

All three source directories have exactly the same 65 filenames and file bytes. All VIs have LabVIEW 7.1 writer metadata, and refer to the Agilent hp4156b_32.dll. Original loose filenames (including forcePulse.vi, Voltage.vi and hp4156b OPC.vi) are retained. The later extracted LabVIEW 8.1 LLB snapshot is recorded in a separate import commit; actual development ancestry is not established.

The archive preserves original bytes. Runtime, dependency relinking, native LabVIEW VI Compare and hardware operation were not tested.
## External dependency

Both hp4156b VI collections embed references to `hp4156b_32.dll` in all 65 members. The original Drive copy is `Low-Noise Rig/ms2343vis/Current version/hp4156b_32.dll`, size 60928 bytes, SHA-256 `052de0d0d255158c05e921abbbda7665db2aa6af89dfb187af194c97ee0ccfd6`. It is a 32-bit Windows DLL whose version resource contains an Agilent Technologies copyright notice (1997, 2001; All Rights Reserved). This binary remains in Drive, outside the public Git archive, pending confirmation of redistribution terms. It has not been executed. Other external runtime dependencies and native LabVIEW load/link/instrument operation have not been verified.

