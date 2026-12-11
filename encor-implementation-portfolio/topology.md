# Master topology and addressing

![Campus distribution switches and access switch connect the campus client and enterprise routers to a dual-stack branch and simulated ISP](topology.svg)

![Blue, amber and green portfolio palette](../assets/topology-palette.svg)

[Topology PNG](topology.png) · [Project overview](README.md)

The diagram and tables match the private December 5, 2026 final CML checkpoint. The ten device definitions, fourteen Ethernet port pairs and interface addressing match the December 3 checkpoint. Solid links show physical Ethernet. The dashed amber link shows the logical GRE/IPsec overlay. The illustration also identifies the PC2 tracked host route and NetFlow export target retained on R1.

## Device inventory

| Device | Platform | CML image | Role |
|---|---|---|---|
| R1-CORE | CSR1000v | csr1000v-170302 | Enterprise core, FHRP and NTP reference, NetFlow exporter and IP SLA source |
| R2-EDGE-A | IOSv | iosv-159-3-m3 | Area 10 ABR, BGP edge and GRE endpoint |
| R3-EDGE-B | IOSv | iosv-159-3-m3 | Area 20 ABR and BGP edge |
| R4-BRANCH | IOSv | iosv-159-3-m3 | Branch router, VRFs, GRE endpoint and server-facing outbound ACL |
| R5-ISP | IOSv | iosv-159-3-m3 | Simulated ISP |
| SW1-DIST-A | IOSvL2 | iosvl2-2020 | Distribution A, preferred MST0/MST1 root |
| SW2-DIST-B | IOSvL2 | iosvl2-2020 | Distribution B, preferred MST2 root |
| SW3-ACCESS | IOSvL2 | iosvl2-2020 | Campus access switch with dual uplinks |
| PC1-CLIENT | Alpine Linux | alpine-3-13-2-base | Campus test endpoint |
| PC2-SERVER | Alpine Linux | alpine-3-13-2-base | Branch test endpoint |

## Physical connections

| Device A | Port A | Device B | Port B | Saved role |
|---|---|---|---|---|
| SW1-DIST-A | Gi0/0 | SW2-DIST-B | Gi0/0 | Static Port-channel1 member |
| SW1-DIST-A | Gi0/1 | SW2-DIST-B | Gi0/1 | Static Port-channel1 member |
| SW1-DIST-A | Gi0/2 | SW3-ACCESS | Gi0/0 | VLAN trunk · SW1 DTP desirable |
| SW2-DIST-B | Gi0/2 | SW3-ACCESS | Gi0/1 | Static 802.1Q trunk |
| SW1-DIST-A | Gi0/3 | R2-EDGE-A | Gi0/0 | VLAN 10 access |
| SW2-DIST-B | Gi0/3 | R3-EDGE-B | Gi0/0 | VLAN 10 access |
| SW3-ACCESS | Gi0/2 | R1-CORE | Gi1 | VLAN 10 access |
| SW3-ACCESS | Gi0/3 | PC1-CLIENT | eth0 | VLAN 10 client access |
| R2-EDGE-A | Gi0/1 | R4-BRANCH | Gi0/0 | Area 10 / eBGP / GRE underlay |
| R3-EDGE-B | Gi0/1 | R5-ISP | Gi0/0 | Area 20 / eBGP |
| R4-BRANCH | Gi0/1 | R5-ISP | Gi0/1 | Addressed interconnect outside OSPF |
| R4-BRANCH | Gi0/2 | PC2-SERVER | eth0 | Branch LAN |
| R1-CORE | Gi2 | R2-EDGE-A | Gi0/2 | Area 0 core transit |
| R1-CORE | Gi3 | R3-EDGE-B | Gi0/2 | Area 0 core transit |

Po1 uses the two SW1–SW2 wires. The configured Tunnel0 overlay uses the R2–R4 Ethernet underlay. The addressed R4–R5 interconnect is outside the saved OSPFv2 and OSPFv3 designs. See [evidence scope](scope.md) for the DTP export note and VLAN restoration checks.

## Saved IPv4 and IPv6 addresses

| Device | Interface | IPv4 | IPv6 | Routing table |
|---|---|---|---|---|
| R1-CORE | Lo0 | 1.1.1.1/32 | 2001:db8:30:1::1/128 | Global |
| R1-CORE | Gi1 | 10.30.10.1/24 | 2001:db8:30:10::1/64 | Global |
| R1-CORE | Gi2 | 10.30.12.1/30 | 2001:db8:30:12::1/64 | Global |
| R1-CORE | Gi3 | 10.30.13.1/30 | 2001:db8:30:13::1/64 | Global |
| R2-EDGE-A | Lo0 | 2.2.2.2/32 | 2001:db8:30:2::2/128 | Global |
| R2-EDGE-A | Tunnel0 | 10.255.24.1/30 | — | Global |
| R2-EDGE-A | Gi0/0 | 10.30.10.2/24 | 2001:db8:30:10::2/64 | Global |
| R2-EDGE-A | Gi0/1 | 198.51.100.1/30 | 2001:db8:30:24::1/64 | Global |
| R2-EDGE-A | Gi0/2 | 10.30.12.2/30 | 2001:db8:30:12::2/64 | Global |
| R3-EDGE-B | Lo0 | 3.3.3.3/32 | 2001:db8:30:3::3/128 | Global |
| R3-EDGE-B | Gi0/0 | 10.30.10.3/24 | 2001:db8:30:10::3/64 | Global |
| R3-EDGE-B | Gi0/1 | 203.0.113.1/30 | 2001:db8:30:35::1/64 | Global |
| R3-EDGE-B | Gi0/2 | 10.30.13.2/30 | 2001:db8:30:13::2/64 | Global |
| R4-BRANCH | Lo0 | 4.4.4.4/32 | 2001:db8:30:4::4/128 | Global |
| R4-BRANCH | Lo10 | 10.31.40.1/32 | 2001:db8:31:40::1/128 | Global |
| R4-BRANCH | Lo11 | 10.31.41.1/32 | 2001:db8:31:41::1/128 | Global |
| R4-BRANCH | Lo12 | 10.31.42.1/32 | 2001:db8:31:42::1/128 | Global |
| R4-BRANCH | Lo100 | 172.16.10.1/24 | — | CORPORATE |
| R4-BRANCH | Lo200 | 172.16.10.1/24 | — | GUEST |
| R4-BRANCH | Tunnel0 | 10.255.24.2/30 | — | Global |
| R4-BRANCH | Gi0/0 | 198.51.100.2/30 | 2001:db8:30:24::2/64 | Global |
| R4-BRANCH | Gi0/1 | 192.0.2.1/30 | 2001:db8:30:45::1/64 | Global |
| R4-BRANCH | Gi0/2 | 10.30.40.1/24 | 2001:db8:30:40::1/64 | Global |
| R5-ISP | Lo0 | 5.5.5.5/32 | 2001:db8:30:5::5/128 | Global |
| R5-ISP | Lo10 | 10.31.50.1/32 | 2001:db8:31:50::1/128 | Global |
| R5-ISP | Lo11 | 10.31.51.1/32 | 2001:db8:31:51::1/128 | Global |
| R5-ISP | Lo12 | 10.31.52.1/32 | 2001:db8:31:52::1/128 | Global |
| R5-ISP | Gi0/0 | 203.0.113.2/30 | 2001:db8:30:35::2/64 | Global |
| R5-ISP | Gi0/1 | 192.0.2.2/30 | 2001:db8:30:45::2/64 | Global |
| PC1-CLIENT | eth0 | 10.30.10.100/24 | 2001:db8:30:10::100/64 | Global |
| PC2-SERVER | eth0 | 10.30.40.100/24 | 2001:db8:30:40::64/64 | Global |

PC1 saves defaults via 10.30.10.1 and 2001:db8:30:10::1. PC2 saves defaults via 10.30.40.1 and 2001:db8:30:40::1. The historical first-hop tests used HSRPv2 group 10 at 10.30.10.254 and VRRP group 20 at 10.30.10.253. Both groups appear on the three campus routers.

[Project overview](README.md) · [Implementation index](README.md#implementation-index) · [Final verification matrix](verification.md) · [Evidence scope](scope.md)
