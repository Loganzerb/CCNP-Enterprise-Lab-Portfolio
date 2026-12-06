# BGP routing policy

I built a loopback-based iBGP full mesh across the enterprise and eBGP adjacencies to the branch and simulated provider. I used the lab to compare inbound path selection with outbound advertisements, then retained a prefix filter toward the branch.

**Status** · Complete in the lab record. The latest checkpoint retains the R2 outbound filter. Weight, local preference, AS-path prepending, and MED were temporary exercises.

## Lab design

![Enterprise AS 65000 iBGP mesh with two external BGP sessions and the R2 outbound campus-only filter toward R4](topology.svg)

Engineering diagram based on the saved CML configuration. [Topology PNG](topology.png) · [Project overview](../../README.md)

| Relationship | Saved endpoints |
|---|---|
| AS 65000 iBGP full mesh | R1 `1.1.1.1`, R2 `2.2.2.2`, and R3 `3.3.3.3`, all sourced from Loopback0 |
| AS 65000 ↔ AS 65100 | R2 Gi0/1 `198.51.100.1` ↔ R4 Gi0/0 `198.51.100.2` |
| AS 65000 ↔ AS 65200 | R3 Gi0/1 `203.0.113.1` ↔ R5 Gi0/0 `203.0.113.2` |

The OSPF underlay supplies loopback reachability. R2 and R3 set `next-hop-self` toward their iBGP peers. The R4–R5 physical interconnect is present in the checkpoint without BGP peering.

## Configuration and design decisions

R2 applies `FILTER-OUT` to the R4 neighbor in the IPv4 address family. The route map permits the exact campus `10.30.10.0/24` prefix. Other candidate advertisements fail the permitted match. This keeps the session established while constraining what it advertises.

**Selected implementation example checked against the saved R2 policy and attachment.** The example assumes the existing eBGP session.

```cisco
ip prefix-list CAMPUS-ONLY seq 10 permit 10.30.10.0/24
route-map FILTER-OUT permit 10
 match ip address prefix-list CAMPUS-ONLY

router bgp 65000
 address-family ipv4
  neighbor 198.51.100.2 route-map FILTER-OUT out
```

## Verification and reported results

| Exercise | Recorded result | What it establishes |
|---|---|---|
| Cisco weight | Weight 500 changed R1's best BGP path toward R3. | A local selection change on R1. |
| Local preference | Local preference 200 changed R1's best BGP path toward R3. | The BGP preference changed in the R1 test. |
| AS-path prepending | R4 saw four instances of AS 65000 in the path. | The received AS-path attribute changed. |
| MED | R4 received MED 50. | The receipt of the advertised attribute. |
| Outbound prefix filter | The R2–R4 session stayed Established. R4's received prefixes dropped to one, `10.30.10.0/24`. Its BGP route for `2.2.2.2/32` was withdrawn. | The route policy changed advertisements without taking the peer down. |

Use `show ip bgp summary` to check peer state. Inspect prefixes with `show ip bgp` and use `show ip bgp neighbors 198.51.100.2 advertised-routes` on R2 to check the outbound selection. The table records historical test observations.

## Troubleshooting and limits

A BGP best path can differ from the installed route. Connected or OSPF paths may take precedence for the same prefix, particularly over an iBGP candidate. Compare `show ip bgp`, `show ip bgp rib-failure`, `show ip route`, and `show ip cef` before attributing forwarding to a BGP policy change. Prepending and MED were observed as received attribute changes. Competitive external-path choice, resulting traffic steering, and fresh CML replay remain unverified.

[Dual-stack OSPF underlay](../ospfv2-ospfv3/README.md) · [Historical NAT/PAT trials](../nat-pat/README.md)
