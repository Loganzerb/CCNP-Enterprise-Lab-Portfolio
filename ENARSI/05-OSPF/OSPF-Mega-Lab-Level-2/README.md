# OSPF Mega Lab — Level 2 advanced enterprise troubleshooting

![Ten IOSv routers, four OSPF areas, a redundant core and a virtual link through Area 30](TOPOLOGY.svg)

[PNG topology](TOPOLOGY.png) · [Topology and addressing](TOPOLOGY.md) · [Troubleshooting log and final verification](TROUBLESHOOTING-LOG.md)

## Overview

**Difficulty: advanced CCNP ENARSI.** This persistent CML exercise extends [Level 1](../OSPF-Mega-Lab/README.md) with ten Cisco IOSv routers, ten physical links, four OSPFv2 areas and an OSPFv3 core overlay. Fifteen repair tickets and a final verification ticket cover interacting control-plane, area-design and routing-policy faults.

### Prerequisites

- Cisco Modeling Labs with the IOSv reference platform and capacity to run ten routers.
- IOS CLI familiarity, IPv4 and IPv6 subnetting, OSPF adjacency states, LSAs, route selection, route maps and prefix lists.
- Recommended preparation — [Level 1](../OSPF-Mega-Lab/README.md) and the [redistribution drills](../../03-REDISTRIBUTION/README.md).

## Network architecture

| Area | Routers and roles | Completed design |
|---|---|---|
| 0 | R1-CORE (ABR/ASBR), R2-CORE, R7-EDGE, R3-STUB-ABR and R5-NSSA-ABR | Redundant core triangle and area uplinks |
| 10 | R3-STUB-ABR, R4-BRANCH | Stub branch and service loopbacks summarized by R3 |
| 20 | R5-NSSA-ABR, R6-NSSA-ASBR | NSSA with Type 7 redistribution, translation and default origination |
| 30 | R1-CORE, R8-TRANSIT, R9-REMOTE-ABR | Normal transit area carrying the R1–R9 virtual link |
| Remote Area 0 | R9-REMOTE-ABR, R10-REMOTE | Remote backbone segment joined logically through Area 30 |

OSPFv2 process 1 runs across the ten routers. IPv6 routing and OSPFv3 process 10 are scoped to R1, R2 and R7. The [topology reference](TOPOLOGY.md) supplies the complete interface map, router IDs and policy details. The standardized diagram reflects the completed configuration, including ordinary stub operation in Area 10 and the R1–R9 virtual link. The evidence panel records the supplied final CML observations. The topology reference and log detail differences from the original target design.

## Lab files and CML import

| File | Purpose |
|---|---|
| [Student YAML](ENARSI-OSPF-Advanced-Mega-Lab.yaml) | Original fault-injected starting topology and router configurations |
| [Completed YAML](ENARSI-OSPF-Advanced-Mega-Lab-Completed.yaml) | Actual CML export after the full attempt, including saved repairs and IOS-generated configuration text |

Both files use CML topology schema `0.0.4`. The completed file is the supplied export originally named `ENARSI OSPF Advanced Mega Lab - Rebuild R2 - Full Attempt.yaml`, published under a clearer filename. Both YAML files are preserved byte-for-byte.

1. Download the student YAML using GitHub's raw-file download.
2. From the CML Dashboard, select **Import**, choose the downloaded YAML and import it as a new lab. Open the imported lab in the Workbench.
3. Start all ten IOSv routers and wait for their consoles to finish provisioning.
4. Work through the tickets in the same running lab, keeping previous verified fixes. Save changes with `copy running-config startup-config`. If replaying with an instructor, request one ticket at a time.
5. Use the completed export and detailed log for review after attempting the exercises. To replay that checkpoint, independently import the completed YAML as another lab and verify convergence.

See [Cisco CML import instructions](https://developer.cisco.com/docs/modeling-labs/importing-labs/). The supplied checkpoint was exported from the owner's completed session. A fresh CML import and boot of the published copies remain untested.

## Troubleshooting tickets

| Ticket | Investigation |
|---|---|
| [001](TROUBLESHOOTING-LOG.md#ticket-001--hello-and-dead-timers) | Direct backbone adjacency and Hello/Dead timers |
| [002](TROUBLESHOOTING-LOG.md#ticket-002--mtu-mismatch) | MTU mismatch and database exchange |
| [003](TROUBLESHOOTING-LOG.md#ticket-003--md5-authentication) | MD5 authentication |
| [004](TROUBLESHOOTING-LOG.md#ticket-004--drbdr-election) | DR/BDR eligibility |
| [005](TROUBLESHOOTING-LOG.md#ticket-005--stubnssa-mismatch) | Stub/NSSA area-type mismatch |
| [006](TROUBLESHOOTING-LOG.md#ticket-006--interface-cost) | Directional OSPF interface cost |
| [007](TROUBLESHOOTING-LOG.md#ticket-007--type-3-filtering) | Type 3 inter-area prefix filtering |
| [008](TROUBLESHOOTING-LOG.md#ticket-008--passive-interface) | Suppressed adjacency on the transit link |
| [009](TROUBLESHOOTING-LOG.md#ticket-009--virtual-link) | Discontiguous Area 0 and virtual-link endpoint |
| [010](TROUBLESHOOTING-LOG.md#ticket-010--inter-area-summarization) | Inter-area aggregation |
| [011](TROUBLESHOOTING-LOG.md#ticket-011--nssa-type-7-translation) | NSSA Type 7 to Type 5 translation |
| [012](TROUBLESHOOTING-LOG.md#ticket-012--redistribution-filtering) | Connected redistribution and prefix-length matching |
| [013](TROUBLESHOOTING-LOG.md#ticket-013--administrative-distance) | Competing static and dynamic routes |
| [014](TROUBLESHOOTING-LOG.md#ticket-014--nssa-default-origination) | Type 7 default origination |
| [015](TROUBLESHOOTING-LOG.md#ticket-015--ospfv3-area-mismatch) | IPv6 adjacency, repaired early in the session |
| [016](TROUBLESHOOTING-LOG.md#ticket-016--final-end-to-end-verification) | Final convergence and route verification |

The [troubleshooting log](TROUBLESHOOTING-LOG.md) includes the solutions and records the scope of evidence available for each ticket.

## Verification commands

| Purpose | Suggested IOS verification |
|---|---|
| Adjacency and interface parameters | `show ip ospf neighbor`, `show ip ospf interface`, `show interfaces` |
| Areas, LSAs and virtual link | `show ip ospf`, `show ip ospf database`, `show ip ospf virtual-links` |
| Policy and routing | `show ip prefix-list`, `show route-map`, `show ip route ospf`, `show ip route <prefix>` |
| IPv6 core | `show ipv6 ospf neighbor`, `show ipv6 ospf interface`, `show ipv6 route ospf` (or the corresponding `show ospfv3` commands) |
| Data plane | Sourced IPv4/IPv6 pings and traceroutes between loopbacks |

## Learning outcomes

- Isolate neighbor discovery, authentication, database synchronization, and DR/BDR election faults using interface-level evidence.
- Explain OSPF path selection and distinguish intra-area, inter-area, NSSA and external advertisements.
- Restore a logically contiguous backbone using a virtual link through a normal transit area.
- Diagnose ABR filtering, summary masks, ASBR redistribution and NSSA translation/default policy.
- Compare equal-prefix routes using administrative distance and verify IPv6 area membership independently of OSPFv2.

## Completion summary

**Completed in the owner's CML session (16 tickets, including final validation).** Final reported checks include FULL physical adjacencies on R1, two FULL OSPFv3 adjacencies on R1, a FULL/UP virtual link through Area 30, and remote-backbone routing from both R1 and R6. The R6 default is OSPF NSSA External Type 2.

See the [final observed results](TROUBLESHOOTING-LOG.md#ticket-016--final-end-to-end-verification) and [offline validation and comparison](TROUBLESHOOTING-LOG.md#offline-validation-and-configuration-comparison). These preserve the distinction between reported live observations, exported configuration evidence and checks that require a new CML run.

The files contain training configurations and topology definitions. Use the licensed IOSv image available within CML. The OSPF MD5 values are disposable training keys, and the IOSv notices included in the completed export are retained. [Cisco CML image licensing](https://developer.cisco.com/docs/modeling-labs/vm-images-for-cml-labs/).

[Section 05 index](../README.md) · [ENARSI portfolio](../../README.md)
