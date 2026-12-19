# OSPF Mega Lab | Topology and addressing

[Lab instructions](README.md) · [Troubleshooting log](TROUBLESHOOTING-LOG.md)

This is the intended design. Use IOS output to establish the current state.

```text
                            R7-EDGE
                           /       \
                          /         \
                     R1-CORE-------R2-CORE
                        |             |
    Area 0         R3-STUB-ABR   R5-NSSA-ABR
                        |             |
    Area 10 (stub)      |             |    Area 20 (NSSA)
                    R4-BRANCH    R6-NSSA-ASBR
```

R1, R2 and R7 form a triangle in area 0. The two area border routers (ABRs) connect the backbone to areas 10 and 20. R6 is the autonomous system boundary router (ASBR) in the NSSA.

## Router inventory

All devices use OSPF process 1. The area in the Loopback0 column applies to that interface. G denotes GigabitEthernet.

| Router | Router ID | Areas | Loopback0 | Uncabled ports |
| --- | --- | --- | --- | --- |
| R1-CORE | 1.1.1.1 | 0 | 172.16.1.1/24 (0) | G0/3 |
| R2-CORE | 2.2.2.2 | 0 | 172.16.2.1/24 (0) | G0/3 |
| R3-STUB-ABR | 4.4.4.4 | 0, 10 | 172.16.3.1/24 (0) | G0/2–3 |
| R4-BRANCH | 5.5.5.5 | 10 | 172.16.10.1/24 (10) | G0/1–3 |
| R5-NSSA-ABR | 6.6.6.6 | 0, 20 | 172.16.5.1/24 (0) | G0/2–3 |
| R6-NSSA-ASBR | 7.7.7.7 | 20 | 172.16.20.1/24 (20) | G0/1–3 |
| R7-EDGE | 3.3.3.3 | 0 | 172.16.7.1/24 (0) | G0/2–3 |

## Physical links

| CML ID | Area | Subnet | Endpoint A | IPv4 A | Endpoint B | IPv4 B |
| --- | --- | --- | --- | --- | --- | --- |
| l0 | 0 | 10.0.12.0/30 | R1 G0/0 | 10.0.12.1 | R2 G0/0 | 10.0.12.2 |
| l1 | 0 | 10.0.17.0/30 | R1 G0/1 | 10.0.17.1 | R7 G0/0 | 10.0.17.2 |
| l2 | 0 | 10.0.27.0/30 | R7 G0/1 | 10.0.27.1 | R2 G0/1 | 10.0.27.2 |
| l3 | 0 | 10.0.13.0/30 | R1 G0/2 | 10.0.13.1 | R3 G0/0 | 10.0.13.2 |
| l4 | 10 | 10.10.34.0/30 | R3 G0/1 | 10.10.34.1 | R4 G0/0 | 10.10.34.2 |
| l5 | 0 | 10.0.25.0/30 | R2 G0/2 | 10.0.25.1 | R5 G0/0 | 10.0.25.2 |
| l6 | 20 | 10.20.56.0/30 | R5 G0/1 | 10.20.56.1 | R6 G0/0 | 10.20.56.2 |

## External networks

| Prefix | Local source |
| --- | --- |
| 203.0.113.0/24 | R1 static route to Null0 |
| 192.0.2.0/24 | R6 Loopback10, 192.0.2.1/24 |
