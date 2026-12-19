# Engineering Journal

One old iPad. Native Linux.
An increasingly unreasonable amount of curiosity.

This is the story behind the code: experiments,
failures, discoveries, questionable decisions,
and the occasional victory over stubborn hardware.

I'm a Linux and network infrastructure engineer
exploring the lower layers of the systems
I normally work with.

Historical entries are reconstructed from
development notes and recorded conversations.
Experimental results are kept separate from
hypotheses and unverified assumptions.

## Chapters

1. [The Forgotten iPad: Well, That Escalated Quickly](docs/origin-story.md)

## Credits

This journey builds upon the work of Orchard Linux,
Asahi Linux, HoolockLinux, Mesa, Phosh, and the
wider open-source community.

## 2026-12-19 — The Damn Thing Compiles

Ported the experimental resident EL3 PSCI implementation
to the current m1n1 tree and completed the ARM64 build.

The compiler is happy. The iPad has not been consulted yet.

[Full research notes](docs/research/2026-12-19-psci-build.md)

## 2026-12-19 — DFU Was Not the Actual Problem

A closer look at the Orchard runtime log revealed
that the device was correctly detected in DFU mode.

Palera1n progressed through the checkm8 reset,
setup and trigger stages and sent the Pongo image.

The device subsequently appeared in Recovery mode
instead of the expected Pongo environment.

There is still no evidence that our experimental
m1n1 code executed.

The next test uses the iBSS route with the
custom Mach-O build to isolate the boot transport.

No reason to rewrite the damn bootloader
before we have actually managed to execute it.

## 2026-12-19 — Holy Shit, Our Bootloader Actually Boots

After the unsuccessful Pongo boot attempts, I switched
to the iBSS route and used the custom Mach-O build.

This time, the entire boot sequence completed:

- BootROM entry through gaster
- Patched iBSS
- Patched iBEC
- Device tree and trust cache transfer
- Custom m1n1 execution
- USB proxy available

Total execution time: 32.6 seconds.
Device work: 11.1 seconds.

Experimental m1n1 commit: 6b82901c.

The custom bootloader now runs on physical Apple A8 hardware.

PSCI remains disabled. No Linux payload was launched.
Initial EL3 entry and resident PSCI are still unverified.

Apparently, the compiler wasn't lying after all.

Next step: interrogate the running bootloader and find
out which exception level Apple actually handed us.

## 2026-12-19 — Holy Shit, We Have EL3

Initial EL3 entry confirmed on Apple A8 J96.

Startup diagnostics and live RAM inspection agree.
The custom m1n1 bootloader entered at EL3 and
subsequently continued execution at EL1.

This is no longer just a successful compilation.
We have a measurable hardware result.

[Full experimental report](docs/research/2026-12-19-el3-confirmed.md)

## 2026-12-19 — Flipping the PSCI Switch

Live PSCI activation succeeded on physical Apple A8 J96.

Called psci_configure("1") directly through the m1n1
USB proxy, using symbols from the matching ELF.

    Initial EL3 flag: 1
    EL3 available:    1
    PSCI requested:   1
    PSCI active:      True

The independent memory inspector confirmed the change.

No reboot. No NAND writes. No CPU lifecycle operations.

The switch is on. Now let's see if the damn thing
actually answers an SMC call.

PSCI activation is confirmed; EL3 service execution
and Linux CPU lifecycle support remain unverified.

## 2026-12-19 — Hello From EL3

Our first real SMC round trip succeeded on Apple A8.

PSCI_VERSION returned 0x00010000.
The USB proxy survived and remained responsive.

We now have a working discovery call into our own
resident EL3 handler on physical J96 hardware.

Next: let Linux talk to it.

[Experimental report](docs/research/2026-12-19-smc-confirmed.md)

## 2026-12-19 — Linux Finally Talks to EL3

Linux booted with our experimental PSCI firmware.
Both Apple A8 cores are online, using PSCI.

The entire test environment runs from RAM.
No NAND filesystems are mounted.

Next: CPU hotplug and kexec.

[Research report](docs/research/2026-12-19-linux-psci.md)

## 2026-12-19 — Holy Shit, It Rebooted

Successful RAM-to-RAM kexec on Apple A8 J96.

Stage 2 appeared on USB approximately 2.69 seconds
after Stage 1 disconnected.

No new DFU session. No host payload reload.

[Research report](docs/research/2026-12-19-kexec-success.md)

## 2026-12-19 — Apparently, EL3 Is Here to Stay

Six successful CPU hotplug cycles after RAM-to-RAM kexec.

The resident EL3 PSCI monitor remains operational
after Linux kernel replacement.

[Research report](docs/research/2026-12-19-post-kexec-hotplug.md)
