# RT-03 — Recursive Next-Hop Resolution

![Corrected topology illustration](topology.svg)

[High-resolution PNG](topology.png)

## Ticket
Investigate R2; restore intended forwarding to `172.16.30.0/24` and preserve routing adjacencies.

Import [initial.yaml](initial.yaml) in CML before reading the solution.

## Diagnosis and resolution
Outbound EXPORT policy set an unreachable next hop 192.0.2.99.

Detach EXPORT from neighbor 1.1.1.1; retain next-hop-self and unused policy.

[Corrected YAML](corrected.yaml) · [Verification evidence](verification.md)

## Assessment
First attempt 20/20; after review 20/20; practical 15/15; assistance H1.

Corrected YAML reconstructed from observed changes, not a native export or independently boot-tested.
