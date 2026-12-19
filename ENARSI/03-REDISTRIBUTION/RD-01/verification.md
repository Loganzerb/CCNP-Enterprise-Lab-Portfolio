# RD-01 — Verification

The following results come from the graded practice session. During diagnosis, `show ip route 172.16.10.0` on R2 showed the OSPF route at `[110/2]`. With only `redistribute ospf 10` configured under EIGRP, `show ip eigrp topology 172.16.10.0/24` returned no entry. The checks below followed the seed-metric correction.

## Routing and adjacencies

| Device and check | Recorded result |
| --- | --- |
| R2 running configuration, OSPF 10 | `redistribute eigrp 100 subnets` |
| R2 running configuration, EIGRP 100 | `redistribute ospf 10 metric 100000 100 255 1 1500` |
| R2 `show ip ospf neighbor` | R1, router ID `1.1.1.1` at `10.12.12.1`, was FULL/BDR on Gi0/0. |
| R2 `show ip eigrp neighbors` | R3 at `10.23.23.1` on Gi0/1 had queue count 0. |
| R1 `show ip route 172.16.20.0` | `172.16.20.0/24` was `O E2 [110/20]` via `10.12.12.2` on Gi0/0. |
| R1 `show ip ospf database external 172.16.20.0` | Type 5 LSA from `2.2.2.2`, metric type 2, external metric 20. |
| R3 `show ip route` | `172.16.10.0/24` was `D EX [170/51456]` via `10.23.23.2` on Gi0/0. R3 also showed its local `10.23.23.1/32` on the connected `10.23.23.0/30` link. |
| R3 `show ip eigrp topology 172.16.10.0/24` | Passive, one successor, feasible distance 51456, reported distance 51200, total delay 1010 µs. The external protocol was OSPF and the originating router was `2.2.2.2`. |

## Loopback reachability

| Router | Command | Replies |
| --- | --- | ---: |
| R1 | `ping 172.16.20.1 source 172.16.10.1` | 5/5 |
| R3 | `ping 172.16.10.1 source 172.16.20.1` | 5/5 |

The learner reported saving the lab. The [corrected YAML](corrected.yaml) was reconstructed from the verified running configuration. No live reimport or reload of that file was tested. The TFTP startup behavior remains unresolved.

[Drill overview](README.md)
