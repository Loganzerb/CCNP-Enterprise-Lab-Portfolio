# RT-05 — RIB and FIB

![Corrected topology illustration](topology.svg)

[High-resolution PNG](topology.png)

## Ticket
Investigate R1; restore intended forwarding to `172.16.50.0/24` and preserve routing adjacencies. Restore CEF operation.

Import [initial.yaml](initial.yaml) in CML before reading the solution.

## Diagnosis and resolution
IPv4 CEF was disabled.

Enable ip cef.

[Corrected YAML](corrected.yaml) · [Verification evidence](verification.md)

## Assessment
First attempt 17/20; after review 20/20; practical 15/15; assistance H0.

Corrected YAML reconstructed from observed changes, not a native export or independently boot-tested.
