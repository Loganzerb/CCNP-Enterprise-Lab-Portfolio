# RD-06 — Selective Redistribution

![Corrected selective redistribution topology](topology.svg)

## Ticket

Permit two OSPF prefixes into EIGRP and exclude the restricted prefix. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

Remove the permit for `172.16.30.0/24` from `APPROVED`. The existing `OSPF-TO-EIGRP` route map admits only the two remaining exact /24 matches.

```cisco
no ip prefix-list APPROVED seq 30
```

## Assessment

**15/15**. Corrective configuration, operational verification and theory each earned 5/5.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
