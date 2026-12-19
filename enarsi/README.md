# ENARSI Troubleshooting Portfolio

Focused Cisco Modeling Labs (CML) scenarios that document fault isolation, corrective action, and verification. Each technology section has its own drill index, topology diagrams, lab files, and evidence.

[Topology visual standard and generator](topology-standard.md)

| Section | Focus | Results |
|---|---|---|
| [01 — Routing Fundamentals](01-routing-fundamentals/README.md) | Administrative distance, longest prefix match, recursive next-hop resolution, floating statics, RIB/FIB, and integrated troubleshooting | [Section performance dashboard](01-routing-fundamentals/performance.md) |
| [02 — Route Filtering and Route Maps](02-route-filtering-and-route-maps/README.md) | EIGRP inbound filtering and eBGP import policy, including selective local preference and prefix rejection | [Section performance dashboard](02-route-filtering-and-route-maps/performance.md) |
| [03 — Redistribution](03-redistribution/README.md) | OSPF and EIGRP redistribution, seed metrics, E1/E2 path selection, RIB eligibility, selective policy and route tagging | [Section performance dashboard · 9 of 9 complete](03-redistribution/performance.md) |
| [04 — EIGRP](04-eigrp/README.md) | Adjacencies, policy, DUAL and dual-stack routing across two drills and ten enterprise tickets | [Separate EIGRP dashboard](04-eigrp/performance.md) · [Section ZIP](04-eigrp/ENARSI-Section-04-EIGRP.zip) |
| [05 — OSPF](05-ospf/README.md) | Multi-area adjacency, stub/NSSA, redistribution, LSAs and route selection across twelve persistent tickets | [Level 1 completion summary](05-ospf/OSPF-Mega-Lab/verification.md#completion-summary) |

Across Sections 01–03 and their 22 completed drills, the cumulative lab score is **366/395 (92.7%)**. Sections 01 and 02 contributed **236/260** on first attempt and reached **260/260** after guided review. Section 03 contributed **130/135**.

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
| OSPF E2 tie-breaking | [RD-04](03-redistribution/RD-04/verification.md) | R1 selected R2 by forwarding cost after both ASBRs advertised external metric 20 |
| Redistribution and RIB eligibility | [RD-05](03-redistribution/RD-05/verification.md) | Removing the competing static reinstated the OSPF route on R2 and restored redistribution |
| Selective prefix admission | [RD-06](03-redistribution/RD-06/verification.md) | The restricted OSPF prefix stayed out of the EIGRP RIB and topology table |
| Bidirectional redistribution | [RD-07](03-redistribution/RD-07/verification.md) | Both routing domains installed the reciprocal external routes after restoring the reverse direction |
| Origin tags at two ASBRs | [RD-08](03-redistribution/RD-08/verification.md) | Both advertisements in each direction carried the correct origin tag |
| Combined redistribution policy | [RD-09](03-redistribution/RD-09/verification.md) | Matching metrics, origin tags, two EIGRP successors, and an intentional restricted-prefix failure |
| EIGRP adjacency and origination | [EIGRP-01](04-eigrp/EIGRP-01/verification.md) · [EIGRP-02](04-eigrp/EIGRP-02/verification.md) | Neighbor recovery versus a missing /32 with healthy peers |
| EIGRP branch and edge policy | [Enterprise tickets](04-eigrp/EIGRP-Mega-Lab/tickets.md) · [Evidence](04-eigrp/EIGRP-Mega-Lab/verification.md) | K-values, authentication, stub export, named mode, summaries, filtering, redistribution and IPv6 |
| Unequal-cost path selection | [MEGA-07](04-eigrp/EIGRP-Mega-Lab/troubleshooting.md#mega-07) | R3 delay, split horizon and the two R1 traffic shares |
| OSPF adjacency and area capabilities | [OSPF tickets](05-ospf/OSPF-Mega-Lab/tickets.md) · [Verification](05-ospf/OSPF-Mega-Lab/verification.md) | Timer and authentication settings, area membership, stub/NSSA capabilities and MTU comparison in the supplied configurations |
| OSPF external routes and route selection | [OSPF verification](05-ospf/OSPF-Mega-Lab/verification.md#completion-summary) | Redistribution settings, prefix-list policy, and the /24 static versus /32 OSPF route investigation |

Start with the initial YAML and the investigation brief in each drill. The corrected YAMLs are reference reconstructions based on the supplied configurations and recorded outcomes and **have not been independently boot-tested**. Use the drill verification pages for the recorded live evidence.

[CCNP Enterprise portfolio](../README.md) · [ENCOR implementation portfolio](../encor-implementation-portfolio/README.md)
