# Integrated Enterprise Network — CCNP ENCOR Implementation Portfolio

I built a reusable enterprise network in Cisco Modeling Labs (CML) and completed its executed configuration scope on December 5, 2026. The implementation connects campus switching, first-hop redundancy, dual-stack routing, BGP policy, NAT/PAT, VRF-Lite, and protected GRE with telemetry, packet mirroring, automated route recovery, infrastructure security, and model-driven management services.

The original 31-lab ENCOR Masterclass used separate exercises. This project uses one campus, routed core, branch, and simulated ISP for the full sequence. The [standalone module index](../README.md#explore-the-modules) and the [earlier integrated projects](../encor-integrated-labs/README.md) remain separately accessible.

## Lab design

![Ten-node CML enterprise network with dual campus distribution, routed edges, branch and ISP links, and an IPsec-protected GRE overlay](topology.svg)

![Blue, amber and green portfolio palette](../assets/topology-palette.svg)

[Topology PNG](topology.png) · [Inventory, wiring and addressing](topology.md) · [Final verification matrix](verification.md) · [Progress tracker](progress.md)

The December 5 checkpoint contains **five routers, three Layer 2 switches, two Alpine endpoints, and 14 physical links**. The independently drawn topology separates Ethernet wiring from the protected GRE overlay.

## Engineering highlights

| Work | Recorded evidence |
|---|---|
| Campus and dual-stack routing | LACP stayed up after a member failure, both first-hop protocols recovered after a gateway failure, and PC1 received 5/5 replies with each IP family through the OSPF topology. Static Port-channel1 and MST remain in the checkpoint. |
| WAN routing policy and segmentation | BGP policy trials changed attributes and reduced R4's received prefixes to the campus subnet. R4's two VRFs isolated overlapping local addresses. Four separate NAT/PAT trials returned 20/20 replies before translation was removed. |
| Protected forwarding | R2 and R4 established IKEv2/IPsec and returned 5/5 protected GRE replies, with five encryptions and five decryptions. [GRE and IPsec](implementations/gre-ipsec/README.md) |
| Traffic visibility | R1 reported 47 NetFlow records exported. Local SPAN, RSPAN and ERSPAN delivered five observed packets each to their analyzers. [NetFlow](implementations/flexible-netflow/README.md) · [Mirroring](implementations/span-rspan-erspan/README.md) |
| Automatic route recovery | Track 10 withdrew the primary PC2 host route and restored it automatically after Gi2 recovered. PC2 returned 15/15 replies across baseline, backup and restored-primary tests. [IP SLA and object tracking](implementations/ip-sla-object-tracking/README.md) |
| Management and infrastructure security | R2 verified privileged SSH/AAA access. R4's branch ACL recorded a deny for the Telnet test. R2's CoPP split 100 requests evenly between conform and exceed while a separate transit probe received 5/5 replies. [SSH and AAA](implementations/ssh-aaa/README.md) · [ACLs and CoPP](implementations/acls-copp/README.md) |
| Model-driven service setup | R1 enabled NETCONF-YANG and RESTCONF over secure transports, and all eight YANG management processes were observed running. Client API verification remains open. [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) |

The operating results are recorded session observations. The final export was inspected offline for saved configuration. See the [evidence scope](scope.md), [verification matrix](verification.md), and [engineering lessons](lessons-learned.md) for the limits of each result.

## Implementation index

| Drill | Implementation | Final status |
|---|---|---|
| 01 | [VLANs, trunking and DTP](implementations/vlan-trunking-dtp/README.md) | Complete |
| 02 | [EtherChannel](implementations/etherchannel/README.md) | Complete |
| 03 | [Rapid PVST+ and MST](implementations/rapid-pvst-mst/README.md) | Complete |
| 04 | [STP protection](implementations/stp-protection/README.md) | Configuration complete |
| 05 | [HSRP and VRRP](implementations/hsrp-vrrp/README.md) | Complete |
| 06 | [OSPFv2 and OSPFv3](implementations/ospfv2-ospfv3/README.md) | Complete |
| 07 | [OSPF summarization](implementations/ospf-summarization/README.md) | Partial scope |
| 08 | [BGP](implementations/bgp-routing-policy/README.md) | Complete |
| 09 | [NAT and PAT](implementations/nat-pat/README.md) | Verified and cleaned up |
| 10 | [VRF-Lite](implementations/vrf-lite/README.md) | Complete within local isolation scope |
| 11 | [GRE and IPsec](implementations/gre-ipsec/README.md) | Complete |
| 12 | [NTP](implementations/ntp/README.md) | Configuration complete · synchronization unverified |
| 15 | [Flexible NetFlow](implementations/flexible-netflow/README.md) | Collection and router-side export verified |
| 16 | [SPAN, RSPAN and ERSPAN](implementations/span-rspan-erspan/README.md) | Packet delivery verified |
| 17 | [IP SLA and object tracking](implementations/ip-sla-object-tracking/README.md) | Failover and recovery verified |
| 19 | [SSH and AAA](implementations/ssh-aaa/README.md) | Authentication and authorization verified |
| 20 | [ACLs and CoPP](implementations/acls-copp/README.md) | Configuration complete · most enforcement tests verified |
| 21 | [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) | Configuration and process initialization verified · API testing skipped |

The evaluated scope spans **18 of 21 planned drills**. QoS was intentionally omitted here and is documented in [Enterprise WAN QoS](../encor-integrated-labs/20B-ENTERPRISE-WAN-QOS/README.md). SNMP/syslog and EEM reviews were deferred. NTP synchronization, NetFlow collector decoding, remaining VTY ACL tests, and client NETCONF/RESTCONF transactions remain unverified.

[Cisco ENCOR v1.2 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-401-ENCORE-v1.2.pdf) · [Implementation documentation template](implementation-template.md) · [Back to portfolio](../README.md)
