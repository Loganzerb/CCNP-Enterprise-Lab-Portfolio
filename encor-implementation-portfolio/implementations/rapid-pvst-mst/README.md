# Rapid PVST+ and MST

The switching exercise first used per-VLAN Rapid PVST+ root placement. It then migrated the same physical campus triangle to one MST region and split the root roles by instance.

**Status:** Complete in the December 3, 2026 session record. [Project overview](../../README.md)

## Lab design

![MST campus triangle with SW1 preferred for instances 0 and 1 and SW2 preferred for instance 2](topology.svg)

Independently drawn from the saved MST configuration and physical links. [Topology PNG](topology.png)

| Saved instance | Explicit mapping | Preferred root | SW1 / SW2 priority |
|---|---|---|---|
| MST 0 | Internal spanning tree for VLANs without an explicit instance mapping | SW1-DIST-A | 24576 / 28672 |
| MST 1 | VLANs 10, 30, 99 | SW1-DIST-A | 24576 / 28672 |
| MST 2 | VLAN 20 | SW2-DIST-B | 28672 / 24576 |

A matching region name, revision, and VLAN mapping allow the switches to agree on instance membership. The diagram identifies the instance-specific root directions. Exact port roles and forwarding after a separate MST failure remain unverified.

## Selected implementation examples

**Saved configuration excerpt.** All three switches share the region settings.

~~~ios
spanning-tree mode mst
spanning-tree mst configuration
 name CAMPUS
 revision 1
 instance 1 vlan 10, 30, 99
 instance 2 vlan 20
~~~

Configure `spanning-tree mst 0-1 priority 24576` on SW1 and `spanning-tree mst 2 priority 24576` on SW2. Each sets priority 28672 for the other distribution role. Per-VLAN priority commands are also retained in the export, but MST is the configured operating mode. The session tested Rapid PVST+ as a distinct earlier stage.

## Verification and troubleshooting

| Check | Commands for review | Recorded session finding |
|---|---|---|
| Earlier Rapid PVST+ path and roots | `show spanning-tree vlan 10`, `show spanning-tree vlan 20` | Per-VLAN root placement was implemented. An alternate path activated during a distribution uplink failure, and the original path was restored afterward. |
| MST region and root placement | `show spanning-tree mst configuration`, `show spanning-tree mst 0`, `show spanning-tree mst 1`, `show spanning-tree mst 2` | SW1 was verified as root for 0 and 1, and SW2 for 2. |
| Stability after migration | `show spanning-tree inconsistentports` and the interface rows in the instance outputs | The session reported stable forwarding and no inconsistent ports. |

An unexpected root or boundary calls for comparing each switch's configured priority, region name, revision, and VLAN mapping. The recorded failure exercise occurred under Rapid PVST+. A separate MST failover traffic test was not performed.

## Evidence scope

The saved CML configuration establishes the MST settings and priorities. Root, port stability, and historical Rapid PVST+ recovery are summarized from the session. Raw console output and precise convergence timing are unavailable.

[EtherChannel](../etherchannel/README.md) · [STP protection](../stp-protection/README.md) · [Project overview](../../README.md)
