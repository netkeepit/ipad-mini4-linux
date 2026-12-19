# Experimental patches

This directory contains actual source modifications
developed during the iPad mini 4 Linux bring-up.

These are research patches, not production-ready fixes.

## Mesa / PowerVR

- `0001-a8-dmabuf-mmap.patch`
  Experimental mmap fallback for imported DMA-BUF
  buffer objects.

- `0002-g5p-layout-experimental.patch`
  Experimental PowerVR G5P architecture and
  memory layout modifications.

## Linux kernel

- `0001-asp-shutdown-experimental.patch`
  Investigation of Apple ASP storage controller
  shutdown handling during kexec.

  Not validated. Warm reboot remains unresolved.

## Phosh

- `0001-ipad-builtin-display.patch`
  Experimental built-in display detection.

## Reproducibility

See [upstream revisions](../docs/upstream-revisions.md)
for the source versions used during development.

The Mesa patches are intended to be applied sequentially.

All modifications retain the licensing requirements
of their respective upstream projects.
