# RD-01 — Redistribution direction

![R1 and R3 reach each other's loopbacks through R2, the boundary between OSPF area 0 and EIGRP AS 100](topology.svg)

## Ticket

R1 and R3 must each learn the other's loopback prefix through R2. Start with the [initial CML lab](initial.yaml). Change only R2 and preserve both adjacencies.

| Requirement | Target |
| --- | --- |
| EIGRP into OSPF | R1 learns `172.16.20.0/24` as `O E2 [110/20]` via `10.12.12.2`. |
| OSPF into EIGRP | R3 learns `172.16.10.0/24` as `D EX [170/51456]` via `10.23.23.2`. |
| Forwarding | Source each ping from its local loopback. Both directions must work without static or default routes. |

## What changed on R2

The graded initial file already imports EIGRP into OSPF. It has no corresponding redistribution statement under EIGRP 100. During diagnosis, adding `redistribute ospf 10` alone left the OSPF prefix absent from R2's EIGRP topology table. Supplying a seed metric let EIGRP advertise it to R3. The final configuration contained both directions.

```cisco
router ospf 10
 redistribute eigrp 100 subnets
router eigrp 100
 redistribute ospf 10 metric 100000 100 255 1 1500
```

## Assessment and baseline

The graded retry earned **15/15 with diagnostic guidance**. Corrective configuration, operational verification and the theory checkpoint each earned 5/5. **C** was correct. Without a valid seed metric, EIGRP cannot use the redistributed OSPF route in this lab.

An earlier, ungraded baseline assigned R3 the broadcast address `10.23.23.3/30`. The separate three-question reinforcement scored **3/3 ungraded**. Both YAMLs here use the graded topology with `10.23.23.1/30` already on R3. The [corrected CML lab](corrected.yaml) reconstructs the final R2 change. Its YAML formatting also differs from the packaged initial file.

[Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
