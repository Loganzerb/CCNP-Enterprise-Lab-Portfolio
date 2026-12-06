# STP protection

Each switch port received protection based on its role. The distribution downlinks protect root placement, the access-switch uplinks protect against a silent BPDU loss scenario, and access ports facing routers or the client use PortFast with BPDU Guard.

**Status:** Complete in the December 3, 2026 session record. [Project overview](../../README.md)

## Lab design

![Campus switch topology identifying Root Guard, Loop Guard, protected access ports, and the SW2 Port-channel member discrepancy](topology.svg)

Independently drawn from the saved CML checkpoint. [Topology PNG](topology.png)

| Role | Saved interfaces | Protection |
|---|---|---|
| Distribution downlinks toward SW3 | SW1 Gi0/2 and SW2 Gi0/2 | Root Guard, which protects root placement against superior BPDUs on designated links. |
| SW3 uplinks toward distribution | SW3 Gi0/0 and Gi0/1 | Loop Guard, which protects applicable root or alternate ports when expected BPDUs stop. |
| Endpoint-facing access ports | SW1 Gi0/3, SW2 Gi0/3, SW3 Gi0/2 and Gi0/3 | PortFast edge and BPDU Guard. |

## Selected implementation examples

The following commands are the relevant saved directives for each role.

| Role | Saved directives |
|---|---|
| Distribution downlink | `spanning-tree guard root` |
| Access-switch uplink | `spanning-tree guard loop` |
| Endpoint-facing edge | `spanning-tree portfast edge` and `spanning-tree bpduguard enable` |

## Verification and troubleshooting

| Check | Commands for review | Recorded session finding |
|---|---|---|
| Interface protection and role | `show running-config interface GigabitEthernet0/2`, `show spanning-tree interface GigabitEthernet0/2 detail` | Protection was configured and checked against port roles. |
| General stability | `show spanning-tree mst`, `show spanning-tree inconsistentports`, `show interfaces status err-disabled` | Stable spanning-tree operation was reported. |

The guard commands establish intended behavior. Deliberate guard-trigger exercises were skipped. There is no recorded BPDU Guard err-disable test or Root Guard inconsistency test in this integrated environment.

### Checkpoint discrepancy

SW2 Gi0/0 is a static Port-channel1 member to SW1, and its saved configuration also contains `spanning-tree portfast edge`. The peer is a distribution switch, so that line does not match the endpoint-facing edge role used elsewhere. The export establishes the statement's presence. Its operational effect on the bundled trunk was not tested. The original checkpoint was left as supplied.

## Evidence scope

The configurations and physical port roles were inspected in the private checkpoint. Operational stability is a reported observation. Actual guard activation and the effect of the PortFast discrepancy remain unverified.

[Rapid PVST+ and MST](../rapid-pvst-mst/README.md) · [Project overview](../../README.md)
