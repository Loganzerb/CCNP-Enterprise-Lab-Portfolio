# RD-02 — Verification

## Routing and adjacencies

| Device and check | Recorded result |
| --- | --- |
| R2 running configuration, EIGRP 100 | `redistribute ospf 10 metric 100000 200 255 1 1500` |
| R2 `show ip eigrp neighbors` | R3 at `10.23.23.1` on Gi0/1, queue count 0. |
| R2 `show ip ospf neighbor` | R1, router ID `1.1.1.1` at `10.12.12.1`, was FULL/BDR on Gi0/0. |
| R3 `show ip route 172.16.10.0` | `172.16.10.0/24` was `D EX [170/77056]` via `10.23.23.2` on Gi0/0. |
| R3 `show ip eigrp topology 172.16.10.0/24` | Passive, one successor. Composite metric `(77056/76800)`, total delay 2010 µs and minimum bandwidth 100000 kb/s. External protocol OSPF, originating router `2.2.2.2`. |
| R1 `show ip route 172.16.20.0` | `172.16.20.0/24` remained `O E2 [110/20]` via `10.12.12.2` on Gi0/0. |

### Reading the two EIGRP distances

With classic default K-values, the bandwidth term is `10000000 / 100000 = 100`. R2 advertises `256 × (100 + 200) = 76800`, the reported distance at R3. R3 has 201 units of total delay (2010 µs), giving `256 × (100 + 201) = 77056`. This matches both the feasible distance in the topology table and the route metric in the RIB.

## Loopback reachability

| Router | Command | Replies |
| --- | --- | ---: |
| R1 | `ping 172.16.20.1 source 172.16.10.1` | 5/5 |
| R3 | `ping 172.16.10.1 source 172.16.20.1` | 5/5 |

These results were recorded in the practice session. The [corrected YAML](corrected.yaml) is a reconstruction of the verified running change. A live reimport remains untested. TFTP startup behavior remains unresolved.

[Drill overview](README.md)
