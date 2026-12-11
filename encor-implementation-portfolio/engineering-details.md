# Integrated Enterprise Network — addressing, policies and evidence

The architecture diagram represents the private December 5, 2026 CML checkpoint. The saved network contains five routers, three Layer 2 switches, two Alpine endpoints and 14 Ethernet links. The dashed GRE/IPsec overlay uses the R2–R4 Ethernet underlay. The role and interface details below use the saved configuration. The verification table identifies observations from the recorded sessions.

[Device inventory](topology.md#device-inventory) · [All 14 Ethernet port pairs](topology.md#physical-connections) · [All 31 saved interface address rows](topology.md#saved-ipv4-and-ipv6-addresses) · [Final verification matrix](verification.md) · [Evidence scope](scope.md)

## Routed segments and tunnel

| Segment | IPv4 network | IPv6 network | Saved role |
|---|---|---|---|
| Campus VLAN 10 | `10.30.10.0/24` | `2001:db8:30:10::/64` | OSPF Area 0 and the shared HSRP/VRRP segment for R1, R2 and R3 |
| R1–R2 transit | `10.30.12.0/30` | `2001:db8:30:12::/64` | OSPF Area 0 |
| R1–R3 transit | `10.30.13.0/30` | `2001:db8:30:13::/64` | OSPF Area 0 |
| R2–R4 underlay | `198.51.100.0/30` | `2001:db8:30:24::/64` | OSPF Area 10, IPv4 eBGP and GRE underlay |
| R3–R5 transit | `203.0.113.0/30` | `2001:db8:30:35::/64` | OSPF Area 20 and IPv4 eBGP |
| R4–R5 interconnect | `192.0.2.0/30` | `2001:db8:30:45::/64` | Addressed physical link outside OSPFv2 and OSPFv3, with no BGP peering |
| R4–PC2 branch LAN | `10.30.40.0/24` | `2001:db8:30:40::/64` | Area 10 advertisement from passive R4 Gi0/2 |
| R2–R4 Tunnel0 | `10.255.24.0/30` | — | GRE overlay with IKEv2 and ESP transport protection |

PC1 uses R1’s physical addresses, `10.30.10.1` and `2001:db8:30:10::1`, as its saved defaults. PC2 uses R4’s `10.30.40.1` and `2001:db8:30:40::1`. [Complete interface addressing](topology.md#saved-ipv4-and-ipv6-addresses)

## Saved protocols and policies

| Feature | Checkpoint configuration | Implementation details |
|---|---|---|
| Campus trunks and EtherChannel | SW1 and SW2 use static Po1 across two physical members, Gi0/0 and Gi0/1 on each switch. Campus trunks carry VLANs 10, 20, 30 and 99, with VLAN 99 native. SW1 Gi0/2 uses DTP desirable toward SW3 Gi0/0. SW2 Gi0/2 to SW3 Gi0/1 uses static 802.1Q. SW3 Gi0/2 and Gi0/3 are VLAN 10 access ports. | [VLANs and DTP](implementations/vlan-trunking-dtp/README.md) · [EtherChannel](implementations/etherchannel/README.md) · [Port pairs](topology.md#physical-connections) |
| MST and protection | Region `CAMPUS`, revision 1, maps VLANs 10, 30 and 99 to MST1 and VLAN 20 to MST2. SW1 is preferred for MST0/MST1 and SW2 for MST2. Root Guard, Loop Guard, PortFast and BPDU Guard settings are documented by interface. | [MST](implementations/rapid-pvst-mst/README.md) · [STP protection](implementations/stp-protection/README.md) |
| VLAN 10 virtual gateways | R1, R2 and R3 share HSRPv2 group 10 at `10.30.10.254` and VRRP group 20 at `10.30.10.253`. The respective router priorities are 150, 120 and 100 for both groups. HSRP preemption and 1/3-second hello/hold timers are configured. | [HSRP and VRRP](implementations/hsrp-vrrp/README.md) |
| Dual-stack OSPF | OSPFv2 and OSPFv3 process 10 run across Areas 0, 10 and 20. Area 10 ABR R2 advertises `10.31.40.0/22` and Area 20 ABR R3 advertises `10.31.48.0/21` into Area 0. These are IPv4 summaries. | [OSPF underlay](implementations/ospfv2-ospfv3/README.md) · [Area ranges](implementations/ospf-summarization/README.md) |
| BGP peering and export | R1, R2 and R3 form the AS 65000 iBGP full mesh from Loopback0. R2 peers with R4 in AS 65100 and applies IPv4 route map `FILTER-OUT` outbound to `198.51.100.2`. Prefix list `CAMPUS-ONLY` permits exactly `10.30.10.0/24`. R3 peers with R5 in AS 65200. | [BGP routing policy](implementations/bgp-routing-policy/README.md) |
| Protected branch tunnel | R2 Tunnel0 uses `10.255.24.1/30`, sourced from Gi0/1. R4 Tunnel0 uses `10.255.24.2/30`, sourced from Gi0/0. Both attach the IKEv2-negotiated IPsec profile with ESP transport mode. | [GRE/IPsec settings](implementations/gre-ipsec/README.md) |
| R4 VRF-Lite | `CORPORATE` Lo100 and `GUEST` Lo200 both use `172.16.10.1/24`. `CORPORATE` uses RD `65000:10` and discards `192.168.100.0/24` through Null0. `GUEST` uses RD `65000:20` and discards `192.168.200.0/24` through Null0. | [VRF-Lite settings](implementations/vrf-lite/README.md) |
| Tracked PC2 host route | R1 IP SLA 10 probes R2 at `10.30.12.2` from Gi2. Track 10 controls the primary `10.30.40.100/32` via R2. The floating route uses R3 at `10.30.13.2` via Gi3 with administrative distance 10. | [IP SLA and object tracking](implementations/ip-sla-object-tracking/README.md) |
| Management and telemetry | R1 is the NTP master and R2 its authenticated client. On R1, Flexible NetFlow monitors IPv4 ingress on Gi1 and exports from Loopback0 to PC2 at `10.30.40.100` over UDP 2055. R1 also retains NETCONF-YANG and RESTCONF. | [NTP](implementations/ntp/README.md) · [Flexible NetFlow](implementations/flexible-netflow/README.md) · [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) |
| Infrastructure security | R1 and R2 retain SSH/AAA. R2 applies `VTY-MGMT` on inbound VTY access and `COPP-POLICY` on control-plane input. R4 applies `BRANCH-FILTER` outbound on server-facing Gi0/2. | [SSH and AAA](implementations/ssh-aaa/README.md) · [ACLs and CoPP](implementations/acls-copp/README.md) |

## Recorded verification

| Area | Recorded session result | Evidence boundary |
|---|---|---|
| Campus switching | PC1 received 5/5 replies from each campus router. MST forwarding was stable. LACP stayed operational on its surviving member in an earlier stage. | The checkpoint uses static Po1. MST traffic failover and final static-mode failover were not verified. SW3’s DTP operating mode needs live inspection. [Trunking and DTP](implementations/vlan-trunking-dtp/README.md) · [EtherChannel](implementations/etherchannel/README.md) · [MST](implementations/rapid-pvst-mst/README.md) |
| First-hop redundancy | PC1 reached each applicable IPv4 VIP after the primary gateway failed. Primary restoration was recorded. | The saved PC1 defaults use R1’s physical addresses. Convergence time and established-flow continuity were unmeasured. [HSRP and VRRP](implementations/hsrp-vrrp/README.md) |
| Dual-stack OSPF and BGP | R1 reported four FULL OSPF neighbors, with no per-family total in the session summary. PC1-to-PC2 received 5/5 replies for IPv4 and 5/5 for IPv6. R4 received only `10.30.10.0/24` from R2 after the retained outbound BGP filter was applied. | OSPF failure and ECMP traffic distribution were skipped. The filter observation concerned BGP advertisements. Competitive path choice for MED or prepending was not tested. [OSPF](implementations/ospfv2-ospfv3/README.md) · [BGP](implementations/bgp-routing-policy/README.md) |
| GRE/IPsec and VRF-Lite | The tunnel returned 5/5 protected replies, with five encryptions, five decryptions and zero errors. R4 returned 5/5 local replies in each VRF and 0/5 in the global table. | The GRE run tested tunnel-endpoint ICMP. Remote VRF forwarding, route leaking and tunnel performance remain unverified. [GRE and IPsec](implementations/gre-ipsec/README.md) · [VRF-Lite](implementations/vrf-lite/README.md) |
| IP SLA route recovery | PC2 returned 15/15 replies across primary, floating backup and restored primary. Track 10 and the installed next hop changed across the three states. | The 15 replies sum three settled-state tests during a controlled R1 Gi2 failure and restoration. Transition timing, session continuity and independent WAN failure remain unverified. [Recorded failure and recovery](implementations/ip-sla-object-tracking/README.md#recorded-failure-and-recovery) |
| Historical NAT/PAT and mirroring | Four separate NAT/PAT trials returned 20/20 replies. Local SPAN, RSPAN and ERSPAN each delivered five observed packets. | The final checkpoint omits NAT/PAT rules and mirror sessions. Multi-client PAT and decoding of the ERSPAN ID and inner frames remain unverified. [NAT/PAT](implementations/nat-pat/README.md) · [Packet mirroring](implementations/span-rspan-erspan/README.md) |
| NetFlow and access controls | R1 recorded 47 exported flow records. R2’s SSH/AAA login reached privilege 15. R4’s branch ACL matched the deny probe. R2 CoPP recorded 50 conforms and 50 exceeds, with 5/5 replies in a separate transit probe. | NetFlow collector receipt and decoding and the remaining VTY ACL checks are open. [Flexible NetFlow](implementations/flexible-netflow/README.md) · [SSH and AAA](implementations/ssh-aaa/README.md) · [ACLs and CoPP](implementations/acls-copp/README.md) |
| NTP and API services | NTP loopback reachability and one RSPAN-observed NTP client packet were recorded. All eight YANG management processes were observed running. | Authenticated NTP exchange, clock synchronization and successful client API transactions remain unverified. [NTP](implementations/ntp/README.md) · [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) |

Fresh CML import, boot and runtime replay remain open. The checkpoint omits explicit VLAN creation stanzas, and SW2 Gi0/0 retains PortFast edge on an inter-switch Po1 member. The evidence scope and drill pages record these limits and additional replay checks. [Evidence scope](scope.md#replay-and-checkpoint-details) · [Final verification matrix](verification.md) · [Engineering lessons](lessons-learned.md)
