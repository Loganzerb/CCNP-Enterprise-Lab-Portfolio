# RF-05 — Verification

The learner supplied the following R1 CLI results during the practice session.

| Check | Recorded result |
| --- | --- |
| Route map and prefix list | `ROUTE-FILTER deny 10` matched `BLOCK-PREFIX`, whose only entry permitted `172.16.30.0/24`. Sequence 20 was an unconditional permit. |
| EIGRP attachment | `show running-config \| section router eigrp` showed the route map applied inbound on GigabitEthernet0/0 under EIGRP 100. |
| Neighbor | `show ip eigrp neighbors` showed `10.12.12.2` on Gi0/0 with queue count 0. |
| Routing table | R1 installed `2.2.2.2/32`, `172.16.10.0/24`, and `172.16.20.0/24` via `10.12.12.2`. The lookup for `172.16.30.0` returned `% Subnet not in table`. |

Each ping originated from R1 Loopback0 (`1.1.1.1`).

| Destination | Replies | Policy path |
| --- | ---: | --- |
| `2.2.2.2` | 5/5 | Sequence 20 |
| `172.16.10.1` | 5/5 | Sequence 20 |
| `172.16.20.1` | 5/5 | Sequence 20 |
| `172.16.30.1` | 0/5 | Expected for the route denied at sequence 10 |

The session established the running policy. Persistence after reload and boot of the reconstructed [corrected YAML](corrected.yaml) remain unconfirmed.
