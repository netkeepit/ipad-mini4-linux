# The Damn Thing Compiles. Now Let's See If It Boots.

December 19, 2026

Getting Linux running on an iPad was apparently not enough.
Now I want the damn thing to reboot without another USB session.

The next rabbit hole is resident EL3 firmware and PSCI.

## What I did

- Ported Berkay Kosebay's experimental PSCI implementation
  to the current Orchard m1n1 source tree.
- Adapted conflicting code while preserving ARM32 compatibility guards.
- Added diagnostics to distinguish the initial exception level
  from the current execution level.
- Built an isolated Debian Bookworm toolchain using Podman.
- Resolved Cargo cache permissions without building as host root.
- Successfully compiled and linked the ARM64 bootloader.
- Inspected ELF symbols and resident memory layout.

## Build environment

- LLVM / Clang 19.1.7
- Rust 1.90.0
- Cargo 1.90.0
- Target: AArch64
- Device: iPad mini 4, J96, Apple A8 / T7000

## Source code

https://github.com/netkeepit/m1n1/tree/j96-psci-experimental

Commit: 6b82901c52c5eb2c3bc6dcd0b3069a437239298c

## What is actually confirmed

The bootloader compiles and links.
PSCI symbols and diagnostic strings are present.
The inspected PSCI data and stack symbols are located
inside the bootloader's reserved image range.

## What is not confirmed

- Initial EL3 entry on the J96.
- Resident EL3 execution after Linux handoff.
- CPU hotplug through PSCI.
- Warm reboot through kexec.
- ARM32 build compatibility.

No hardware validation of this experimental build yet.

Compiling firmware is one thing.
Convincing Apple hardware to cooperate is another.
