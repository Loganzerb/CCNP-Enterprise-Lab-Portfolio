# ENARSI Troubleshooting Portfolio

Focused Cisco Modeling Labs (CML) scenarios that document fault isolation, corrective action, and verification. Each technology section has its own drill index, topology diagrams, lab files, and evidence.

| Section | Focus | Results |
|---|---|---|
| [01 — Routing Fundamentals](01-routing-fundamentals/README.md) | Administrative distance, longest prefix match, recursive next-hop resolution, floating statics, RIB/FIB, and integrated troubleshooting | [Section performance dashboard](01-routing-fundamentals/performance.md) |
| [02 — Route Filtering and Route Maps](02-route-filtering-and-route-maps/README.md) | EIGRP inbound filtering and eBGP import policy, including selective local preference and prefix rejection | [Section performance dashboard](02-route-filtering-and-route-maps/performance.md) |

Across 13 drills, the first-attempt score was **236/260 (90.8%)**. The same sessions reached **260/260** after guided review.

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

Start with the initial YAML and the investigation brief in each drill. The corrected YAMLs are reconstructed from verified configuration changes and **have not been independently boot-tested**. Use the drill verification pages for the recorded live evidence.

[CCNP Enterprise portfolio](../README.md) · [ENCOR implementation portfolio](../encor-implementation-portfolio/README.md)
