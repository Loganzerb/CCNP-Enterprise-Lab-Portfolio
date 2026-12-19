# Lab 20A topology and addressing

The saved CML checkpoint contains eight nodes and eight Ethernet links. The portfolio illustration adds dashed paths for the R2–R3 loopback iBGP session and the R1–R4 IP SLA probe. The wiring schematic below shows the physical paths. [Portfolio illustration](topology.svg) · [PNG](topology.png)

```mermaid
flowchart LR
    USERS["PC-USERS<br/>10.20.10.10/24"]
    SERVERS["PC-SERVERS<br/>10.20.20.20/24"]
    SW1["SW1-ACCESS"]
    R1["R1-CORE<br/>Lo0 1.1.1.1/32"]
    R2["R2-EDGE-A · AS 65000<br/>Lo0 2.2.2.2/32"]
    R3["R3-EDGE-B · AS 65000<br/>Lo0 3.3.3.3/32"]
    R4["R4-ISP-A · AS 65100<br/>Lo0 4.4.4.4/32"]
    R5["R5-ISP-B · AS 65200<br/>Lo0 5.5.5.5/32"]
    USERS ---|"VLAN 10"| SW1
    SERVERS ---|"VLAN 20"| SW1
    SW1 ---|"802.1Q trunk"| R1
    R1 ---|"10.20.12.0/30 · OSPF"| R2
    R1 ---|"10.20.13.0/30 · OSPF"| R3
    R2 ---|"198.51.100.0/30 · eBGP · test fault"| R4
    R3 ---|"203.0.113.0/30 · eBGP"| R5
    R4 ---|"192.0.2.0/30 · eBGP"| R5
```

## Physical wiring

| Side A | Side B | Function |
|---|---|---|
| R1-CORE Gi0/1 · `10.20.12.1/30` | R2-EDGE-A Gi0/0 · `10.20.12.2/30` | Enterprise primary transit |
| R1-CORE Gi0/2 · `10.20.13.1/30` | R3-EDGE-B Gi0/0 · `10.20.13.2/30` | Enterprise backup transit |
| R2-EDGE-A Gi0/1 · `198.51.100.1/30` | R4-ISP-A Gi0/0 · `198.51.100.2/30` | Primary ISP handoff and test fault |
| R3-EDGE-B Gi0/1 · `203.0.113.1/30` | R5-ISP-B Gi0/0 · `203.0.113.2/30` | Backup ISP handoff |
| R4-ISP-A Gi0/1 · `192.0.2.1/30` | R5-ISP-B Gi0/1 · `192.0.2.2/30` | Inter-provider eBGP |
| R1-CORE Gi0/0 | SW1-ACCESS Gi0/0 | Trunk carrying VLANs 10 and 20 |
| SW1-ACCESS Gi0/1 | PC-USERS eth0 · `10.20.10.10/24` | VLAN 10 access |
| SW1-ACCESS Gi0/2 | PC-SERVERS eth0 · `10.20.20.20/24` | VLAN 20 access |

## Loopbacks, VLAN gateways and desktops

| Device | Interface | Address | Use |
|---|---|---|---|
| R1-CORE | Lo0 | `1.1.1.1/32` | Core loopback |
| R2-EDGE-A | Lo0 | `2.2.2.2/32` | AS 65000 iBGP endpoint |
| R3-EDGE-B | Lo0 | `3.3.3.3/32` | AS 65000 iBGP endpoint |
| R4-ISP-A | Lo0 | `4.4.4.4/32` | ISP-A origin and SLA probe target |
| R5-ISP-B | Lo0 | `5.5.5.5/32` | ISP-B origin and pinned reachability target |
| R1-CORE | Gi0/0.10 | `10.20.10.1/24` | VLAN 10 gateway |
| R1-CORE | Gi0/0.20 | `10.20.20.1/24` | VLAN 20 gateway |
| PC-USERS | eth0 | `10.20.10.10/24` | Default via `10.20.10.1` |
| PC-SERVERS | eth0 | `10.20.20.20/24` | Default via `10.20.20.1` |

The saved image definitions are IOSv `iosv-159-3-m3` on the five routers, IOSvL2 `iosvl2-2020` on SW1, and desktop `desktop-3-13-2-xfce` on both endpoints.

## Saved WAN routing and tracking

| Function | Saved configuration |
|---|---|
| Campus VLANs | SW1 Gi0/0 carries VLANs 10 and 20 over 802.1Q. Gi0/1 is VLAN 10 access and Gi0/2 is VLAN 20 access. The user and server networks are `10.20.10.0/24` and `10.20.20.0/24`. Both R1 gateway subinterfaces are passive in OSPF process 10, Area 0. |
| OSPF underlay | R1–R2 (`10.20.12.0/30`) and R1–R3 (`10.20.13.0/30`) run OSPF process 10, Area 0. The underlay carries the enterprise edge loopbacks. |
| BGP sessions | R2 and R3 peer from Lo0 in AS 65000. R2 sets `next-hop-self` toward R3. R2–R4 (AS 65100), R3–R5 (AS 65200), and R4–R5 use direct eBGP. The recorded outage targeted the R2–R4 handoff. |
| Tracked default | Track 10 controls the default via `10.20.12.2` at AD 1. The floating default uses `10.20.13.2` at AD 10. |
| IP SLA and pinned targets | IP SLA 10 sends ICMP echo from `10.20.12.1` to `4.4.4.4` every five seconds. R1 pins `4.4.4.4/32` via `10.20.12.2` and `5.5.5.5/32` via `10.20.13.2`. |
| ISP return routes | R4 routes `10.20.12.0/30` and `10.20.13.0/30` via `198.51.100.1`. R5 routes `10.20.13.0/30` via `203.0.113.1`. |

[Selected commands and neighbor endpoints](configs/README.md) · [Route selection and failover operation](operation.md)

## Recorded verification and limits

| Phase | Recorded result |
|---|---|
| Provider return routes | After the return-route repair, R1 received 5/5 replies from each loopback over its pinned host route. [Captured route lookups and sourced pings](verification/return-path.md) |
| Baseline | SLA returned OK, Track 10 was Up, and R1 installed its AD 1 default via `10.20.12.2`. [Captured baseline](verification/tracked-default.md#normal-tracked-default) |
| Primary handoff outage | R2 lost the eBGP session to R4 and the route to `4.4.4.4`. SLA timed out, Track 10 went Down, and R1 selected its AD 10 default via `10.20.13.2`. The CEF snapshot selected Gi0/2. [Captured outage](verification/tracked-default.md#upstream-failure) |
| Primary recovery | SLA returned OK, Track 10 went Up, and R1 restored its AD 1 default via `10.20.12.2`. The CEF snapshot selected Gi0/1. [Captured recovery](verification/tracked-default.md#primary-recovery) |

The CEF snapshots establish R1’s egress selection for the recorded source/destination pairs. End-to-end backup delivery, desktop delivery, Internet connectivity, and convergence duration remain unverified. Fresh CML import, boot, and runtime replay remain pending. [Verification guide](verification/README.md) · [Evidence scope](scope.md)

[Overview](README.md) · [Routing and failover operation](operation.md) · [Configurations](configs/README.md) · [Verification](verification/README.md)
