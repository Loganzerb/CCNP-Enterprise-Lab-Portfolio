# EtherChannel

The distribution switches use two member links between SW1-DIST-A and SW2-DIST-B. The exercises compared negotiation methods and checked what happens to the logical link when one physical member fails.

**Status:** Complete in the December 3, 2026 session record. [Project overview](../../README.md)

## Lab design

![Two physical links between the IOSvL2 distribution switches forming Port-channel1](topology.svg)

Independently drawn from the saved CML checkpoint. [Topology PNG](topology.png)

Gi0/0 and Gi0/1 terminate on the matching interfaces of the opposite switch. Both members carry VLANs 10, 20, 30, and 99, with VLAN 99 native. The checkpoint uses static EtherChannel. Negotiated LACP and PAgP were separate configuration stages.

## Selected implementation examples

The mode pairs below show separate exercises. Assign the same Port-channel1 and compatible trunk settings to both members. A static bundle relies on compatible configuration at both ends.

| Stage | SW1 member command | SW2 member command | Provenance |
|---|---|---|---|
| LACP | `channel-group 1 mode active` | `channel-group 1 mode passive` | Reconstructed method example. The record establishes the active/passive pair. |
| PAgP | `channel-group 1 mode desirable` | `channel-group 1 mode auto` | Reconstructed method example. The record establishes the desirable/auto pair. |
| Static | `channel-group 1 mode on` | `channel-group 1 mode on` | Inspected on Gi0/0 and Gi0/1 of both switches in the final checkpoint. |

The historical negotiating sides are illustrative. The supplied record establishes the mode pairs and does not identify which switch initiated negotiation.

## Verification and troubleshooting

| Check | Commands for review | Recorded session finding |
|---|---|---|
| Membership and logical status | `show etherchannel summary`, `show interfaces port-channel 1`, `show interfaces trunk` | All three bundle methods were implemented and verified separately. |
| Negotiation state | `show lacp neighbor` in the LACP stage. `show pagp neighbor` in the PAgP stage. | Both negotiated methods were completed before the final static configuration. |
| Member loss and restoration | Compare `show etherchannel summary` and individual interface state before, during, and after a fault. | A member was taken down and restored during the LACP stage. Port-channel1 remained operational on the surviving link. |

An operational port channel can conceal a failed member. Check each member's state, trunk parameters, and bundle compatibility. A member test verifies bundle continuity in the reported stage. Packet-loss duration, load-sharing distribution, and final static-mode failover were not reported.

## Evidence scope

The private checkpoint establishes final static configuration. Method transitions and the LACP member test come from the session record. SW2 Gi0/0 also retains an unexpected PortFast edge statement. See the [STP protection review](../stp-protection/README.md#checkpoint-discrepancy) for the interface-role discrepancy.

[VLANs and trunking](../vlan-trunking-dtp/README.md) · [Rapid PVST+ and MST](../rapid-pvst-mst/README.md) · [Project overview](../../README.md)
