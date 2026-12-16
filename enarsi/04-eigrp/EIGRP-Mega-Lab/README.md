# EIGRP-Mega-Lab — Enterprise troubleshooting

![Eight IOSv routers with two core paths to R4 and a dual-stack R8 branch](topology.svg)

[SVG](topology.svg) · [2× PNG](topology.png) · [Tickets](tickets.md) · [Troubleshooting](troubleshooting.md) · [Verification](verification.md) · [Performance](performance.md)

## Persistent lab

Import [initial.yaml](initial.yaml) once in CML with IOSv 15.9(3)M3. Work in ticket order and keep prior repairs in place. For example, R5 must form a neighbor before R3 can learn the stub’s static route. R4 and R8 share one link but require separate IPv4 and IPv6 checks. Allow for initial TFTP delays. Provisioning remains an open infrastructure issue.

Twelve planned scenarios became ten delivered tickets. [MEGA-07](troubleshooting.md#mega-07) combines two R1 restrictions and explains the historical R3 delay correction. Both replay files already contain the revised delay. The [corrected reference](corrected.yaml) reconstructs the intended end state. Neither file has been independently boot-tested. The WAN key is disposable lab data.

## Interface map

Each IPv4 transit uses a /30. Each router Rn has Loopback0 n.n.n.n/32. R3 also owns 172.16.10.1/24 and 172.16.11.1/24 on Lo10 and Lo11.

| First endpoint | IPv4 | Second endpoint | IPv4 | Role |
|---|---|---|---|---|
| R1-CORE Gi0/0 | 10.12.0.1 | R2-CORE Gi0/0 | 10.12.0.2 | Preferred path to R4 |
| R1-CORE Gi0/1 | 10.13.0.1 | R3-DIST Gi0/0 | 10.13.0.2 | Alternate path and summary |
| R2-CORE Gi0/1 | 10.24.0.1 | R4-DIST Gi0/0 | 10.24.0.2 | Core to named EIGRP |
| R3-DIST Gi0/1 | 10.34.0.1 | R4-DIST Gi0/1 | 10.34.0.2 | Delay correction |
| R3-DIST Gi0/2 | 10.35.0.1 | R5-BRANCH Gi0/0 | 10.35.0.2 | Stub |
| R4-DIST Gi0/2 | 10.46.0.1 | R6-BRANCH Gi0/0 | 10.46.0.2 | MD5 |
| R2-CORE Gi0/2 | 10.27.0.1 | R7-EDGE Gi0/0 | 10.27.0.2 | Filter and redistribution |
| R4-DIST Gi0/3 | 10.48.0.1 | R8-BRANCH Gi0/0 | 10.48.0.2 | Dual stack |

R4 uses named process `ENTERPRISE` with AS 100 for each address family. R4 and R8 use 2001:DB8:48::1/64 and 2001:DB8:48::2/64 on the transit link. Their Lo0 addresses are 2001:DB8:4::1/128 and 2001:DB8:8::1/128 respectively. The Null0 statics on R5 and R7 model advertised prefixes. A route to either prefix does not prove host reachability.

[Section 04](../README.md)
