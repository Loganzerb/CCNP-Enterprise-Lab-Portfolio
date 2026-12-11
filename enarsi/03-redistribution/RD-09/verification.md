# RD-09 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R1 route to `172.16.20.0/24` | `O E1 [110/30]` via `10.12.12.2`, tag 420. |
| R1 Type 5 LSDB | Both ASBRs advertised type 1, external metric 20, tag 420. |
| R4 route to `172.16.10.0/24` | `D EX [170/51456]`, tag 310, two successors (`10.24.24.1` and `10.34.34.1`). |
| R4 route to `172.16.30.0/24` | Absent from the IP routing table and EIGRP topology table. |
| R1 to R4 approved | `ping 172.16.20.1 source 172.16.10.1` returned 5/5. |
| R4 to R1 approved | `ping 172.16.10.1 source 172.16.20.1` returned 5/5. |
| R4 to R1 restricted | `ping 172.16.30.1 source 172.16.20.1` returned 0/5 as intended. |

The graded theory checkpoint earned 0/5. It required placing the deny for returning routes before the approved-prefix permit. Follow-up reinforcement was unsuccessful and deferred, with no additional credit.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
