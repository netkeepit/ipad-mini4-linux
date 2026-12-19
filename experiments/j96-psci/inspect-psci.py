#!/usr/bin/env python3
"""Inspect live PSCI state through the m1n1 USB proxy."""

import os
import sys
import struct
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "orchard-m1n1"
ELF = ROOT / "builds/j96-psci-v1/m1n1.elf"

sys.path.insert(0, str(SOURCE / "proxyclient"))
os.environ.setdefault("M1N1DEVICE", "/dev/ttyACM0")

from m1n1.proxy import UartInterface, M1N1Proxy

symbols = {}

for line in subprocess.check_output(
    ["nm", "-n", str(ELF)], text=True
).splitlines():
    parts = line.split()
    if len(parts) == 3:
        symbols[parts[2]] = int(parts[0], 16)

required = [
    "_base",
    "_end",
    "psci_persist",
    "psci_mode",
    "psci_have_el3",
]

for name in required:
    if name not in symbols:
        raise RuntimeError(f"Missing ELF symbol: {name}")

iface = UartInterface()
p = M1N1Proxy(iface, debug=False)

p.nop()
base = p.get_base()

print(f"m1n1 runtime base: 0x{base:x}")

def address(name):
    return base + symbols[name] - symbols["_base"]

persist = iface.readmem(address("psci_persist"), 16)
reentry_flag, boot_el3 = struct.unpack("<QQ", persist)

mode = p.read32(address("psci_mode"))
have_el3 = iface.readmem(address("psci_have_el3"), 1)[0]

print()
print("===== LIVE PSCI STATE =====")
print(f"Reentry flag:       {reentry_flag}")
print(f"Initial EL3 flag:   {boot_el3}")
print(f"PSCI requested:     {mode}")
print(f"EL3 available:      {have_el3}")
print(f"PSCI active:        {bool(mode and have_el3)}")
print("===========================")

if boot_el3 == 1 and have_el3 == 1:
    print("EL3 entry recorded by the bootloader.")
elif boot_el3 == 0 and have_el3 == 0:
    print("No initial EL3 entry recorded.")
else:
    print("Unexpected state; further inspection required.")
