# Linux Finally Talks to EL3

Date: 2026-12-19
Hardware: Apple A8 T7000 / iPad mini 4 J96

## Verified results

- RAM-only Linux successfully booted.
- Both CPU cores are online.
- Both CPU nodes use the PSCI enable-method.
- Device tree advertises PSCI 1.0 and 0.2.
- PSCI conduit is SMC.
- USB ACM console is operational.
- No NAND filesystems are mounted.
- Approximately 1800 MiB of RAM is available.

## Remaining work

CPU hotplug, kexec and warm reboot still require
independent hardware validation.

We went from a forgotten locked iPad to Linux
running with an experimental resident EL3 monitor.

And all because I wanted a damn reboot button.
