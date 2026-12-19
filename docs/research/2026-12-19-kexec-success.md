# Holy Shit, It Rebooted

Date: 2026-12-19
Device: iPad mini 4 J96
SoC: Apple A8 T7000

## Verified results

- Experimental resident EL3 PSCI monitor.
- Successful RAM-only Linux Stage 1 boot.
- Successful kexec_file_load with both CPUs online.
- Successful execution of the second Linux kernel.
- Stage 2 USB ACM gadget enumerated.
- Boot ID changed.
- No intermediate DFU or recovery session observed.
- No second kernel upload from the host.
- No NAND block devices active during Stage 1.

## USB transition timing

Stage 1 disconnect: 33579.389096
Stage 2 enumeration: 33582.080375

Observed USB downtime: 2.691279 seconds.

This measures USB downtime, not total reboot time.

## Remaining validation

- PSCI functionality after kexec.
- Secondary CPU hotplug after kexec.
- Repeated warm restarts.
- ASP storage handover.
- Warm restart of installed Debian.

Apparently, wanting a working reboot button
is enough to send a network engineer straight
into ARM exception levels and firmware development.

The damn thing finally rebooted.
