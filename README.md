# CCNP Enterprise Lab Portfolio

![CCNP Enterprise Lab Portfolio — Configuration, Verification, Troubleshooting](ASSETS/portfolio-banner.png)

Hands-on enterprise networking in **Cisco Modeling Labs (CML)**: routing, VRF segmentation, GRE/IPsec tunneling, traffic policy, multicast, switching, gateway redundancy, address translation, DHCP, time synchronization, device-local automation, model-based device management, traffic measurement, remote packet inspection, and reachability-based route failover.

I built these labs to understand how networks behave when configurations change and components fail. Each section connects the intended design to recorded configuration and verification results, with troubleshooting decisions and targeted repairs where tested.

**Quick navigation** · [ENCOR integrated projects](#integrated-enterprise-networking) · [ENARSI](ENARSI/README.md) · [Featured standalone cases](#start-with-these-three-cases) · [Standalone modules](#explore-the-modules) · [Reading guide](reading-guide.md) · [CML exports](#reuse-a-lab) · [Evidence scope](#evidence-scope)

## Certification tracks

| Track | Portfolio |
|---|---|
| **ENCOR** | [Flagship implementation](ENCOR-IMPLEMENTATION-PORTFOLIO/README.md) · [Integrated labs](ENCOR-INTEGRATED-LABS/README.md) · [Standalone modules](#explore-the-modules) |
| **ENARSI** | [Troubleshooting portfolio](ENARSI/README.md) · [Routing Fundamentals results](ENARSI/01-ROUTING-FUNDAMENTALS/performance.md) · [Route Filtering and Route Maps](ENARSI/02-ROUTE-FILTERING-AND-ROUTE-MAPS/README.md) · [Redistribution](ENARSI/03-REDISTRIBUTION/README.md) · [EIGRP](ENARSI/04-EIGRP/README.md) · [OSPF](ENARSI/05-OSPF/README.md) · [Coverage matrix](ENARSI/README.md#coverage-matrix) |

### ENARSI performance dashboard

| Section | Drills completed | Graded points | After guided review |
|---|---:|---:|---:|
| [01 — Routing Fundamentals](ENARSI/01-ROUTING-FUNDAMENTALS/performance.md) | 6 | 113/120 | 120/120 |
| [02 — Route Filtering and Route Maps](ENARSI/02-ROUTE-FILTERING-AND-ROUTE-MAPS/performance.md) | 7 | 123/140 | 140/140 |
| [03 — Redistribution](ENARSI/03-REDISTRIBUTION/performance.md) | 9 | 130/135 | — |
| **Sections 01–03** | **22** | **366/395 (92.7%)** | — |

The cumulative lab score combines the first attempts from Sections 01 and 02 (236/260) and the nine graded redistribution drills (130/135). Sections 01 and 02 reached 260/260 after guided review. The [Section 03 dashboard](ENARSI/03-REDISTRIBUTION/performance.md) records the standalone theory assessment separately.

[Section 04 — EIGRP](ENARSI/04-EIGRP/README.md) adds two standalone drills and ten tickets in one persistent eight-router lab. The [EIGRP dashboard](ENARSI/04-EIGRP/performance.md) keeps these results separate because 45 diagnosis and correction points remain ungraded.

[Section 05 — OSPF](ENARSI/05-OSPF/README.md) covers the twelve-ticket [Level 1](ENARSI/05-OSPF/OSPF-Mega-Lab/README.md) and the ten-router [Level 2](ENARSI/05-OSPF/OSPF-Mega-Lab-Level-2/README.md) with sixteen tickets, including final validation. The [Level 1 verification summary](ENARSI/05-OSPF/OSPF-Mega-Lab/verification.md) and [Level 2 troubleshooting log](ENARSI/05-OSPF/OSPF-Mega-Lab-Level-2/TROUBLESHOOTING-LOG.md) record the owner-reported completion and configuration evidence.

[Download Section 03](ENARSI/03-REDISTRIBUTION/ENARSI-Section-03-Redistribution.zip) · [Download Section 04](ENARSI/04-EIGRP/ENARSI-Section-04-EIGRP.zip) · [Download OSPF Level 1 initial lab](ENARSI/05-OSPF/OSPF-Mega-Lab/initial.yaml) · [OSPF Level 2 lab files](ENARSI/05-OSPF/OSPF-Mega-Lab-Level-2/README.md#lab-files-and-cml-import)

The topology illustrations show the documented lab designs. Native CML screenshots are labeled separately in the lab evidence. [Topology visual standard and portfolio audit](ENARSI/topology-standard.md) · [Original AAA workbench screenshot](20-AAA-DEVICE-SECURITY/verification/cml-workbench-capture.png)

## Integrated Enterprise Networking

The ENCOR portfolio covers **26 CML projects** across 22 standalone modules and four integrated environments. The separate [ENARSI troubleshooting portfolio](ENARSI/README.md) organizes routing investigations into five sections.

### [Integrated Enterprise Network — CCNP ENCOR Implementation Portfolio](ENCOR-IMPLEMENTATION-PORTFOLIO/README.md)

[![Ten-node enterprise topology showing the dual-distribution campus, routed edges, branch, simulated ISP, and protected GRE overlay](ENCOR-IMPLEMENTATION-PORTFOLIO/topology.svg)](ENCOR-IMPLEMENTATION-PORTFOLIO/README.md#lab-design)

I built one reusable enterprise network for campus switching and gateway resilience, dual-stack routing, BGP policy, NAT/PAT, VRF-Lite, and IKEv2-protected GRE. The final implementation adds telemetry, packet mirroring, tracked route recovery, SSH/AAA, filtering, control-plane policing, and model-driven management setup across **five routers, three switches, two endpoints, and 14 physical links**.

The session record reports **15/15 replies** across the IP SLA primary, backup and recovery tests. CoPP matched **50 conforming and 50 dropped requests** while a separate transit probe returned 5/5 replies. The December 5 release closes the executed scope and documents the checks that remain unverified.

[Explore the implementation portfolio](ENCOR-IMPLEMENTATION-PORTFOLIO/README.md) · [Topology engineering details](ENCOR-IMPLEMENTATION-PORTFOLIO/engineering-details.md) · [IP SLA failover and recovery](ENCOR-IMPLEMENTATION-PORTFOLIO/implementations/ip-sla-object-tracking/README.md) · [Control-plane protection](ENCOR-IMPLEMENTATION-PORTFOLIO/implementations/acls-copp/README.md) · [Final verification matrix](ENCOR-IMPLEMENTATION-PORTFOLIO/verification.md)

The earlier campus, WAN, and QoS projects follow below.

### [19A — Integrated Enterprise Network](ENCOR-INTEGRATED-LABS/19A-INTEGRATED-ENTERPRISE-NETWORK/README.md)

[![Lab 19A campus topology with two VLANs, redundant HSRP and PAT gateways, and a simulated ISP](ENCOR-INTEGRATED-LABS/19A-INTEGRATED-ENTERPRISE-NETWORK/topology.svg)](ENCOR-INTEGRATED-LABS/19A-INTEGRATED-ENTERPRISE-NETWORK/README.md#lab-design)

I built a two-VLAN campus with **802.1Q, LACP, Rapid PVST+, HSRP, OSPF, NAT/PAT, and IPv4 ACLs**. The lab tested whether an alternate gateway could translate new traffic to a simulated external service and enforce the same VLAN 10 policy.

The lab record reports that R3 took the HSRP group 10 active role and translated new traffic using its own PAT state. In separate policy tests, the VLAN 10 ACL counted **five denies on each gateway**.

[Open the complete 19A project](ENCOR-INTEGRATED-LABS/19A-INTEGRATED-ENTERPRISE-NETWORK/README.md) · [Reported verification](ENCOR-INTEGRATED-LABS/19A-INTEGRATED-ENTERPRISE-NETWORK/verification/README.md)

### [20A — Dual-ISP Enterprise WAN](ENCOR-INTEGRATED-LABS/20A-DUAL-ISP-WAN/README.md)

[![Lab 20A dual-ISP topology with campus VLANs, OSPF and BGP routing, and an IP SLA-tracked default route](ENCOR-INTEGRATED-LABS/20A-DUAL-ISP-WAN/topology.svg)](ENCOR-INTEGRATED-LABS/20A-DUAL-ISP-WAN/README.md#lab-design)

I combined **OSPF, eBGP, iBGP, IP SLA, object tracking, and floating static routing** to change the core’s default next hop when the primary provider probe failed and the core-facing link stayed up.

Captured CLI shows the default route and CEF selection moving to **ISP-B after the probe timed out**, then returning to **ISP-A after recovery**. Packet delivery over the backup default remains unverified.

[Open the complete 20A project](ENCOR-INTEGRATED-LABS/20A-DUAL-ISP-WAN/README.md) · [Captured failover and recovery](ENCOR-INTEGRATED-LABS/20A-DUAL-ISP-WAN/verification/tracked-default.md)

### [20B — Enterprise WAN QoS](ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/README.md)

[![Seven-device WAN topology showing classification, marking, scheduling and the configured floating path](ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/topology.svg)](ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/README.md#lab-design)

I used ACL classification, DSCP marking, and hierarchical QoS to manage application flows at the WAN edge. In a temporary ingress policing test, captured router and iPerf output matched **932 policer drops to 932 lost datagrams**. After I restored AF21, ingress and egress business classification each increased by **2,391 packets**.

[Inspect the policing evidence](ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/verification/policing.md) · [Follow the DSCP troubleshooting case](ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/troubleshooting/README.md)

[Browse all integrated projects](ENCOR-INTEGRATED-LABS/README.md) · [Follow the reading guide](reading-guide.md#integrated-projects)

## Start with these three cases

### Restore outside access through multiple NAT faults

**Problem:** Two clients could not reach an outside server. Four starting faults affected classification, source eligibility, return routing, and pool capacity; a temporary pool-name typo added another checkpoint.

**Recorded result:** **5/5 replies from each client**, with two different translated addresses allocated in the same table.

[Read the NAT case](08-NAT/troubleshooting/incident-01-external-connectivity-outage.md) · [Inspect the final evidence](08-NAT/verification/incident-01-final.txt)

### Diagnose an active gateway that cannot forward upstream

**Problem:** A client lost all ten probes after its gateway's upstream link failed, although the gateway remained HSRP Active.

**Recorded result:** Tracking enabled alternate-gateway takeover, followed by **10/10 replies**. Recovery testing also exposed gateway reclamation before OSPF readiness.

[Read the HSRP case](07-FHRP/troubleshooting/scenario-1-hsrp-upstream-black-hole.md) · [Inspect alternate-path verification](07-FHRP/verification/hsrp-tracking/PC-A-ping-and-traceroute-tracking-failover.txt)

### Repair an OSPF adjacency when ping still works

**Problem:** O2 received all five ping replies from O4, but OSPF stalled in `EXSTART`. Physical interfaces reported MTU 1500; an IP-specific check revealed a one-sided 1400-byte override.

**Recorded result:** Removing the override restored **FULL adjacency on both routers**.

[Read the OSPF case and evidence](02-OSPF/troubleshooting/scenario-1-ospf-mtu-exstart-exchange.md)

## Explore the modules

### Routing

| Module | Engineering focus | Suggested case |
|---|---|---|
| [01 — EIGRP](01-EIGRP/README.md) | Backup eligibility, failover, and route policy | [A qualified backup takes over](01-EIGRP/troubleshooting/scenario-1-feasible-successor-promotion.md) |
| [02 — OSPF](02-OSPF/README.md) | Neighbor synchronization and routing across areas | [A missing route with healthy neighbors](02-OSPF/troubleshooting/scenario-3-abr-route-filtering-control-plane.md) |
| [03 — BGP](03-BGP/README.md) | Peering, next-hop resolution, and advertisement policy | [A healthy session with an unusable path](03-BGP/troubleshooting/scenario-2-ibgp-next-hop-reachability.md) |

### Switching and gateway redundancy

| Module | Engineering focus | Suggested case |
|---|---|---|
| [04 — STP](04-STP/README.md) | Loop prevention, root placement, and link protection | [Member failure versus bundle failure](04-STP/troubleshooting/11-lacp-negotiation-and-member-failure.md) |
| [05 — MSTP](05-MSTP/README.md) | VLAN-group paths and protocol-boundary protection | [Inconsistent root information blocks a boundary](05-MSTP/troubleshooting/scenario-6-pvst-sim-inferior-vlan/README.md) |
| [06 — EtherChannel](06-ETHERCHANNEL/README.md) | Link aggregation, resilience, and forwarding checks | [A VLAN mismatch suspends one member](06-ETHERCHANNEL/troubleshooting/case-01-vlan-mask-mismatch.md) |
| [07 — FHRP](07-FHRP/README.md) | Gateway redundancy, upstream tracking, and recovery | [Successful traffic conceals a version mismatch](07-FHRP/troubleshooting/scenario-2-hsrp-version-mismatch.md) |

### Network services, policy, and multicast

| Module | Engineering focus | Suggested case |
|---|---|---|
| [08 — NAT/PAT](08-NAT/README.md) | Translation, address sharing, and integrated faults | [Restore access after PAT migration](08-NAT/troubleshooting/incident-02-pat-migration.md) |
| [09 — DHCP](09-DHCP/README.md) | Address assignment, relay, and lease-state diagnosis | [A valid address without remote access](09-DHCP/troubleshooting/02-incorrect-default-gateway.md) |
| [10 — NTP](10-NTP/README.md) | Time hierarchy, source failover, and service-specific diagnosis | [Ping works while time updates stop](10-NTP/troubleshooting/03-acl-udp123.md) |
| [11 — PBR](11-PBR/README.md) | Selective forwarding, policy logic, and next-hop recovery | [A next-hop route remains while the policy path changes](11-PBR/troubleshooting/02-next-hop-failure.md) |
| [12 — Multicast](12-MULTICAST/README.md) | RP discovery, IGMP/SSM membership, BIDIR role changes, and path diagnosis | [OSPF reaches the BSR, but RP discovery stops](12-MULTICAST/PIM-SM/troubleshooting/07-bsr-propagation.md) |

### Segmentation and tunneling

| Module | Engineering focus | Suggested case |
|---|---|---|
| [13 — VRF](13-VRF/README.md) | Overlapping networks, separate forwarding state, and selective shared access | [An installed route with an unresolved next hop](13-VRF/troubleshooting/01-bad-next-hop.md) |
| [14 — GRE/IPsec and IKEv2 VTI](14-GRE-IPSEC-TUNNELING/README.md) | Policy-based protection, route-based tunneling, and OSPF across both designs | [Direct OSPF and 10/10 private replies over VTI](14-GRE-IPSEC-TUNNELING/verification/07-vti.md) |

### Device automation

| Module | Engineering focus | Suggested case |
|---|---|---|
| [15 — EEM](15-EEM/README.md) | Automated diagnostics, timer/CLI events, and detector matching | [A registered policy misses the actual syslog event](15-EEM/troubleshooting/incorrect-syslog-pattern.md) |
| [19 — NETCONF/RESTCONF](19-NETCONF-RESTCONF/README.md) | Model-based configuration retrieval, targeted edits, and independent verification | [GET/PATCH/GET and CLI confirm the final description](19-NETCONF-RESTCONF/verification/restconf.md) |

### Network assurance

| Module | Engineering focus | Suggested evidence |
|---|---|---|
| [16 — Flexible NetFlow](16-NETFLOW/README.md) | Traffic measurement, flow-cache aging, and NetFlow v9 export | [Correlate local counters with collector-side template/data decoding](16-NETFLOW/verification/export-and-templates.md) |
| [17 — SPAN/RSPAN/ERSPAN](17-SPAN-RSPAN-ERSPAN/README.md) | Remote packet mirroring, inner/outer headers, and platform-capability validation | [Identify requests and replies inside mirrored GRE](17-SPAN-RSPAN-ERSPAN/verification/bidirectional.md) |
| [18 — IP SLA](18-IP-SLA/README.md) | Remote reachability, tracked defaults, and provider failover/failback | [Backup forwarding while the branch primary link stays up](18-IP-SLA/verification/failover.md) |

### Network security

| Module | Engineering focus | Suggested case |
|---|---|---|
| [20 — AAA Device Security](20-AAA-DEVICE-SECURITY/README.md) | TACACS+ authentication, command authorization, accounting, and local recovery | [Restore administrative access during a TACACS+ outage](20-AAA-DEVICE-SECURITY/verification/failure-recovery.md) |
| [21 — Access Control Lists](21-ACCESS-CONTROL-LISTS/README.md) | IPv4 ACL ordering, interface direction, TCP/UDP matching, and troubleshooting | [Correct ACL, wrong interface direction](21-ACCESS-CONTROL-LISTS/troubleshooting/02-interface-direction.md) |
| [22 — Control Plane Policing](22-CONTROL-PLANE-POLICING/README.md) | Control-plane traffic classification, SSH and OSPF policing, and verified failure recovery | [Restore OSPF after an incorrect policing action](22-CONTROL-PLANE-POLICING/troubleshooting/02-ospf-conform-action.md) |

## How to review the work

Choose a short introduction or a deeper evidence review in the [portfolio reading guide](reading-guide.md).

**Predict → configure → verify → explain → capture evidence**

For controlled-fault exercises, extend that path: **break → diagnose → repair → verify recovery**.

Start with a module's overview or featured case, then follow its supporting guides. Multicast groups these guides under [PIM-SM](12-MULTICAST/PIM-SM/README.md), [IGMPv2/v3](12-MULTICAST/IGMPv2-v3/README.md), and [BIDIR-PIM](12-MULTICAST/BIDIR-PIM/README.md):

| Directory | Purpose |
|---|---|
| `configs/` | Device roles, important settings, and configuration source or reconstruction status |
| `verification/` | Captured output, interpretation, and links to individual evidence files |
| `troubleshooting/` | Symptoms, diagnosis, corrective actions, and available recovery checks |

The cases distinguish configured intent, observed device state, and tested service outcomes. A healthy routing session, active gateway, or assigned address can coexist with a forwarding problem.

## Reuse a lab

| CML export | Saved state | Configuration guide |
|---|---|---|
| [STP](04-STP/CML-LAB.yaml) | Switching checkpoint | [STP settings](04-STP/configs/README.md) |
| [MSTP](05-MSTP/CML-LAB.yaml) | Region and boundary checkpoint | [MSTP settings](05-MSTP/configs/README.md) |
| [EtherChannel](06-ETHERCHANNEL/CML-LAB.yaml) | Link-aggregation checkpoint | [Bundle settings](06-ETHERCHANNEL/configs/README.md) |
| [NTP](10-NTP/CML-LAB.yaml) | Earlier hierarchy checkpoint | [Later source changes](10-NTP/configs/README.md) |
| NAT: [Incident 01](08-NAT/configs/incident-01-original.yaml) / [Incident 02](08-NAT/configs/incident-02-original.yaml) | Original fault states | [Repairs and final configurations](08-NAT/configs/README.md) |
| [Multicast BSR](12-MULTICAST/PIM-SM/configs/bsr-checkpoint.yaml) | Intermediate seven-node checkpoint | [Completion steps](12-MULTICAST/PIM-SM/configs/bsr.md) |
| [VRF](13-VRF/configs/vrf-baseline.yaml) | Original three-router isolation stage | [Shared-service additions](13-VRF/configs/README.md) |
| [Section 14 VTI](14-GRE-IPSEC-TUNNELING/configs/ikev2-vti-sanitized.yaml) | Saved three-router IKEv2 VTI and OSPF checkpoint; key sanitized | [VTI settings and provenance](14-GRE-IPSEC-TUNNELING/configs/vti.md) |
| [EEM](15-EEM/CML-LAB.yaml) | Completed two-router lab with two retained applets; device-specific material sanitized | [Retained and temporary applets](15-EEM/configs/README.md) |
| [Flexible NetFlow](16-NETFLOW/CML-LAB.yaml) | Completed four-node lab; public configuration sanitized, collector IPv4 address applied interactively | [Flow settings and collector setup](16-NETFLOW/configs/README.md) |
| [ERSPAN](17-SPAN-RSPAN-ERSPAN/CML-LAB.yaml) | Final four-node ERSPAN source lab; public configuration sanitized, collector IPv4 address applied interactively | [Session settings and reproduction](17-SPAN-RSPAN-ERSPAN/configs/README.md) |
| [IP SLA](18-IP-SLA/CML-LAB.yaml) | Sanitized four-router reconstruction; original failover/failback evidence retained, fresh import/run pending | [Probe, tracking, routing, and import checks](18-IP-SLA/configs/README.md) |
| [NETCONF/RESTCONF](19-NETCONF-RESTCONF/CML-LAB.yaml) | Final two-node description checkpoint; credentials and certificate material sanitized, fresh import/run pending | [Local setup and protocol procedures](19-NETCONF-RESTCONF/configs/README.md) |
| [CoPP](22-CONTROL-PLANE-POLICING/CML-LAB.yaml) | Final four-node SSH/OSPF policing configuration; sanitized import and retesting pending | [CoPP configuration and setup](22-CONTROL-PLANE-POLICING/configs/README.md) |

Exports preserve different lab stages. Read the linked guide for configuration provenance and import requirements. Other modules provide extracts or reconstructed configurations with their source explained in the guides.

For the integrated projects, use the [topology and configuration guides](ENCOR-INTEGRATED-LABS/README.md). Their complete CML checkpoints are retained privately pending redistribution clearance.

## Evidence scope

Cases distinguish captured output, recorded observations and configuration analysis. Reconstructed commands and measurement limits are identified alongside the relevant evidence. Diagrams explain the designs; linked CLI captures establish the recorded behavior.
