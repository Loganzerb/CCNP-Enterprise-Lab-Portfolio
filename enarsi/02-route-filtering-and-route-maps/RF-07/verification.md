# RF-07 — Verification

During the practice session, R1's `show route-map` and BGP running configuration showed `IMPORT` inbound on `10.12.12.2`, with deny sequence 5, selective permit sequence 10 and unconditional permit sequence 20. The eBGP summary showed remote AS 65002, three accepted prefixes, and input and output queues of zero.

| R2 advertisement | R1 detailed BGP result | R1 routing table | Ping from R1 Lo0 (`1.1.1.1`) |
|---|---|---|---|
| `2.2.2.2/32` | Best external path, local preference 100 | Via `10.12.12.2` | `2.2.2.2` · 5/5 |
| `172.16.10.0/24` | Best external path, local preference 100 | Via `10.12.12.2` | `172.16.10.1` · 5/5 |
| `172.16.20.0/24` | Best external path, local preference 200 | Via `10.12.12.2` | `172.16.20.1` · 5/5 |
| `172.16.30.0/24` | `% Network not in table` | `% Subnet not in table` | `172.16.30.1` · 0/5, intentional |

R1's full BGP table also included its locally originated `1.1.1.1/32`. That accounts for the fourth table entry while the neighbor summary reported three received prefixes. The blocked prefix was absent from both BGP and the IP routing table, which explains the expected ping failure.

Both nodes in the original YAML include `no service config`, `no ip domain lookup`, and console `logging synchronous`. The initial TFTP delay discussed during RF-06 remains unresolved. RF-07 has no recorded save or corrected-file boot test.

[Drill and policy repair](README.md)
