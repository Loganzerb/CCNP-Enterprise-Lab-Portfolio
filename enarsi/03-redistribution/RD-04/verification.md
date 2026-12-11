# RD-04 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R1 route to `172.16.20.0/24` | `O E2 [110/20]` via `10.12.12.2`. |
| R1 Type 5 LSDB | ASBRs `2.2.2.2` and `3.3.3.3` both advertised type 2, external metric 20. |
| R1 forwarding metric | 10 via R2. The R1-to-R3 interface cost is 100 in the design. |

For equal E2 external metrics, OSPF uses internal cost to the forwarding address, or to the ASBR when the forwarding address is zero. The installed E2 metric stays at 20. The lab uses one-way redistribution.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
