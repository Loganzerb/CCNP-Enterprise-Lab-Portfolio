# RD-03 — OSPF E1 metrics

![R1 reaches R4's EIGRP loopback through either R2 or R3, with different OSPF costs to the two ASBRs](topology.svg)

## Ticket

R2 and R3 redistribute R4's EIGRP loopback into OSPF. R1 should choose the exit with the lower combined internal and external cost. Start with the [initial CML lab](initial.yaml).

| Requirement | Target |
| --- | --- |
| R2 redistribution | Advertise `172.16.20.0/24` into OSPF process 10 as E1 with external metric 30. |
| R3 redistribution | Preserve the E1 advertisement with external metric 20. |
| Path selection at R1 | With design costs of 10 to R2 and 100 to R3, install the E1 route through R2. |
| Scope | Change only R2. Preserve one-way EIGRP-to-OSPF redistribution. Verify the advertisements, installed route and adjacencies. No ping is required. |

## Correction

The original R2 statement was `redistribute eigrp 100 subnets metric 30 metric-type 2`. The initial file configures R2 to advertise E2 and R3 to advertise E1. The [corrected lab](corrected.yaml) changes exactly one R2 line under OSPF 10, preserving the seed of 30.

```cisco
router ospf 10
 redistribute eigrp 100 metric 30 metric-type 1 subnets
```

R1 received two Type 5 LSAs for the same prefix. With both advertisements now E1, the path through R2 costs **40** (10 + 30) and the path through R3 costs **120** (100 + 20). R1 installed `O E1 [110/40]` via `10.12.12.2`. The cost of 120 is calculated from the design and R3's advertisement. [Verification evidence](verification.md) separates the inputs from the observed route.

## Assessment

**15/15**. Corrective configuration, operational verification and the theory checkpoint each earned 5/5. **D** was correct for the *hypothetical* internal costs of 80 to R2 and 25 to R3. Those give totals of 110 and 45, so R1 would select R3 at `[110/45]`.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
