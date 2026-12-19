# Holy Shit, We Have EL3

Date: 2026-12-19

## Hardware

- Apple iPad mini 4 (iPad5,1)
- Board: J96
- SoC: Apple A8 T7000
- CPU: Typhoon

## Experimental environment

- m1n1 source commit: 6b82901c
- Boot script commit: b0a05d9
- PSCI inspector commit: 5ed0ffe
- Boot route: iBSS
- PSCI activation: disabled

## Boot diagnostics

    PSCI: initial boot EL = 3
    PSCI: CPU advertises EL3 = yes
    Running in EL1

## Live memory inspection

    m1n1 runtime base: 0x802004000
    Reentry flag:       0
    Initial EL3 flag:   1
    PSCI requested:     0
    EL3 available:      1
    PSCI active:        False

## Result

Initial EL3 entry is confirmed on physical Apple A8
J96 hardware through the iBSS boot route.

Both startup diagnostics and live memory inspection
agree with the expected bootloader state.

The experimental inspector successfully resolved
symbols from the matching ELF and read their runtime
values through the USB proxy.

## What this does not prove

- Working PSCI calls from Linux
- Secondary CPU lifecycle management
- Successful warm reboot
- Untethered cold boot

## Next step

Boot a RAM-only Linux environment with PSCI enabled
and validate the firmware interface before attempting
CPU hotplug or kexec.

Root apparently wasn't root enough.

Now we're finally getting somewhere.
