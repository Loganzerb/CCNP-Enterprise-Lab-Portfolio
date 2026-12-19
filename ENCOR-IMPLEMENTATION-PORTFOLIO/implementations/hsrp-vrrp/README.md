# HSRP and VRRP

Three campus routers provide a shared first hop on VLAN 10. The exercise implemented HSRPv2 and VRRP with distinct virtual IPs, then verified gateway recovery after loss and restoration of the preferred router.

**Status:** Complete in the December 3, 2026 session record. [Project overview](../../README.md)

## Lab design

![VLAN 10 gateway redundancy showing both virtual IPs, three router priorities, and the client path through the campus switches](topology.svg)

Independently drawn from the saved CML checkpoint. [Topology PNG](topology.png)

| Router | VLAN 10 interface | Address | HSRP / VRRP priority |
|---|---|---|---|
| R1-CORE | Gi1 | 10.30.10.1/24 | 150 / 150 |
| R2-EDGE-A | Gi0/0 | 10.30.10.2/24 | 120 / 120 |
| R3-EDGE-B | Gi0/0 | 10.30.10.3/24 | 100 / 100 |

HSRPv2 group 10 uses **10.30.10.254**, hello/hold timers of 1/3 seconds, and preemption on all three routers. VRRP group 20 uses **10.30.10.253**. Both groups prefer R1 at baseline, with R2 ahead of R3 by priority. The VRRP group number 20 is independent of the VLAN ID.

## Selected implementation examples

**Saved configuration excerpt, R1 Gi1.** The two virtual gateways are attached to the same routed interface.

~~~ios
interface GigabitEthernet1
 ip address 10.30.10.1 255.255.255.0
 standby version 2
 standby 10 ip 10.30.10.254
 standby 10 timers 1 3
 standby 10 priority 150
 standby 10 preempt
 vrrp 20 ip 10.30.10.253
 vrrp 20 priority 150
~~~

The same group addresses are configured on R2 and R3 Gi0/0 with their respective priorities. R3 omits the explicit priority commands and uses the default 100 for both. The saved PC1 startup route points to R1's physical IP `10.30.10.1`. The historical exercise verified reachability to the two VIPs. It does not establish that PC1's saved default route uses a redundant gateway.

## Verification and troubleshooting

| Check | Commands for review | Recorded session finding |
|---|---|---|
| HSRP roles and timers | `show standby brief`, `show standby` | Primary-gateway failure and restoration were verified, and PC1 reached the applicable HSRP VIP after failover. |
| VRRP roles | `show vrrp brief`, `show vrrp` | Primary-gateway failure and restoration were verified, and PC1 reached the applicable VRRP VIP after failover. |
| Client path | From PC1, use `ip route`, `ip neigh`, and ping the VIP in the applicable exercise. | Recorded outcomes cover VIP reachability. They do not establish end-to-end traffic continuity. |

Compare configured priorities, group numbers, virtual IPs, timers, and the VLAN path if a router has an unexpected role. Verify the client gateway separately from a ping to an on-link virtual address.

## Evidence scope

The saved CML configuration establishes groups, priorities, addresses, and HSRP timers. Failure and restoration are reported observations. Precise failure duration and established-flow continuity were not measured.

[STP protection](../stp-protection/README.md) · [Project overview](../../README.md)
