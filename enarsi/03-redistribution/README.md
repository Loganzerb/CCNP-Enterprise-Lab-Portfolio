# ENARSI Section 03 — Redistribution

**9 of 9 drills complete · 130/135 (96.3%).** Troubleshoot OSPF and EIGRP redistribution through one or two ASBRs. The drills cover seed metrics, OSPF external path selection, route eligibility, filtering, and feedback prevention.

| Drill | Investigation | Recorded checks |
|---|---|---|
| [RD-01 — Redistribution Direction](RD-01/README.md) | Restore reachability between the OSPF and EIGRP loopbacks. | [R1’s E2 route, R3’s external EIGRP route, and 5/5 sourced pings each way](RD-01/verification.md) |
| [RD-02 — EIGRP Seed Metric](RD-02/README.md) | Set the EIGRP seed delay to 200 (2,000 µs) on R2 and trace the imported OSPF route to R3. | [Reported distance 76,800, local metric 77,056, and 5/5 sourced pings each way](RD-02/verification.md) |
| [RD-03 — OSPF E1 Metrics](RD-03/README.md) | Compare R2 and R3 as exits to the EIGRP prefix `172.16.20.0/24`. | [Two Type 5 LSAs and R1’s E1 route through R2 with metric 40](RD-03/verification.md) |
| [RD-04 — OSPF E2 Metrics](RD-04/README.md) | Tie-break equal E2 advertisements using the internal forwarding cost. | [R1 installed O E2 [110/20] through R2, with forwarding cost 10.](RD-04/verification.md) |
| [RD-05 — RIB Eligibility](RD-05/README.md) | Restore the OSPF route to the active RIB on R2 so EIGRP can import it. | [OSPF reclaimed the R2 route and both directions passed.](RD-05/verification.md) |
| [RD-06 — Selective Redistribution](RD-06/README.md) | Permit two OSPF prefixes into EIGRP and exclude the restricted prefix. | [Approved connectivity passed and the restricted prefix was absent from both R3 tables.](RD-06/verification.md) |
| [RD-07 — Mutual Redistribution](RD-07/README.md) | Restore the missing EIGRP-to-OSPF direction on R2. | [R1 and R3 installed the reciprocal routes and both directional probes passed.](RD-07/verification.md) |
| [RD-08 — Route Tagging](RD-08/README.md) | Use origin tags at both ASBRs to prevent redistributed routes from returning to their originating domain. | [Both ASBRs advertised the intended tags and bidirectional connectivity passed.](RD-08/verification.md) |
| [RD-09 — Integrated Redistribution](RD-09/README.md) | Combine feedback prevention, selective redistribution, and matching seed metrics across two ASBRs. | [R1 installed E1 metric 30, R4 had two tag-310 successors, and the restricted prefix stayed out.](RD-09/verification.md) |

## Using the labs

Import a drill’s `initial.yaml` into CML, make the R2 correction, then compare the result with its verification page. Each before-and-after ZIP contains the drill directory and its two YAML files. A configuration save is optional.

[RD-01 ZIP](RD-01.zip) · [RD-02 ZIP](RD-02.zip) · [RD-03 ZIP](RD-03.zip) · [RD-04 ZIP](RD-04.zip) · [RD-05 ZIP](RD-05.zip) · [RD-06 ZIP](RD-06.zip) · [RD-07 ZIP](RD-07.zip) · [RD-08 ZIP](RD-08.zip) · [RD-09 ZIP](RD-09.zip)

The corrected files reconstruct changes from the graded sessions. Independent CML reimport and boot testing remain open. The practice sessions recorded TFTP requests during fresh IOSv startup before the router became usable. Startup eventually completed. The cause and a reliable fix for fresh boots remain unresolved. Failover testing was outside the redistribution drills.

## Initial YAML provenance

The hashes identify the exact packaged starting files. The [RD-01 drill](RD-01/README.md) documents the earlier address issue and the native-style graded baseline. The packaged RD-01 already assigns R3 the usable address `10.23.23.1/30`.

| Drill | Source matched byte for byte | SHA-256 of `initial.yaml` |
|---|---|---|
| RD-01 | `initial.yaml` in `RD-01.zip` | `9075b9b8bc6467cf20fad0ff7fc5ba56c1b93a395e166e603fd6c8dd845373dd` |
| RD-02 | `ENARSI_RD-02_EIGRP_Seed_Metric.yaml` and `RD-02/initial.yaml` in `RD-02.zip` | `228f925d698c40278b309ffd3c306358d370b14ee813946eb653c9aa69f7919b` |
| RD-03 | `ENARSI_RD-03_OSPF_E1_Metrics.yaml` | `e0c99e1aae1ec519fab1bb08a4f2f8acbbfdf46a4e19905ac5e0796a16bd13a8` |
| RD-04 | `ENARSI_RD-04_OSPF_E2_Metrics.yaml` from Downloads | `4b1f4d154480b0a3e4126a90bcf9fda93c93e6a1780cde0f5f9c96e6ce010ca9` |
| RD-05 | `ENARSI_RD-05_RIB_Eligibility.yaml` from Downloads | `b8b85ac256aa7b1410ae46d68508f88b9ddebcf0280f0a4a5cc5ec8946d0069c` |
| RD-06 | `ENARSI_RD-06_Selective_Redistribution.yaml` from Downloads | `3288d962086ae73730212852846a2262a57e785c83f804e24858f626f3e9142a` |
| RD-07 | `ENARSI_RD-07_Mutual_Redistribution.yaml` from Downloads | `86a6cc1d8e44ed3046f51e7510aaed5717c400106b45394a829166138766b230` |
| RD-08 | `ENARSI_RD-08_Route_Tagging.yaml` from Downloads | `b07be7dc4badd328219710b3b610d63a382bbd34ddb355871e88d8ecc69679c9` |
| RD-09 | `RD-09.yaml` from Downloads | `aa7a849610475a3fd0a4b7a3781a176d5fdafd0dcd8cba5e4dc406ad9955f627` |

[Section 03 scores and grading notes](performance.md) · [ENARSI portfolio](https://github.com/Loganzerb/CCNP-Enterprise-Lab-Portfolio/blob/main/enarsi/README.md)
