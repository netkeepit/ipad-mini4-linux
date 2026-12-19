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
