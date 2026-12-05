# Final verification matrix

The December 5 private checkpoint was inspected for saved settings. The operating observations come from the recorded lab sessions. Historical tests retain their original stage, including configurations replaced or removed before the final export. This review performed no new live tests.

| Drill | Final configuration or historical state | Recorded operating evidence | Remaining limit |
|---|---|---|---|
| 01 [VLANs, trunking and DTP](implementations/vlan-trunking-dtp/README.md) | Static access ports and trunk scope retained, with DTP desirable explicitly saved at SW1 | PC1 received 5/5 ICMP replies from each of three campus routers | The export omits explicit VLAN creation; SW3’s negotiated mode still needs live inspection |
| 02 [EtherChannel](implementations/etherchannel/README.md) | Static Po1 retained; earlier LACP and PAgP stages recorded | LACP stayed operational on the surviving member during a link failure | These were three sequential configurations |
| 03 [Rapid PVST+ and MST](implementations/rapid-pvst-mst/README.md) | MST CAMPUS retained; Rapid PVST+ was an earlier stage | Alternate path and restoration in Rapid PVST+; stable MST forwarding with no inconsistent ports | MST traffic failover was skipped |
| 04 [STP protection](implementations/stp-protection/README.md) | Root Guard, Loop Guard, PortFast and BPDU Guard inspected | Stable STP operation reported | Deliberate guard-trigger tests were skipped; SW2 Gi0/0 PortFast remains a review item |
| 05 [HSRP and VRRP](implementations/hsrp-vrrp/README.md) | Both IPv4 virtual gateway groups configured | PC1 reached the applicable VIPs after failover; primary restoration verified | Convergence duration unmeasured; PC1’s saved default uses the physical gateway |
| 06 [OSPFv2 and OSPFv3](implementations/ospfv2-ospfv3/README.md) | Dual-stack process 10 and areas 0, 10 and 20 retained | Four FULL neighbors on R1 and 5/5 PC1-to-PC2 replies for each IP family | OSPF failure simulation and actual ECMP traffic distribution skipped |
| 07 [OSPF summarization](implementations/ospf-summarization/README.md) | IPv4 area ranges on R2 and R3 | Summary propagation and component suppression verified, with ECMP preserved where applicable | OSPFv3 summarization and route filtering skipped |
| 08 [BGP](implementations/bgp-routing-policy/README.md) | Loopback iBGP, eBGP and R2 outbound campus filter retained; other policy trials were temporary | Weight and local preference changed best path; R4 received prepend and MED attributes; filter reduced advertised routes | Best-path selection is separate from RIB installation; competing external paths were not tested for MED/prepending |
| 09 [NAT and PAT](implementations/nat-pat/README.md) | Historical static/dynamic NAT and interface/pool PAT removed | 20/20 ICMP replies across four separate trials, 40 hits, zero misses | Simultaneous multi-client PAT untested |
| 10 [VRF-Lite](implementations/vrf-lite/README.md) | Local R4 routing tables share an overlapping address; separate discard routes retained | 5/5 in each VRF and 0/5 in global table | Remote VRF forwarding untested |
| 11 [GRE and IPsec](implementations/gre-ipsec/README.md) | IKEv2-protected GRE over R2–R4 retained | 5/5 protected tunnel replies; five encryptions and five decryptions with zero errors | PFS and performance validation outside scope |
| 12 [NTP](implementations/ntp/README.md) | R1 master and R2 authenticated client configured | Loopback reachability and an RSPAN-observed client packet | Authenticated exchange and synchronization unverified |
| 13 QoS | Outside the executed scope | Separate Enterprise WAN QoS project | Integrated exercise omitted by design |
| 14 SNMP and syslog | Outside the executed scope | — | Review deferred |
| 15 [Flexible NetFlow](implementations/flexible-netflow/README.md) | IPv4 monitoring retained on R1 Gi1 input; v9 and the 15 s inactive timer were reported in session | Router recorded 54 flows added, 47 aged and 51 export packets sent | Collector receipt and decoding untested; test ICMP not visible in the displayed cache |
| 16 [SPAN, RSPAN and ERSPAN](implementations/span-rspan-erspan/README.md) | Historical mirroring sessions absent from the final export; original trunk/access settings retained | 5 packets per mechanism, zero kernel drops reported; ERSPAN outer GRE delivery | ERSPAN ID and inner frames were not decoded; final absence is offline checkpoint evidence |
| 17 [IP SLA and object tracking](implementations/ip-sla-object-tracking/README.md) | R1 SLA 10, track 10 and both PC2 /32 static routes retained | 15/15 replies across baseline, backup and restored primary; track and next hop changed as expected | Precise timing and physical WAN independence unverified |
| 18 Embedded Event Manager | Outside the executed scope | — | Review deferred |
| 19 [SSH and AAA](implementations/ssh-aaa/README.md) | R2 local AAA and SSH v2 retained | R1-to-R2 login and EXEC authorization succeeded; privilege 15 observed | Separate later VTY ACL test had an unconfirmed login failure |
| 20 [ACLs and CoPP](implementations/acls-copp/README.md) | R2 management ACL and CoPP plus R4 branch ACL retained | Branch ACL deny counter matched the test; CoPP showed 50 conforms and 50 exceeds; transit probe 5/5 | VTY ACL positive and negative enforcement tests were not completed |
| 21 [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) | R1 NETCONF-YANG, secure HTTP, RESTCONF and local auth retained | All eight YANG management processes observed Running | NETCONF session authentication incomplete; RESTCONF API communication skipped |

[Project overview](README.md) · [Evidence scope](scope.md) · [Progress tracker](progress.md)
