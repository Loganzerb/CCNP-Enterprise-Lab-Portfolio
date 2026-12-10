# RD-02 — EIGRP seed metric

![R2 redistributes R1's OSPF loopback into EIGRP for R3](topology.svg)

## Ticket

Mutual redistribution is in place, but R2 assigns the wrong delay to OSPF routes entering EIGRP. Start with the [initial CML lab](initial.yaml). Change only R2.

| Requirement | Target |
| --- | --- |
| Seed metric under EIGRP 100 | Bandwidth 100000 kb/s, delay 200 in tens of microseconds, reliability 255, load 1, MTU 1500 bytes. |
| EIGRP result | R3 learns `172.16.10.0/24` as `D EX [170/77056]` via `10.23.23.2`. |
| Preserve the reverse direction | R1 retains `172.16.20.0/24` as `O E2 [110/20]` via `10.12.12.2`. |
| Adjacencies and forwarding | Maintain both of R2's protocol adjacencies and loopback-sourced reachability in both directions. |

## Correction

R2's initial seed delay was 300. The sole change to the file sets it to 200, equivalent to 2000 µs. The EIGRP-to-OSPF statement remains `redistribute eigrp 100 subnets` under OSPF 10.

```cisco
router eigrp 100
 redistribute ospf 10 metric 100000 200 255 1 1500
```

R3 reported 2010 µs of total delay after accounting for its link to R2. The [verification record](verification.md) shows how the seed and the link produce R2's reported distance and R3's installed metric.

## Assessment

**15/15**. Corrective configuration, operational verification and the theory checkpoint each earned 5/5. **C** was correct. With the same bandwidth and interface characteristics, the path with lower seed delay has the lower composite metric. Both external routes retain administrative distance 170.

[Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
