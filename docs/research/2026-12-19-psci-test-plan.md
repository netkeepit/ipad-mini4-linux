# One Damn Variable at a Time

## Objective

Determine whether the experimental m1n1 build can start
on the Apple A8 J96 and report its initial exception level.

## Test sequence

1. Verify the saved bootloader checksums.
2. Inspect the existing Orchard boot configuration.
3. Start the experimental loader without Linux.
4. Keep PSCI disabled during the baseline test.
5. Verify USB proxy availability and boot diagnostics.
6. Prepare a separate RAM-only Linux test.

## Safety boundaries

- No NAND writes.
- No auxiliary ASP namespace modifications.
- No CPU hotplug until EL3 availability is confirmed.
- Preserve the original working boot environment.

## Status

ARM64 compilation and linking: successful.
Hardware validation: pending.

Debugging one subsystem at a time is considerably
less painful than debugging the entire damn tablet.
