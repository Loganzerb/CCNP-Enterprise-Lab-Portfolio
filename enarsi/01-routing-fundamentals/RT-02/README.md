# RT-02 — Longest Prefix Match

![Corrected topology illustration](topology.svg)

[High-resolution PNG](topology.png)

## Ticket
Investigate R1; restore intended forwarding to `172.16.20.0/24` and preserve routing adjacencies.

Import [initial.yaml](initial.yaml) in CML before reading the solution.

## Diagnosis and resolution
Static /25 via Null0 with AD 240 matched the destination more specifically than OSPF /24.

Remove static /25.

[Corrected YAML](corrected.yaml) · [Verification evidence](verification.md)

## Assessment
First attempt 20/20; after review 20/20; practical 15/15; assistance H0.

Corrected YAML reconstructed from observed changes, not a native export or independently boot-tested.
