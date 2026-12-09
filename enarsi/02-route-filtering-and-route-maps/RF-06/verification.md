# RF-06 — Verification

The practice-session CLI shows three distinct states on R1. With sequence 10 referencing `PREFFERED`, all four received paths showed local preference 200. After the reference was fixed and sequence 20 was missing, the neighbor summary showed one accepted prefix. Restoring the unconditional permit and refreshing inbound policy brought the accepted count back to four.

## Final BGP and forwarding results

`show ip bgp summary` showed four prefixes from `10.12.12.2` in AS 65002 and input/output queues of 0. Individual `show ip bgp` lookups confirmed each preference. `show ip route bgp` showed all four routes via the same neighbor. Each ping used R1 Loopback0 (`1.1.1.1`) as its source.

| Received prefix | Local preference | Ping destination | Replies |
| --- | ---: | --- | ---: |
| `2.2.2.2/32` | 100 | `2.2.2.2` | 5/5 |
| `172.16.10.0/24` | 100 | `172.16.10.1` | 5/5 |
| `172.16.20.0/24` | 200 | `172.16.20.1` | 5/5 |
| `172.16.30.0/24` | 100 | `172.16.30.1` | 5/5 |

## Startup observations

Both routers' supplied configurations contain `no service config`, `no ip domain lookup`, and `logging synchronous` under `line con 0`. Initial startup on R1 still produced broadcast TFTP timeouts before the bootstrap configuration was applied. An earlier diagnostic reload from saved configuration read NVRAM and showed no TFTP timeouts in the supplied log. The initial-boot delay remains unresolved.

That reload preceded the routing-policy exercise. The final running policy has session CLI evidence. A save and reload of that final policy and a boot of the reconstructed [corrected YAML](corrected.yaml) remain unconfirmed. The 20/20 guided outcome represents the same practice session.
