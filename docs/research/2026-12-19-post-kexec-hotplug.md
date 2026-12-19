# Apparently, EL3 Is Here to Stay

Date: 2026-12-19
Hardware: Apple A8 T7000 / iPad mini 4 J96

## Verified after kexec

- PSCI 1.0 remains operational.
- Both CPU cores are online.
- Device tree contains linux,booted-from-kexec.
- Six consecutive CPU1 offline/online cycles succeeded.
- No panic, SError or RCU stall in the captured logs.
- USB diagnostic console remains operational.
- No NAND block devices registered.
- Available RAM: 1807 MiB.

CPU_OFF parks the secondary CPU in EL3.
Physical power gating has not been established.

The resident monitor survived a complete Linux kernel
replacement and continued managing CPU lifecycle operations.

I wanted a reboot button.
Now I am testing firmware persistence across kernels.

## Next

Isolate ASP storage initialization and shutdown
before attempting an installed-system warm restart.
