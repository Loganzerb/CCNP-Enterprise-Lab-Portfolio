# RD-07 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R1 route to `172.16.20.0/24` | `O E2 [110/20]` via R2. |
| R3 route to `172.16.10.0/24` | `D EX [170/51456]` via R2. |
| Loopback reachability | R1 to R3 and R3 to R1 each returned 5/5 using the loopback source. |

Separate statements in the destination routing processes control each direction. The default OSPF external type is E2 for this redistribution.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
