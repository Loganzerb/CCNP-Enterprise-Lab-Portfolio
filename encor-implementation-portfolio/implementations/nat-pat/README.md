# NAT and PAT

I tested four IPv4 source translation methods on R2 using one inside client. Each method passed its own five-packet connectivity test. The translation statements and temporary test routes were removed after the exercises. The inspected checkpoint contains no NAT commands.

**Status** · Complete. Historical exercise, cleaned up afterward.

## Lab design

![Historical R2 source translation scope showing PC1 on campus VLAN 10, the R2 inside and outside interfaces, and the four translation address choices](topology.svg)

Engineering diagram based on saved wiring and the historical translation roles. [Topology PNG](topology.png) · [Project overview](../../README.md)

| Role | Address or interface |
|---|---|
| Inside local | PC1 `10.30.10.100/24` on campus VLAN 10 |
| R2 inside | Gi0/0 `10.30.10.2/24` toward the switched campus |
| R2 outside | Gi0/1 `198.51.100.1/30` toward R4 Gi0/0 `198.51.100.2/30` |
| Return path | The record reports temporary test routes and their cleanup. Check reachability to the inside global addresses when planning a reproduction. |

The port and address mapping comes from the saved topology. The lab record identifies the NAT interface roles and client. The original remote ICMP destination and any intervening routing choices were not supplied.

## Configuration and design decisions

For a reproduction, designate R2 Gi0/0 as `ip nat inside` and Gi0/1 as `ip nat outside`. Match the inside client for dynamic methods and verify a return path to the chosen global addresses. Test each method separately so the observed translation belongs to that phase.

**Reconstructed examples from the recorded requirements.** `NAT-CLIENT` selects `10.30.10.100` with a standard ACL. The names are illustrative and `<POOL_MASK>` requires the mask for the test pool and return route.

| Method | Selected example |
|---|---|
| Static NAT | `ip nat inside source static 10.30.10.100 198.51.100.100` |
| Dynamic NAT | `ip nat pool DYNAMIC-LAB 198.51.100.100 198.51.100.110 netmask <POOL_MASK>` then `ip nat inside source list NAT-CLIENT pool DYNAMIC-LAB` |
| Interface overload | `ip nat inside source list NAT-CLIENT interface GigabitEthernet0/1 overload` |
| Pool overload | `ip nat pool PAT-LAB 198.51.100.100 198.51.100.100 netmask <POOL_MASK>` then `ip nat inside source list NAT-CLIENT pool PAT-LAB overload` |

Dynamic NAT took one of eleven addresses from its pool. Interface PAT reused the saved outside interface address. The pool PAT phase used the single configured address.

## Verification and reported results

| Phase | Inside global address or pool | ICMP replies |
|---|---|---:|
| Static NAT | `198.51.100.100` | 5/5 |
| Dynamic NAT | `198.51.100.100–198.51.100.110` | 5/5 |
| Interface overload PAT | `198.51.100.1` | 5/5 |
| Pool overload PAT | `198.51.100.100` | 5/5 |
| **Total** | Four separate tests | **20/20** |

The session summary records **40 NAT hits**, **40 CEF translated packets**, and **zero NAT misses**. These are reported counter values, with no original output supplied. For a future lab run, capture `show ip nat translations` and `show ip nat statistics` around each phase.

## Troubleshooting and limits

Check the inside/outside interface roles, the source selector, and the return route to the chosen inside global address. Read translation counters alongside the endpoint result to distinguish successful forwarding from an ACL match alone. One unsuccessful pool PAT attempt was excluded from practice scoring at the owner's request and replaced by a retry. The record supplies no cause for that attempt. The successful tests used one client, and simultaneous multi-client PAT and fresh replay remain untested.

[BGP routing policy](../bgp-routing-policy/README.md) · [Project overview](../../README.md)
