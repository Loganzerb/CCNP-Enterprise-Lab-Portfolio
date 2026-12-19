# Topology and completed configuration reference

Build `OSPF-L2-R2-20261219`. The lab has ten IOSv routers and ten physical links. The [standardized topology diagram](TOPOLOGY.svg) depicts the completed configuration and recorded final observations. The physical wiring and addressing are shared by both YAML files. Policy differences between the original target and completed configuration are recorded below.

![Ten-router physical topology with the logical virtual backbone link shown dashed](TOPOLOGY.png)

## Routers

| Router | Router ID | Loopback0 | OSPFv2 loopback area | Role |
| --- | --- | --- | --- | --- |
| R1-CORE | 1.1.1.1 | 10.255.1.1/32 | 0 | Core / Area 30 ABR / external ASBR |
| R2-CORE | 2.2.2.2 | 10.255.2.2/32 | 0 | Core |
| R3-STUB-ABR | 3.3.3.3 | 10.255.3.3/32 | 0 | Area 10 ABR |
| R4-BRANCH | 4.4.4.4 | 10.255.4.4/32 | 10 | Area 10 branch |
| R5-NSSA-ABR | 5.5.5.5 | 10.255.5.5/32 | 0 | Area 20 ABR |
| R6-NSSA-ASBR | 6.6.6.6 | 10.255.6.6/32 | 20 | Area 20 ASBR |
| R7-EDGE | 7.7.7.7 | 10.255.7.7/32 | 0 | Core alternate path |
| R8-TRANSIT | 8.8.8.8 | 10.255.8.8/32 | 30 | Area 30 transit |
| R9-REMOTE-ABR | 9.9.9.9 | 10.255.9.9/32 | 0 | Area 30 / remote backbone ABR |
| R10-REMOTE | 10.10.10.10 | 10.255.10.10/32 | 0 | Remote backbone |

## Physical links

| Link | Endpoint A | IPv4 A | Endpoint B | IPv4 B | OSPFv2 area |
| --- | --- | --- | --- | --- | --- |
| L01 | R1 G0/0 | 10.0.12.1/30 | R2 G0/0 | 10.0.12.2/30 | 0 |
| L02 | R1 G0/1 | 10.0.17.1/30 | R7 G0/0 | 10.0.17.2/30 | 0 |
| L03 | R7 G0/1 | 10.0.27.1/30 | R2 G0/1 | 10.0.27.2/30 | 0 |
| L04 | R1 G0/2 | 10.0.13.1/30 | R3 G0/0 | 10.0.13.2/30 | 0 |
| L05 | R3 G0/1 | 10.10.34.1/30 | R4 G0/0 | 10.10.34.2/30 | 10 |
| L06 | R2 G0/2 | 10.0.25.1/30 | R5 G0/0 | 10.0.25.2/30 | 0 |
| L07 | R5 G0/1 | 10.20.56.1/30 | R6 G0/0 | 10.20.56.2/30 | 20 |
| L08 | R1 G0/3 | 10.30.18.1/30 | R8 G0/0 | 10.30.18.2/30 | 30 |
| L09 | R8 G0/1 | 10.30.89.1/30 | R9 G0/0 | 10.30.89.2/30 | 30 |
| L10 | R9 G0/1 | 10.0.90.1/30 | R10 G0/0 | 10.0.90.2/30 | 0 |

## Area policies in the completed export

| Area | Policy | Design purpose |
| --- | --- | --- |
| 0 | Backbone | Core triangle and ABR uplinks. The virtual link joins the remote R9–R10 segment logically to the backbone. |
| 10 | Ordinary stub | R3 ABR and R4 branch. Type 5 externals are blocked, with inter-area detail and a Type 3 default permitted. |
| 20 | Ordinary NSSA | R5 ABR and R6 ASBR. Local external advertisements use Type 7, with default origination by R5 and translation eligibility for R6's external prefix. |
| 30 | Normal transit | R1–R8–R9. Supports the R1–R9 virtual link. |

## Interface standards and final settings

- OSPFv2 process 1 uses exact-host `network` statements. Active physical links use broadcast network type. The intended standard is cost 1, Hello 10 / Dead 40 seconds and IPv4 MTU 1500. R2 G0/1 uses calculated cost after the override is removed.
- On R1–R2, priorities are 100 and 90. On R3–R4, the completed export has R3 G0/1 priority 0 and R4 G0/0 priority 90, making R4 eligible for DR election. R3 also has priority 100 on G0/0 toward R1. Actual DR/BDR state depends on election history and should be checked live.
- R1 G0/2 and R3 G0/0 retain MD5 authentication with key ID 1 and a common disposable training key.
- Router-identity loopbacks advertise /32s with cost 1. R4 service loopbacks use OSPF point-to-point network type to advertise their configured /24 masks.

## Services and route policy

| Owner / interface | Prefix | Configuration in completed export |
| --- | --- | --- |
| R4 Lo10 | 10.10.40.0/24, address 10.10.40.1 | Intra-area 10 |
| R4 Lo11 | 10.10.41.0/24, address 10.10.41.1 | Intra-area 10 |
| R3 aggregate | 10.10.40.0/22 | Area 10 range toward the core, including both /24s |
| R6 Lo10 | 192.0.2.0/24, address 192.0.2.1 | Connected redistribution via R6-EXPORT, with eligible Type 7 translation |
| R1 Lo10 | 198.51.100.0/24, address 198.51.100.1 | Connected redistribution via R1-EXPORT |
| R1 Lo11 | 203.0.113.0/24, address 203.0.113.1 | Connected redistribution via R1-EXPORT |
| R5 default | 0.0.0.0/0 | Static upstream via 10.0.25.1 and NSSA default origination |

The external service networks are reserved documentation prefixes simulated inside the lab. The export's Area 30 inbound Type 3 policy permits 10.255.2.2/32. The competing R2 Null0 host route for 10.255.4.4/32 has been removed.

## OSPFv3 core overlay

| Link | IPv6 A | IPv6 B | Process / area |
| --- | --- | --- | --- |
| L01 | R1 2001:db8:12::1/64 | R2 2001:db8:12::2/64 | 10 / 0 |
| L02 | R1 2001:db8:17::1/64 | R7 2001:db8:17::7/64 | 10 / 0 |
| L03 | R7 2001:db8:27::7/64 | R2 2001:db8:27::2/64 | 10 / 0 |

R1, R2 and R7 Loopback0 IPv6 addresses are `2001:db8:1::1/128`, `2001:db8:2::2/128` and `2001:db8:7::7/128`. All are assigned to Area 0 with IPv6 OSPF cost 1. The final export has OSPFv3 address-family configuration on R1 and R7 and classic IPv6 OSPF configuration on R2. The owner observed FULL adjacencies on R1 with R2 and R7.

## Differences from the original target design

The [original target-design illustration](https://github.com/Loganzerb/CCNP-Enterprise-Lab-Portfolio/blob/87a097ca12596ae38fff8758edb37b4e3979f398/ENARSI/05-OSPF/OSPF-Mega-Lab-Level-2/TOPOLOGY.svg) remains in the portfolio history. In that design, Area 10 was intended to be totally stubby, R3 was intended to be the sole DR-eligible router on the branch link, the branch summary was planned as /23, and R2 was intended to retain a floating Null0 fallback with AD 250. The actual export has ordinary stub mode, R4 as the DR-eligible endpoint, /22 aggregation and removal of the static route. The completed YAML retains these actual choices. See the [configuration comparison](TROUBLESHOOTING-LOG.md#offline-validation-and-configuration-comparison) for additional IPv6 process differences and evidence limits.

[Level 2 README](README.md)
