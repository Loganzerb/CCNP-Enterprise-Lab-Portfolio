# EIGRP-01 — Neighbor adjacency

![R1-CORE through R2-DIST to R3-BRANCH in EIGRP AS 100](topology.svg)

## Ticket

R2-DIST cannot form an AS 100 adjacency with R3-BRANCH. The core loses the branch loopback path and R3 loses its return path to 1.1.1.1/32.

[Initial CML lab](initial.yaml) · [SVG](topology.svg) · [2× PNG](topology.png)

## Isolation and repair

Compare `show ip interface brief` and `show ip eigrp neighbors` on R2. Gi0/0 toward R1 provides a working comparison. Check `show ip protocols` and `show running-config | section router eigrp` before changing addressing. Revision 3 uses 10.23.23.2/30 on R2 Gi0/1 and 10.23.23.1/30 on R3 Gi0/0. Earlier addressing used an invalid /30 host.

The initial R2 process includes the transit network but sets `passive-interface GigabitEthernet0/1`. This suppresses hellos on the branch link. Removing that line restored the neighbor and route exchange while preserving the R1 link.

Reference change on R2-DIST from the YAML comparison

```cisco
router eigrp 100
 no passive-interface GigabitEthernet0/1
```

[Corrected reference](corrected.yaml) · [Verification commands and results](verification.md) · [Section 04](../README.md)

The commands describe a replay procedure. The corrected reference has not been independently boot-tested.
