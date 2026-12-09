# RF-04 — Verification

The learner supplied the following R1 CLI results during the practice session.

| Check | Recorded result |
| --- | --- |
| `show ip prefix-list` | `ROUTE-FILTER` sequence 10 denied `172.16.30.0/24`. Sequence 20 permitted `0.0.0.0/0 le 32`. |
| `show ip protocols` | EIGRP AS 100 listed `ROUTE-FILTER` as the incoming update filter on GigabitEthernet0/0. |
| `show ip eigrp neighbors` | R1 saw `10.12.12.2` on Gi0/0 with queue count 0. |
| `show ip route eigrp` | R1 installed `2.2.2.2/32`, `172.16.10.0/24`, and `172.16.20.0/24` via `10.12.12.2`. |
| `show ip route 172.16.30.0` | IOS returned `% Subnet not in table`. |

Each ping originated from R1 Loopback0 (`1.1.1.1`).

| Destination | Replies | Interpretation |
| --- | ---: | --- |
| `2.2.2.2` | 5/5 | Peer loopback reachable |
| `172.16.10.1` | 5/5 | Permitted |
| `172.16.20.1` | 5/5 | Permitted |
| `172.16.30.1` | 0/5 | Expected for the filtered route |

The session established the running policy. Persistence after reload and boot of the reconstructed [corrected YAML](corrected.yaml) remain unconfirmed.
