# RD-05 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R2 route to `172.16.10.0/24` | OSPF owns the installed route after removing the static. |
| R3 route to `172.16.10.0/24` | `D EX [170/51456]` via R2. |
| R1 route to `172.16.20.0/24` | `O E2 [110/20]` via R2. |
| Loopback reachability | R1 to R3 and R3 to R1 each returned 5/5 using the loopback source. |

The source protocol must own an eligible route in the RIB for this redistribution statement to export it. An OSPF advertisement alone does not establish RIB ownership.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
