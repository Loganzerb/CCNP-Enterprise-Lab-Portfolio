# RT-01 — Administrative Distance

![Corrected topology illustration](topology.svg)

[High-resolution PNG](topology.png)

## Ticket
Investigate R1; restore intended forwarding to `172.16.10.0/24` and preserve routing adjacencies. Restore backup activation and recovery.

Import [initial.yaml](initial.yaml) in CML before reading the solution.

## Diagnosis and resolution
Static /24 with AD 5 displaced OSPF AD 110.

Replace static AD 5 with 115.

[Corrected YAML](corrected.yaml) · [Verification evidence](verification.md)

## Assessment
First attempt 20/20; after review 20/20; practical 15/15; assistance H0.

Corrected YAML reconstructed from observed changes, not a native export or independently boot-tested.
