# RD-08 — Route Tagging

![Corrected route tagging topology](topology.svg)

## Ticket

Use origin tags at both ASBRs to prevent redistributed routes from returning to their originating domain. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

On R2, deny EIGRP-origin tag 200 before permitting OSPF routes and setting tag 100. In the reverse direction, deny OSPF-origin tag 100 before permitting EIGRP routes and setting tag 200. R3 retains the reference policy.

```cisco
route-map OSPF-TO-EIGRP deny 10
 match tag 200
route-map OSPF-TO-EIGRP permit 20
 set tag 100
route-map EIGRP-TO-OSPF deny 10
 match tag 100
route-map EIGRP-TO-OSPF permit 20
 set tag 200
```

## Assessment

**15/15**. Corrective configuration, operational verification and theory each earned 5/5.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
