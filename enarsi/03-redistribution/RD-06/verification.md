# RD-06 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R2 `APPROVED` | Sequence 10 permits `172.16.10.0/24`. Sequence 20 permits `172.16.11.0/24`. |
| R3 route to `172.16.30.0/24` | Absent from the IP routing table and EIGRP topology table. |
| Loopback reachability | R3 to 172.16.10.1 and 172.16.11.1 each returned 5/5. R1 to 172.16.20.1 from 172.16.10.1 returned 5/5. R3 to 172.16.30.1 returned 0/5 as intended. |

The route map implicitly denies OSPF routes that do not match the approved prefix list. There is no change to EIGRP-to-OSPF redistribution.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
