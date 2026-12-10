# ENARSI Troubleshooting Portfolio

Focused Cisco Modeling Labs (CML) scenarios that document fault isolation, corrective action, and verification. Each technology section has its own drill index, topology diagrams, lab files, and evidence.

| Section | Focus | Results |
|---|---|---|
| [01 — Routing Fundamentals](01-routing-fundamentals/README.md) | Administrative distance, longest prefix match, recursive next-hop resolution, floating statics, RIB/FIB, and integrated troubleshooting | [Section performance dashboard](01-routing-fundamentals/performance.md) |
| [02 — Route Filtering and Route Maps](02-route-filtering-and-route-maps/README.md) | EIGRP inbound filtering and eBGP import policy, including selective local preference and prefix rejection | [Section performance dashboard](02-route-filtering-and-route-maps/performance.md) |
| [03 — Redistribution](03-redistribution/README.md) | OSPF and EIGRP redistribution in both directions, EIGRP seed delay, and OSPF E1 path selection | [Section performance dashboard · 3 of 9 complete](03-redistribution/performance.md) |

Across 16 completed drills, the cumulative score is **281/305 (92.1%)**. Sections 01 and 02 contributed **236/260** on first attempt and reached **260/260** after guided review. Section 03 contributed **45/45** under its revised 15-point rubric. RD-04 through RD-09 are pending.

## Coverage matrix

| Skill | Drill evidence | What the session checked |
|---|---|---|
| Route selection and forwarding | [Section 01 drill index](01-routing-fundamentals/README.md) | Competing routes, longest prefix match, recursive next hops, floating statics and RIB/FIB behavior |
| Standard ACL as an EIGRP route filter | [RF-01](02-route-filtering-and-route-maps/RF-01/verification.md) | Which networks R1 installed after correcting the denied subnet |
| Prefix-list matching | [RF-02](02-route-filtering-and-route-maps/RF-02/verification.md) · [RF-03](02-route-filtering-and-route-maps/RF-03/verification.md) | Exact prefix length, inclusive length ranges and the effect of the base prefix |
| Distribute-list direction | [RF-04](02-route-filtering-and-route-maps/RF-04/verification.md) | The incoming update filter, EIGRP adjacency and resulting RIB on R1 |
| Route-map sequencing and implicit deny | [RF-05](02-route-filtering-and-route-maps/RF-05/verification.md) | Rejection of the selected route and reachability of the other destinations |
| Selective BGP local preference | [RF-06](02-route-filtering-and-route-maps/RF-06/verification.md) | Four accepted routes after a soft inbound refresh, with local preference 200 on one |
| Combined eBGP import policy | [RF-07](02-route-filtering-and-route-maps/RF-07/verification.md) | Three accepted routes, one elevated preference and one intentionally unreachable prefix |
| Mutual redistribution | [RD-01](03-redistribution/RD-01/verification.md) | OSPF E2 and EIGRP external routes on opposite sides of R2, with sourced pings in both directions |
| EIGRP external metric | [RD-02](03-redistribution/RD-02/verification.md) | R3’s reported distance and local metric after R2 changed the seed delay |
| OSPF E1 path selection | [RD-03](03-redistribution/RD-03/verification.md) | Two Type 5 LSAs for the same prefix and R1’s installed route through R2 |

Start with the initial YAML and the investigation brief in each drill. The corrected YAMLs are reconstructed from verified configuration changes and **have not been independently boot-tested**. Use the drill verification pages for the recorded live evidence.

[CCNP Enterprise portfolio](../README.md) · [ENCOR implementation portfolio](../encor-implementation-portfolio/README.md)
