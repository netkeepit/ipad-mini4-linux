# I Can Run Linux, but Apparently I Can't Reboot

Native Debian on an iPad mini 4 works.

Rebooting it is another story.

The kernel accepts a kexec payload, but the device
hangs during the transition to the next kernel.

Apple ASP storage shutdown became one of the
suspects. Not a confirmed culprit, just a suspect.

Instead of repeatedly experimenting on a mounted
root filesystem, I decided to move the investigation
into a RAM-only environment.

## Objective

Investigate Linux-to-Linux kernel transitions
on Apple A8 without relying on a mounted
internal storage filesystem.

## Target hardware

- iPad mini 4
- A1538 / J96
- Apple A8 / T7000

## Payload configuration

- Kernel modules included
- USB transport requested
- Firmware excluded
- Dropbear
- Dropbearkey
- orchard-warm-restart

The current init script exposes an unauthenticated
root shell over physical USB.

Use a trusted host and dedicated test hardware.

USB transport and SSH availability still require
validation with this modified payload.

## Current status

- Experimental payload prepared.
- Successful RAM-only boot not yet confirmed.
- ASP shutdown hypothesis not validated.
- Warm reboot remains unresolved.

This experiment does not provide untethered
cold boot.

## Upstream attribution

The startup script and payload structure are
derived from the Orchard Linux minimal-boot example.

https://github.com/OrchardLinux/orchard

The original upstream licensing applies.

## Engineering notes

Getting Linux running on unsupported hardware
is one thing.

Convincing the hardware to let Linux restart
itself is apparently a completely different job.
