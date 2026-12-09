# RF-02 — Verification

The following results summarize R1's CLI output from the graded CML session.

## Policy and adjacency

`show ip prefix-list` displayed the exact `172.16.30.0/24` deny at sequence 10 and `permit 0.0.0.0/0 le 32` at sequence 20. The EIGRP configuration applied the list inbound on GigabitEthernet0/0.

`show ip eigrp neighbors` showed neighbor `10.12.12.2` on Gi0/0 in AS 100, with an uptime of `00:07:40` and zero packets in the queue.

## Routing table and reachability

R1 installed the permitted EIGRP routes via `10.12.12.2`. All pings below used the Loopback0 source `1.1.1.1`.

| Prefix advertised by R2 | R1 routing table | Ping destination | Replies |
|---|---|---|---|
| `2.2.2.2/32` | Installed | `2.2.2.2` | 5/5 |
| `172.16.10.0/24` | Installed | `172.16.10.1` | 5/5 |
| `172.16.20.0/24` | Installed | `172.16.20.1` | 5/5 |
| `172.16.30.0/24` | Filtered | `172.16.30.1` | 0/5 (expected) |

R1 returned `% Subnet not in table` for `show ip route 172.16.30.0`. With no gateway of last resort, the failed .30 probe was the intended result.

## File provenance

[Initial YAML](initial.yaml) matches the original downloaded drill byte for byte. [Corrected YAML](corrected.yaml) reconstructs the observed R1 configuration. A native corrected export, confirmation that the correction survived a reload, and a boot test of the reconstructed file are unavailable.
