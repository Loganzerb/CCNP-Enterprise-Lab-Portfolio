# OSPFv2 and OSPFv3

I built a dual-stack, multi-area OSPF underlay. The campus and direct core links run in Area 0. R2 connects Area 10 at the branch, and R3 connects Area 20 at the simulated provider. Each router uses process 10 for OSPFv2 and OSPFv3 with the IPv6 address family.

**Status** · Complete in the lab record. Failure drills and ECMP traffic distribution remain untested.

## Lab design

![Dual-stack OSPF estate showing the Area 0 core and campus, the R2 Area 10 branch link, and the R3 Area 20 provider link](topology.svg)

Engineering diagram based on the saved CML configuration. [Topology PNG](topology.png) · [Project overview](../../README.md)

| Area | OSPF participating segments |
|---|---|
| 0 | Campus VLAN 10 joins R1 Gi1, R2 Gi0/0, and R3 Gi0/0. The two dedicated links connect R1 Gi2 to R2 Gi0/2 and R1 Gi3 to R3 Gi0/2. |
| 10 | R2 Gi0/1 connects to R4 Gi0/0. R4 advertises its server LAN and loopbacks. |
| 20 | R3 Gi0/1 connects to R5 Gi0/0. R5 advertises its loopbacks. |

R4 and R5 also have a directly cabled link on `192.0.2.0/30` and `2001:db8:30:45::/64`. Both OSPF address families omit that link in the saved checkpoint. The diagram focuses on the OSPF domain.

## Configuration and design decisions

Use distinct router IDs and a matching area on both ends of each participating segment. IPv4 OSPF is enabled by network statements. OSPFv3 is enabled under the routed interfaces for the IPv6 address family. Set both routing processes to passive by default, then allow adjacency formation where specified. On the shared campus LAN, the three router interfaces are active OSPF participants. R4's endpoint-facing interface remains passive while the server subnet is advertised.

**Selected implementation example checked against the saved R2 configuration.** The example illustrates the Area 10 handoff. Campus and core transit exceptions are documented in the topology.

```cisco
router ospf 10
 passive-interface default
 no passive-interface GigabitEthernet0/1
 network 198.51.100.0 0.0.0.3 area 10

router ospfv3 10
 router-id 2.2.2.2
 address-family ipv6 unicast
  passive-interface default
  no passive-interface GigabitEthernet0/1

interface GigabitEthernet0/1
 ospfv3 10 ipv6 area 10
```

All five routers have matching IPv4 and IPv6 OSPF router IDs in the checkpoint. The R3 OSPFv3 router ID appears under the IPv6 address family. The other routers set it on the OSPFv3 process.

## Verification and reported results

| Check | Example commands | Recorded result |
|---|---|---|
| Neighbor state | `show ip ospf neighbor`, `show ospfv3 neighbor` | Four FULL neighbors reported on R1. The session summary gives no per-family count. |
| Area participation and route learning | `show ip ospf interface brief`, `show ospfv3 interface brief`, `show ip route ospf`, `show ipv6 route ospf` | Dual-stack route learning was reported. |
| IPv4 endpoint path | PC1 `ping -c 5 10.30.40.100` | **5/5 replies**, 5.081 ms average RTT. |
| IPv6 endpoint path | PC1 `ping -6 -c 5 2001:db8:30:40::64` | **5/5 replies**, 7.368 ms average RTT. |

The results are historical observations from the session summary. The ping commands target the saved PC2 addresses and illustrate a new check.

## Troubleshooting and limits

If a route is missing, check the area and passive setting in the address family that carries it. A reachable IPv4 neighbor can coexist with a broken OSPFv3 relationship. Check route and CEF next-hop entries per destination to establish equal-cost path eligibility. The reported endpoint tests establish reachability during those runs. OSPF failure simulations, traffic distribution across ECMP members, and fresh CML replay remain untested.

[IPv4 inter-area summarization](../ospf-summarization/README.md) · [BGP routing policy](../bgp-routing-policy/README.md)
