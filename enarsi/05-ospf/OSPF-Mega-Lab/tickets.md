# OSPF Mega Lab — Trouble tickets

[Lab overview](README.md) · [Topology](topology.md) · [Initial CML lab](initial.yaml)

Work through the twelve tickets in order in one running CML instance. Capture the reported symptom, compare the intended design with IOS output, and verify each repair before advancing. Use the [replay log](troubleshooting.md) to document each investigation.

| Ticket | Investigation objective | Suggested verification |
|---|---|---|
| 001 | Restore compatible Hello/Dead intervals and evaluate DR/BDR election on the broadcast segment. | `show ip ospf neighbor`, `show ip ospf interface` |
| 002 | Restore authenticated adjacency while preserving the intended authentication method. | `show ip ospf neighbor`, `show ip ospf interface` |
| 003 | Investigate OSPF interface cost and explain preferred versus alternate paths. | `show ip ospf interface`, `show ip route ospf` |
| 004 | Restore compatible area membership on the affected link. | `show ip ospf interface brief`, `show ip ospf neighbor` |
| 005 | Restore adjacency where passive-interface behavior prevents Hello exchange. | `show ip protocols`, `show ip ospf neighbor` |
| 006 | Diagnose a neighbor unable to complete database exchange and compare interface MTUs. | `show interfaces`, `show ip ospf neighbor` |
| 007 | Restore compatible stub/NSSA capabilities on the affected area. | `show ip ospf`, `show ip ospf neighbor` |
| 008 | Investigate the totally stubby area's Type 3 LSA suppression and default route. | `show ip ospf database summary`, `show ip route ospf` |
| 009 | Investigate origination of external routes inside the NSSA. | `show ip ospf database nssa-external`, `show ip route ospf` |
| 010 | Trace the translation of NSSA Type 7 LSAs into backbone Type 5 LSAs. | `show ip ospf database nssa-external`, `show ip ospf database external` |
| 011 | Examine prefix-list and route-map matching on redistribution. | `show ip prefix-list`, `show route-map`, `show ip ospf database external` |
| 012 | Compare the static route and learned OSPF route, including their prefix lengths and forwarding behavior. | `show ip route`, `show ip route 172.16.10.1`, `show ip cef 172.16.10.1` |

[Post-lab verification and evidence](verification.md)
