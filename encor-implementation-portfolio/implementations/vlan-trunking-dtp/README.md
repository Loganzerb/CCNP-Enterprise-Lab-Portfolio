# VLANs, trunking, and DTP

VLAN segmentation established the campus switching foundation. VLAN 10 carries the shared router and client segment, while the distribution and access uplinks are configured to carry the full lab VLAN set.

**Status:** Complete in the December 3, 2026 session record. [Project overview](../../README.md)

## Lab design

![Campus VLAN topology showing router and client access ports, the distribution port channel, and both access-switch uplinks](topology.svg)

Independently drawn from the saved CML checkpoint. [Topology PNG](topology.png)

| VLAN | Purpose | Where it appears in the design |
|---|---|---|
| 10 | CORPORATE | Access ports facing R1, R2, R3, and PC1. |
| 20 | GUEST | Allowed on the campus trunks. |
| 30 | MANAGEMENT | Allowed on the campus trunks. |
| 99 | NATIVE | Native VLAN on the campus trunks. |

The interdistribution Port-channel1 and SW2–SW3 use static trunks with DTP disabled. On the SW1–SW3 uplink, the saved SW1 Gi0/2 is explicitly desirable. The session reports a desirable/auto exercise. The saved SW3 Gi0/0 configuration retains trunk parameters without an explicit switchport-mode command. Check the peer's administrative and operational modes during future verification.

## Selected implementation examples

**Saved configuration excerpt, SW2 Gi0/2.** This static link faces SW3 Gi0/1. The examples show the VLAN-related lines.

~~~ios
interface GigabitEthernet0/2
 switchport trunk encapsulation dot1q
 switchport trunk native vlan 99
 switchport trunk allowed vlan 10,20,30,99
 switchport mode trunk
 switchport nonegotiate
~~~

**Reconstructed exercise example.** The session used desirable on the initiating side and auto on the responding side. The following lines show those two roles on separate interfaces.

| Design role | Configuration |
|---|---|
| SW1 Gi0/2, initiates trunk negotiation | `switchport mode dynamic desirable` |
| SW3 Gi0/0, responds to negotiation | `switchport mode dynamic auto` |

For a VLAN 10 endpoint, use an access port with `switchport mode access` and `switchport access vlan 10`. Before configuring trunks in a fresh lab, create the four VLANs and check the active VLAN database. The export carries interface-level VLAN references but no explicit VLAN creation stanzas. That limits reconstruction from the export and does not establish whether VLANs were present in an earlier running lab.

## Verification and troubleshooting

| Check | Commands | Recorded session finding |
|---|---|---|
| Access VLAN membership | `show vlan brief`, `show interfaces Gi0/3 switchport` on SW3 | Static access ports were configured as part of the exercise. |
| Trunk state and negotiation | `show interfaces trunk`, `show interfaces Gi0/2 switchport` on SW1, and `show interfaces Gi0/0 switchport` on SW3 | The session covered static trunks and desirable/auto negotiation. |
| Client reachability | From PC1, ping `10.30.10.1`, `10.30.10.2`, and `10.30.10.3` | PC1 received **5/5 replies from each campus router**. |

When a VLAN cannot cross a trunk, compare the native VLAN and allowed VLAN lists on both sides, then distinguish VLAN database presence from interface-level references. The supplied pings test VLAN 10 reachability. Separate VLAN 20 and VLAN 30 traffic tests were not reported.

## Evidence scope

The switch port roles and router interface addresses come from the private saved export. The reachability and DTP results are recorded session observations. Fresh replay and full console transcripts are unavailable.

[EtherChannel](../etherchannel/README.md) · [Project overview](../../README.md)
