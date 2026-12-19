#!/usr/bin/env python3
"""Enable experimental PSCI in the running J96 m1n1."""

import os
import sys
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ELF = ROOT / "builds/j96-psci-v1/m1n1.elf"

sys.path.insert(
    0, str(ROOT / "orchard-m1n1/proxyclient")
)

os.environ.setdefault("M1N1DEVICE", "/dev/ttyACM0")

from m1n1.proxy import UartInterface, M1N1Proxy

symbols = {}

for line in subprocess.check_output(
    ["nm", "-n", str(ELF)], text=True
).splitlines():
    parts = line.split()
    if len(parts) == 3:
        symbols[parts[2]] = int(parts[0], 16)

iface = UartInterface()
p = M1N1Proxy(iface, debug=False)

p.nop()
base = p.get_base()

def addr(name):
    return base + symbols[name] - symbols["_base"]

def state():
    reentry, boot_el3 = struct.unpack(
        "<QQ", iface.readmem(addr("psci_persist"), 16)
    )

    return {
        "reentry": reentry,
        "boot_el3": boot_el3,
        "mode": p.read32(addr("psci_mode")),
        "have_el3": p.read8(addr("psci_have_el3")),
    }

before = state()

print(f"Runtime base: 0x{base:x}")
print("Before:", before)

if before["boot_el3"] != 1 or before["have_el3"] != 1:
    raise RuntimeError("EL3 not confirmed; refusing activation")

if before["mode"] not in (0, 1):
    raise RuntimeError("Unexpected PSCI state")

if before["mode"] == 0:
    arg = p.malloc(16)

    if not arg:
        raise RuntimeError("Allocation failed")

    try:
        iface.writemem(arg, b"1\x00")
        print("Calling psci_configure('1')...")
        p.call(addr("psci_configure"), arg)
    finally:
        p.free(arg)

after = state()

print("After:", after)

active = p.call(addr("psci_active"))

print(f"psci_active() = {active}")

if after["mode"] != 1 or active != 1:
    raise RuntimeError("PSCI activation not confirmed")

print("SUCCESS: experimental PSCI enabled")
print("No CPU lifecycle operations attempted.")
