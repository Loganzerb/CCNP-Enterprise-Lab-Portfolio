# OSPF inter-area summarization

I used the two Area 0 border routers to advertise IPv4 aggregates for branch and provider loopbacks. The lab verified summary propagation, suppression of component routes outside their source areas, and retained equal-cost paths where applicable.

**Status** · Partial coverage. IPv4 inter-area summarization complete. OSPFv3 summarization and route filtering intentionally skipped.

## Lab design

![OSPFv2 inter-area aggregation showing the R2 Area 10 summary and the R3 Area 20 summary entering Area 0](topology.svg)

Engineering diagram based on the saved CML configuration. [Topology PNG](topology.png) · [Project overview](../../README.md)

| ABR and attached area | Component IPv4 loopbacks | Configured aggregate toward Area 0 |
|---|---|---|
| R2, Area 10 with R4 | R4 Lo10 `10.31.40.1/32`, Lo11 `10.31.41.1/32`, Lo12 `10.31.42.1/32` | `10.31.40.0/22` |
| R3, Area 20 with R5 | R5 Lo10 `10.31.50.1/32`, Lo11 `10.31.51.1/32`, Lo12 `10.31.52.1/32` | `10.31.48.0/21` |

The Area 10 handoff is R2 Gi0/1 to R4 Gi0/0 on `198.51.100.0/30`. The Area 20 handoff is R3 Gi0/1 to R5 Gi0/0 on `203.0.113.0/30`. The aggregate represents covered prefixes between areas. Other routes from the same areas can still be advertised separately.

## Configuration and design decisions

Apply `area range` on the ABR for its attached source area. The components remain in the source area while the ABR advertises the covering prefix to other areas. Each range also covers some unused addresses, so check that the aggregate boundary matches the intended reachability.

**Selected implementation examples checked against the saved ABR configurations.**

| Device and process | Selected command |
|---|---|
| R2 under `router ospf 10` | `area 10 range 10.31.40.0 255.255.252.0` |
| R3 under `router ospf 10` | `area 20 range 10.31.48.0 255.255.248.0` |

## Verification and reported results

| Check | Example commands | Recorded result |
|---|---|---|
| Summary propagation | On R1, `show ip ospf database summary` and `show ip route ospf` | The two IPv4 summaries propagated. |
| Component visibility | Compare the source-area route table with R1's inter-area entries for the loopback /32s | Covered component routes were suppressed outside their areas. |
| Route choice | `show ip route <summary-address>` and `show ip cef <summary-address>` | ECMP remained available for applicable routes. The summary supplies no specific next-hop counts. |

The verification column contains suggested checks. The results come from the original session summary.

## Troubleshooting and limits

Check the installed summary and more-specific routes separately. A route lookup for a component address can return the aggregate and still show reachability. Use the actual route table and LSDB entries to determine which prefixes were advertised. IPv6 components remain separate from these IPv4 ranges. IPv6 summarization, route filtering, packet distribution across equal-cost paths, and fresh CML replay remain unverified.

[Dual-stack OSPF underlay](../ospfv2-ospfv3/README.md) · [BGP routing policy](../bgp-routing-policy/README.md)
