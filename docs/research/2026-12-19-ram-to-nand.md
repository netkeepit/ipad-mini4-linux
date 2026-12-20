# The iPad Finally Rebooted Into Its Own OS

Date: 2026-12-19
Device: iPad mini 4 J96
SoC: Apple A8 T7000

## Verified results

- Successful kexec from RAM Stage 2 into installed Debian.
- Original installed kernel and initramfs used.
- Root filesystem mounted read-write from ASP User Area.
- Boot ID changed.
- Resident EL3 PSCI monitor remained functional.
- ASP controller successfully reinitialized.
- All ten ASP namespaces enumerated.
- Auxiliary namespaces remained read-only.
- linux,booted-from-kexec present in the device tree.
- No intermediate DFU session or host kernel upload.

## Next objectives

- Debian-to-Debian warm restart.
- Automatic BLS-based kernel loading.
- Systemd integration.
- Suspend and resume validation.

Cold boot remains tethered.
Warm boot is no longer just a theory.

Eleven years after this tablet was manufactured,
we finally gave it a working reboot button.

Well, almost. Now we need the actual button.
