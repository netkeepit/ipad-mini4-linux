# Hello From EL3

Date: 2026-12-19
Hardware: Apple A8 T7000, iPad mini 4 J96

## Experiment

Execute PSCI_VERSION through a real SMC instruction
using our experimental m1n1 PSCI implementation.

Test source commit: 40adc7a

## Observed output

    Runtime base: 0x802004000
    SMC wrapper:  0x80200fb9c
    Calling PSCI_VERSION through SMC #0...
    Raw response: 0x0000000000010000
    PSCI version: 1.0
    SUCCESS: EL1 -> EL3 -> EL1 round trip
    USB proxy remains responsive

## Conclusion

The resident EL3 handler successfully processed
PSCI_VERSION and returned execution to EL1.

This is a verified hardware result, not a simulation
or a prediction based on source code.

CPU lifecycle operations, Linux integration and
warm reboot remain untested.

Apparently, the forgotten iPad has more interesting
things to say than its original operating system.
