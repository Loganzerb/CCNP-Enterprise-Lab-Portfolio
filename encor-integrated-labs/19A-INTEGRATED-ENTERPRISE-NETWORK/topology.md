# Lab 19A topology

The [topology illustration](README.md#lab-design) shows six devices and seven physical links from the saved CML checkpoint. The two access-to-distribution links operate as one logical trunk when LACP converges. The dashed HSRPv2 overlay represents gateway roles on shared VLANs 10 and 20. Each gateway has its own routed link to the simulated ISP.

```mermaid
flowchart LR
    R1["R1-CLIENT<br/>10.10.10.10/24 and 10.10.20.20/24"]
    SW1["SW1-ACCESS<br/>Po1, Rapid PVST+ priority 8192"]
    SW2["SW2-DIST<br/>Po1, Rapid PVST+ priority 4096"]
    R2["R2-GW-A<br/>HSRP priority 110"]
    R3["R3-GW-B<br/>HSRP priority 100"]
    R4["R4-ISP<br/>Lo0 203.0.113.100/32"]
    R1 ---|Gi0/0 to Gi0/0| SW1
    SW1 ---|Gi0/2 to Gi0/2, Po1| SW2
    SW1 ---|Gi0/3 to Gi0/3, Po1| SW2
    SW2 ---|Gi0/0 to Gi0/0| R2
    SW2 ---|Gi0/1 to Gi0/0| R3
    R2 ---|Gi0/1 to Gi0/0, Area 0| R4
    R3 ---|Gi0/1 to Gi0/1, Area 0| R4
```

## Device inventory

| Device | Saved CML definition and image | Role |
|---|---|---|
| R1-CLIENT | `iosv`, `iosv-159-3-m3` | Emulates hosts using two IP subinterfaces on a single trunk. |
| SW1-ACCESS | `iosvl2`, `iosvl2-2020` | Aggregates the client trunk onto Port-channel1. |
| SW2-DIST | `iosvl2`, `iosvl2-2020` | STP root by priority design. Provides trunks to both gateways. |
| R2-GW-A | `iosv`, `iosv-159-3-m3` | Preferred HSRP gateway. PAT egress on the `172.16.24.0/30` link. |
| R3-GW-B | `iosv`, `iosv-159-3-m3` | Standby HSRP gateway. PAT egress on the `172.16.34.0/30` link. |
| R4-ISP | `iosv`, `iosv-159-3-m3` | OSPF peer for both gateways and hosts the external test IP on Loopback0. |

The lab handoff calls the switches IOL-L2. The supplied export specifies IOSvL2, so the inventory and import prerequisites follow the saved node and image definitions. [Evidence scope](scope.md)

## Physical links

| Link | Endpoint A | Endpoint B | Use |
|---|---|---|---|
| 1 | R1 Gi0/0 | SW1 Gi0/0 | 802.1Q client trunk. |
| 2 | SW1 Gi0/2 | SW2 Gi0/2 | LACP Port-channel1 member. |
| 3 | SW1 Gi0/3 | SW2 Gi0/3 | LACP Port-channel1 member. |
| 4 | SW2 Gi0/0 | R2 Gi0/0 | 802.1Q gateway trunk. |
| 5 | SW2 Gi0/1 | R3 Gi0/0 | 802.1Q gateway trunk. |
| 6 | R2 Gi0/1 | R4 Gi0/0 | OSPF Area 0 and R2 PAT outside. |
| 7 | R3 Gi0/1 | R4 Gi0/1 | OSPF Area 0 and R3 PAT outside. |

Every switch trunk and Port-channel1 allows VLANs 10 and 20. The CML graph has no separate management network or Internet connector.

## IP addressing

| Segment | Device or gateway | Interface | Address |
|---|---|---|---|
| VLAN 10 USERS | R1-CLIENT | Gi0/0.10 | `10.10.10.10/24` |
| VLAN 10 USERS | R2-GW-A | Gi0/0.10 | `10.10.10.2/24` |
| VLAN 10 USERS | R3-GW-B | Gi0/0.10 | `10.10.10.3/24` |
| VLAN 10 USERS | Shared HSRPv2 group 10 | Virtual IP | `10.10.10.1/24` |
| VLAN 20 SERVERS | R1-CLIENT | Gi0/0.20 | `10.10.20.20/24` |
| VLAN 20 SERVERS | R2-GW-A | Gi0/0.20 | `10.10.20.2/24` |
| VLAN 20 SERVERS | R3-GW-B | Gi0/0.20 | `10.10.20.3/24` |
| VLAN 20 SERVERS | Shared HSRPv2 group 20 | Virtual IP | `10.10.20.1/24` |
| R2–R4 WAN | R2-GW-A | Gi0/1 | `172.16.24.1/30` |
| R2–R4 WAN | R4-ISP | Gi0/0 | `172.16.24.2/30` |
| R3–R4 WAN | R3-GW-B | Gi0/1 | `172.16.34.1/30` |
| R3–R4 WAN | R4-ISP | Gi0/1 | `172.16.34.2/30` |
| Simulated external endpoint | R4-ISP | Loopback0 | `203.0.113.100/32` |

R2, R3, and R4 use OSPF process 10 with router IDs `2.2.2.2`, `3.3.3.3`, and `4.4.4.4`. OSPF participation is enabled on the two point-to-point physical links and R4’s loopback through interface configuration. The saved R1 default next hop is `10.10.10.1`.

## Saved campus and gateway design

| Segment or policy | Saved behavior |
|---|---|
| Campus trunks and spanning tree | The 802.1Q trunks and Po1 carry VLANs 10 and 20. SW1 and SW2 use Gi0/2 and Gi0/3 as separate active LACP members. SW2 has Rapid PVST+ priority 4096 for both VLANs. SW1 uses 8192. |
| First-hop routing | HSRPv2 group 10 uses VIP `10.10.10.1` and group 20 uses `10.10.20.1`. R2 has priority 110 and R3 has priority 100. Preemption is configured on both gateways for both groups. |
| Provider routing | OSPFv2 process 10 in Area 0 connects each gateway to R4 on a dedicated point-to-point subnet. R4 advertises its test loopback. Campus subinterfaces do not participate in OSPF. |
| PAT selection | Standard ACL 10 includes both campus subnets. Each gateway overloads its own Gi0/1 address and maintains its own dynamic PAT state. |
| VLAN 10 ingress filter | `USERS-FILTER` is applied inbound on Gi0/0.10 on both gateways. It denies VLAN 10 ICMP echo requests to `203.0.113.100` and permits other IP traffic. VLAN 20 uses Gi0/0.20 without this filter. |

## Evidence and limits

The original handoff reports that Po1 operated on both switches, SW2 was the Rapid PVST+ root, and both gateways formed FULL adjacencies with R4 and learned its test loopback. HSRPv2 group 10 moved from R2 to R3 and returned to R2 through preemption. In separate permitted VLAN 10 PAT tests, new flows translated to `172.16.24.1` on R2 and `172.16.34.1` on R3. Separate filter tests reported five denies on each gateway. The VLAN 20 test used a temporary host route and reported permitted reachability and PAT. The saved checkpoint omits that temporary route. [Verification matrix](verification/README.md)

Raw captures and the runtime VLAN database were unavailable. Fresh CML import, boot and replay, transition timing, packet loss, session continuity, independent VLAN 20 failover, and a WAN-only failure remain unverified. The saved configuration uses one distribution switch and one simulated ISP. There is no HSRP upstream tracking or NAT state synchronization. [Evidence scope](scope.md) · [Design limits and lessons](lessons-learned.md)

[Overview](README.md) · [Operation](operation.md) · [Configurations](configs/README.md) · [Verification](verification/README.md)
