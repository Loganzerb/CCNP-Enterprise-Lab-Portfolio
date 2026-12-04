# Implementation progress

Session status as of December 3, 2026 Eastern. **13 of 21 sections addressed**, including partial coverage, a configuration awaiting validation, and an intentional skip. **10 implementations are complete** within the exercise scope.

| Section | Technology | Graded | Corrected | Status |
|---|---|---:|---:|---|
| 01 | [VLANs, trunking and DTP](implementations/vlan-trunking-dtp/README.md) | 42/45 | 45/45 | Complete |
| 02 | [EtherChannel](implementations/etherchannel/README.md) | 60/60 | 60/60 | Complete |
| 03 | [Rapid PVST+ and MST](implementations/rapid-pvst-mst/README.md) | 39/39 | 39/39 | Complete |
| 04 | [STP protection](implementations/stp-protection/README.md) | 9/12 | 12/12 | Complete |
| 05 | [HSRP and VRRP](implementations/hsrp-vrrp/README.md) | 39/39 | 39/39 | Complete |
| 06 | [OSPFv2 and OSPFv3](implementations/ospfv2-ospfv3/README.md) | 96/103 | 103/103 | Complete |
| 07 | [OSPF summarization](implementations/ospf-summarization/README.md) | 3/6 | 6/6 | Partial coverage |
| 08 | [BGP](implementations/bgp-routing-policy/README.md) | 71/81 | 81/81 | Complete |
| 09 | [NAT and PAT](implementations/nat-pat/README.md) | 21/24 | 24/24 | Complete, cleaned up |
| 10 | [VRF-Lite](implementations/vrf-lite/README.md) | 17/18 | 18/18 | Complete |
| 11 | [GRE and IPsec](implementations/gre-ipsec/README.md) | 64/70 | 70/70 | Complete |
| 12 | [NTP](implementations/ntp/README.md) | 16/16 | 16/16 | Configuration complete, synchronization pending |
| 13 | QoS | — | — | Intentionally skipped |
| 14 | SNMP and syslog | — | — | Planned diagnostic review |
| 15 | Flexible NetFlow | — | — | Next implementation |
| 16 | SPAN/RSPAN/ERSPAN | — | — | Pending |
| 17 | IP SLA and object tracking | — | — | Pending |
| 18 | Embedded Event Manager | — | — | Planned |
| 19 | SSH and AAA | — | — | Pending |
| 20 | ACLs and CoPP | — | — | Pending |
| 21 | NETCONF and RESTCONF | — | — | Pending |

## Scoring

- Graded configuration points · **477/513 (93.0%)**
- Corrected configuration points · **513/513 (100%)**

These are practice configuration scores. The Cisco exam and independent assessments use separate measures. Some sessions included guidance or corrections. At the owner's request, the unsuccessful pool PAT attempt was excluded from grading and replaced by a retry. A full corrected score for OSPF summarization covers the IPv4 exercises presented, while IPv6 summarization and filtering remain outside the completed scope. NTP configuration earned its recorded score while authenticated synchronization still awaits verification.

[Project overview](README.md) · [Evidence scope](scope.md)
