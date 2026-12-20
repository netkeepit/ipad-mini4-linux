# The Last Boss Is Not Linux. It's the Boot Chain.

## Objective

Investigate autonomous cold boot on the iPad mini 4 (J96).

## Verified findings

- ASP NVRAM namespace: asp0n8, 128 KiB.
- NVRAM contains auto-boot=true and bootdelay=0.
- No explicit boot image path was identified.
- Auxiliary namespace writes are blocked at two driver levels.
- MTD devices expose RAM-backed m1n1 logs and Apple Device Tree.
- iBoot version: 7459.140.15.
- iBoot IM4P payload size: 795200 bytes.
- Payload entropy: 7.999771 bits per byte.
- Additional IM4P data matches the expected KBAG structure.

## Conclusion

The evidence strongly indicates an encrypted iBoot payload.
Autonomous cold boot remains unresolved.
No auxiliary ASP namespaces were modified during this analysis.

Research is paused, not abandoned.

Linux works. The tablet works.
Apparently, asking a tablet to boot its own operating
system is the unreasonable part.
