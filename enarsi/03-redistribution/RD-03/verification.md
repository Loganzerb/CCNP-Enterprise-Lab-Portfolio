# RD-03 — Verification

## Two advertisements, one installed route

R1's complete `show ip ospf database external 172.16.20.0` output contained two Type 5 LSAs for `172.16.20.0/24`. Both carried forwarding address `0.0.0.0`, so the internal cost is measured to the advertising ASBR.

| Advertising router | Internal cost from R1 (design) | Type and external metric (observed) | E1 total (calculated) |
| --- | ---: | --- | ---: |
| R2 · `2.2.2.2` | 10 | E1, 30 | **40** |
| R3 · `3.3.3.3` | 100 | E1, 20 | **120** |

R1's `show ip route 172.16.20.0` confirmed `O E1 [110/40]` via `10.12.12.2`, from `2.2.2.2` on Gi0/0. The installed metric of 40 was observed directly. The internal costs come from R1's interface configuration in the YAML. No separate live interface-cost output was recorded.

## Configuration and neighbors

| Device and check | Recorded result |
| --- | --- |
| R2 running configuration, OSPF 10 | `redistribute eigrp 100 metric 30 metric-type 1 subnets` |
| R1 `show ip ospf neighbor` | R2 (`2.2.2.2` at `10.12.12.2`) was FULL/DR on Gi0/0. R3 (`3.3.3.3` at `10.13.13.2`) was FULL/DR on Gi0/1. |
| R2 `show ip ospf neighbor` | R1 (`1.1.1.1` at `10.12.12.1`) was FULL/BDR on Gi0/0. |
| R2 `show ip eigrp neighbors` | R4 at `10.24.24.2` was present on Gi0/1, queue count 0. |

R3's EIGRP adjacency to R4 was not separately verified. Its E1 advertisement was verified from R1's LSDB. This exercise redistributes routes only from EIGRP to OSPF. A return route and end-to-end ping were outside the ticket.

The [corrected YAML](corrected.yaml) reconstructs the R2 command shown in the practice-session output. A live reimport remains untested. TFTP startup behavior remains unresolved.

[Drill overview](README.md)
