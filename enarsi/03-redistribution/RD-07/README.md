# RD-07 — Mutual Redistribution

![Corrected mutual redistribution topology](topology.svg)

## Ticket

Restore the missing EIGRP-to-OSPF direction on R2. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

OSPF-to-EIGRP redistribution was already present with an EIGRP seed metric. Add the reverse statement under OSPF process 10.

```cisco
router ospf 10
 redistribute eigrp 100 subnets
```

## Assessment

**15/15**. Corrective configuration, operational verification and theory each earned 5/5.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
