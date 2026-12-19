# RD-09 — Integrated Redistribution

![Corrected integrated redistribution topology](topology.svg)

## Ticket

Combine feedback prevention, selective redistribution, and matching seed metrics across two ASBRs. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

On R2, remove the restricted prefix from APPROVED and deny returning tag 310 in the EIGRP-to-OSPF map. Set OSPF to E1 with external metric 20 and align the EIGRP seed delay with R3 at 100 (1,000 µs). The learner’s first submitted repair already had the correct route-tagging and filtering policies. Metric correction guidance followed.

```cisco
ip prefix-list APPROVED seq 10 permit 172.16.10.0/24
!
route-map OSPF-TO-EIGRP deny 10
 match tag 420
!
route-map OSPF-TO-EIGRP permit 20
 match ip address prefix-list APPROVED
 set tag 310
!
route-map EIGRP-TO-OSPF deny 10
 match tag 310
!
route-map EIGRP-TO-OSPF permit 20
 set tag 420
!
router ospf 10
 router-id 2.2.2.2
 redistribute eigrp 100 metric 20 metric-type 1 subnets route-map EIGRP-TO-OSPF
!
router eigrp 100
 network 10.24.24.0 0.0.0.3
 redistribute ospf 10 metric 100000 100 255 1 1500 route-map OSPF-TO-EIGRP
 eigrp router-id 2.2.2.2
```

## Assessment

**10/15**. Corrective configuration and operational verification each earned 5/5. Theory earned 0/5 and reviewed credit remains deferred.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
