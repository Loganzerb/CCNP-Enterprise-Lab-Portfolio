# RD-04 — OSPF E2 Metrics

![Corrected ospf e2 metrics topology](topology.svg)

## Ticket

Tie-break equal E2 advertisements using the internal forwarding cost. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

R2 originally advertised an external metric of 40. Set it to 20 under OSPF 10. The verified command uses the default external type E2. R3 already advertises E2 with metric 20.

```cisco
router ospf 10
 redistribute eigrp 100 metric 20 subnets
```

## Assessment

**15/15**. Corrective configuration, operational verification and theory each earned 5/5.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
