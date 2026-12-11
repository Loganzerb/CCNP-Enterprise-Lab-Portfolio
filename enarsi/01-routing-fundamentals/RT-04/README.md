# RT-04 — Floating Static Routes

![Corrected topology illustration](topology.svg)

[High-resolution PNG](topology.png)

## Ticket
Investigate R1; restore intended forwarding to `172.16.40.0/24` and preserve routing adjacencies. Restore backup activation and recovery.

Import [initial.yaml](initial.yaml) in CML before reading the solution.

## Diagnosis and resolution
Static backup AD 255 made it ineligible for installation.

Replace AD 255 with 115.

[Corrected YAML](corrected.yaml) · [Verification evidence](verification.md)

## Assessment
First attempt 19/20; after review 20/20; practical 15/15; assistance H0.

Corrected YAML reconstructed from observed changes, not a native export or independently boot-tested.
