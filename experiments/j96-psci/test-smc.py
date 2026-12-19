#!/usr/bin/env python3
"""Test PSCI discovery through a real EL1-to-EL3 SMC."""

import os
import sys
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

mode = p.read32(addr("psci_mode"))
have_el3 = p.read8(addr("psci_have_el3"))

if mode != 1 or have_el3 != 1:
    raise RuntimeError("PSCI is not active")

print(f"Runtime base: 0x{base:x}")
print(f"SMC wrapper:  0x{addr('psci_smc'):x}")
print("Calling PSCI_VERSION through SMC #0...", flush=True)

result = p.call(
    addr("psci_smc"),
    0x84000000, 0, 0, 0
)

print(f"Raw response: 0x{result:016x}")

if result != 0x00010000:
    raise RuntimeError("Unexpected PSCI_VERSION response")

print(f"PSCI version: {result >> 16}.{result & 0xffff}")
p.nop()

print("SUCCESS: EL1 -> EL3 -> EL1 round trip")
print("USB proxy remains responsive")
