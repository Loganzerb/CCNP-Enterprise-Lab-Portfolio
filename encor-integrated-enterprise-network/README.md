# Integrated Enterprise Network — CCNP ENCOR Implementation Portfolio

I built a reusable enterprise network in Cisco Modeling Labs (CML) to configure and verify campus switching, first-hop redundancy, dual-stack routing, WAN routing policy, translation, segmentation, and encrypted transport within one topology. The same environment supports the next network assurance, infrastructure security, and programmability exercises. This is an ongoing implementation portfolio.

The original 31-lab ENCOR Masterclass used separate exercises. This project retains one shared campus, routing core, branch, and simulated ISP across the configuration sequence. The portfolio’s [standalone module index](../README.md#explore-the-modules) and [earlier integrated projects](../integrated-enterprise-networking/README.md) remain available separately.

## Lab design

![Ten-node CML enterprise network with a dual-distribution campus, routed core and edges, branch and ISP links, and an IPsec-protected GRE overlay](topology.svg)

[PNG copy](topology.png) · [Device inventory, wiring and addressing](topology.md) · [Progress tracker](progress.md) · [Evidence scope](scope.md)

The topology contains **five routers, three Layer 2 switches, two Alpine endpoints, and 14 physical links**. The diagram is an independently authored engineering illustration of the December 3, 2026 Eastern checkpoint. Gold dashes show the configured GRE overlay over the R2–R4 Ethernet link.

## Implementation highlights

| Work | Recorded outcome |
|---|---|
| Resilient campus | LACP stayed operational after a member failure. HSRP and VRRP each recovered after a primary gateway failure. Final switching uses static Port-channel1 and MST. |
| Dual-stack WAN routing | PC1 reached PC2 with 5/5 IPv4 and 5/5 IPv6 replies in the OSPF session. BGP exercises changed path attributes and reduced R4's received prefixes to the campus subnet while the eBGP session stayed Established. |
| Segmentation and address translation | R4's two VRFs used overlapping local addresses and independent routing tables. Four NAT/PAT trials returned 20/20 ICMP replies. Translation configuration was removed after testing. |
| Encrypted transport | R2 and R4 reported an active IKEv2/IPsec session and 5/5 GRE tunnel replies. The reported counters showed five encryptions and five decryptions, with zero send or receive errors. [GRE and IPsec](implementations/gre-ipsec/README.md) |

The outcomes above are **recorded session observations**. The saved checkpoint confirms configuration and wiring. Read each implementation to see which settings were retained, which were temporary, and what verification remains open.

## Implementation index

| Implementation | Status on December 3, 2026 |
|---|---|
| [VLANs, trunking and DTP](implementations/vlan-trunking-dtp/README.md) | Complete |
| [EtherChannel](implementations/etherchannel/README.md) | Complete |
| [Rapid PVST+ and MST](implementations/rapid-pvst-mst/README.md) | Complete |
| [STP protection](implementations/stp-protection/README.md) | Complete |
| [HSRP and VRRP](implementations/hsrp-vrrp/README.md) | Complete |
| [OSPFv2 and OSPFv3](implementations/ospfv2-ospfv3/README.md) | Complete |
| [OSPF summarization](implementations/ospf-summarization/README.md) | Partial coverage |
| [BGP](implementations/bgp-routing-policy/README.md) | Complete |
| [NAT and PAT](implementations/nat-pat/README.md) | Complete, cleaned up |
| [VRF-Lite](implementations/vrf-lite/README.md) | Complete |
| [GRE and IPsec](implementations/gre-ipsec/README.md) | Complete |
| [NTP](implementations/ntp/README.md) | Configuration complete, synchronization pending |

**Next implementation** · Flexible NetFlow. NTP synchronization remains pending. This curriculum intentionally skipped QoS and links to the separate [Enterprise WAN QoS project](../integrated-enterprise-networking/20B-ENTERPRISE-WAN-QOS/README.md).

[Cisco ENCOR v1.2 exam topics](https://learningcontent.cisco.com/documents/marketing/exam-topics/350-401-ENCORE-v1.2.pdf) · [Template for new implementations](implementation-template.md) · [Back to portfolio](../README.md)
