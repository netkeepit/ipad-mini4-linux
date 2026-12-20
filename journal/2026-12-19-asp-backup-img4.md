# December 19, 2026 — Ten Namespaces, Zero Excuses

## Objective

Preserve the original ASP storage contents before
investigating autonomous Linux boot on Apple A8.

## Verified results

- All ten ASP namespaces successfully acquired.
- SHA256 verification passed for all ten images.
- User Area size: exactly 16,000,000,000 bytes.
- Average transfer speed: 16.3 MiB/s.
- Acquisition performed from RAM-only Linux Stage 2.
- Read-only IMG4 scanner implemented and published.

## Firmware layout observations

Namespace 2 contains an IMG4 container of type illb.

Namespace 3 contains ten consecutive IMG4 containers:

ibot, logo, bat1, dtre, glyP, bat0, chg0,
batF, chg1, recm.

The bootloader version is iBoot-7459.140.15.

The detected containers are stored consecutively,
without apparent block-aligned padding between them.

## Working hypothesis

Investigate how the original boot chain discovers
its next-stage boot objects.

Boot object discovery and cryptographic acceptance
must be treated as separate mechanisms.

## Engineering constraints

Backup integrity is verified.
Full restoration capability is not yet established.

No writes to auxiliary ASP namespaces.
No proprietary firmware or device identifiers
will be published.

## Engineering notes

Apparently, a 2015 tablet needed a persistent EL3
monitor, two Linux kernels, a custom USB gadget,
and sixteen gigabytes of forensic curiosity.

All because plugging in a USB cable every time
we want to boot Linux is unacceptable.

The NAND is backed up.
The curiosity is not.
