# ipad-mini4-linux
Native Debian on Apple A8 — GPU acceleration, hardware testing, and experimental kernel development.

# Native Linux on iPad mini 4

Experimental native Linux deployment and hardware
bring-up on the Apple A8 platform, based on Orchard Linux.

## Hardware

- Device: iPad mini 4 (A1538 / J96)
- SoC: Apple A8 (ARM64)
- GPU: PowerVR
- RAM: 2 GB
- Storage: 16 GB
- Display: 1536 × 2048

## Software

- Debian 13 (Trixie)
- Linux 7.3.0-rc1 Orchard kernel
- Phosh / Phoc / Wayland
- Custom Mesa 27.0.0-devel build
- Zink / PowerVR Vulkan driver

## Current progress

| Component | Status |
|---|---|
| Native Linux boot | Working via DFU |
| Wi-Fi | Working |
| Touchscreen | Working |
| Phosh desktop | Working |
| GPU acceleration | Experimental |
| Rear camera | Tested at 1080p / 30 FPS |
| Front camera | Tested |
| Microphones | Working |
| Speakers | Working |
| Accelerometer | Detected |
| Warm reboot (kexec) | Under development |

## Current research

Investigating Linux-to-Linux warm reboot without
an external computer.

The current experiment focuses on the Apple ANS1
storage driver and its shutdown procedure.

The proposed kernel modification is experimental
and has not yet been validated.

## Credits

This project builds upon the work of Orchard Linux,
HoolockLinux, Mesa, Phosh and the Linux kernel community.

- https://github.com/OrchardLinux/orchard
- https://github.com/OrchardLinux/linux

## Author

Artur — Linux and Network Infrastructure Engineer

Website: https://artur.la

## Motivation

The goal of this project is to repurpose an aging
iPad mini 4 into a dedicated business and infrastructure
management dashboard running native Linux.

The tablet will operate as a lightweight client
connected to my private infrastructure through a VPN,
while resource-intensive processing will be handled
by remote servers.

## Planned Features

- Centralized business and infrastructure dashboard.
- Real-time monitoring of connected customer sites.
- Remote collection and visualization of network metrics.
- Wi-Fi surveying and coverage mapping using tablet
  sensor data and server-side processing.
- Integration with my OrbitLife platform.
- Daily planning, task management, and scheduling.
- Secure access to internal services through a VPN.

## Architecture

The tablet serves as a portable interface and sensor
collection endpoint, while the backend infrastructure
handles data aggregation, analytics, visualization,
and storage.

## Engineering Journal

The technical documentation explains what works.

The engineering journal explains how I got there,
what went wrong, and why I kept digging.

- [Read the engineering journal](JOURNAL.md)
- [How it all started](docs/origin-story.md)

## Source Code and Research

This repository contains actual source modifications,
kernel configurations, and experimental environments.

- [Kernel configuration](configs/ipad-j96.config)
- [Experimental patches](patches/)
- [Upstream source revisions](docs/upstream-revisions.md)
- [RAM-only kexec experiment](experiments/asp-kexec-ram/)

Working features, experimental changes, and failed
approaches are documented separately.

The goal is reproducible engineering research,
not just a collection of screenshots showing
that Linux boots on an iPad.
