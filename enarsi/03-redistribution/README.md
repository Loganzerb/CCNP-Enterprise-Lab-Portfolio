# ENARSI Section 03 — Redistribution

**3 of 9 drills complete · 45/45 graded points.** RD-01 and RD-02 use R2 to exchange routes between OSPF process 10 and EIGRP AS 100. RD-03 adds a second redistribution router and asks which path R1 selects when both advertise the same external prefix.

| Drill | Investigation | Recorded checks |
|---|---|---|
| [RD-01 — Redistribution Direction](RD-01/README.md) | Restore reachability between the OSPF and EIGRP loopbacks. | [R1’s E2 route, R3’s external EIGRP route, and 5/5 sourced pings each way](RD-01/verification.md) |
| [RD-02 — EIGRP Seed Metric](RD-02/README.md) | Set the EIGRP seed delay to 200 (2,000 µs) on R2 and trace the imported OSPF route to R3. | [Reported distance 76,800, local metric 77,056, and 5/5 sourced pings each way](RD-02/verification.md) |
| [RD-03 — OSPF E1 Metrics](RD-03/README.md) | Compare R2 and R3 as exits to the EIGRP prefix `172.16.20.0/24`. | [Two Type 5 LSAs and R1’s E1 route through R2 with metric 40](RD-03/verification.md) |

RD-04 through RD-09 are pending. RD-04, **OSPF E2 Metrics and Tie-Breaking**, is next.

## Using the labs

Start with the investigation and topology in a drill’s README, then import its `initial.yaml` into CML. Compare the routing state with the session’s verification page after making your correction. RD-01 and RD-02 test reachability in both directions. RD-03 redistributes only from EIGRP into OSPF and checks path selection without an end-to-end ping.

Each drill includes its original starting YAML and a corrected YAML reconstructed from the recorded repair. The corrected files have not been reimported and booted for verification. The IOSv startup TFTP behavior remains unresolved.

## Initial YAML provenance

The hashes below identify the exact starting files in this release. RD-01 uses the native-style baseline from the graded session. Its packaged initial file already assigns R3 the usable address `10.23.23.1/30`.

| Drill | Source matched byte for byte | SHA-256 of `initial.yaml` |
|---|---|---|
| RD-01 | `initial.yaml` in `RD-01.zip` | `9075b9b8bc6467cf20fad0ff7fc5ba56c1b93a395e166e603fd6c8dd845373dd` |
| RD-02 | `ENARSI_RD-02_EIGRP_Seed_Metric.yaml` and `RD-02/initial.yaml` in `RD-02.zip` | `228f925d698c40278b309ffd3c306358d370b14ee813946eb653c9aa69f7919b` |
| RD-03 | `ENARSI_RD-03_OSPF_E1_Metrics.yaml` | `e0c99e1aae1ec519fab1bb08a4f2f8acbbfdf46a4e19905ac5e0796a16bd13a8` |

[Section 03 scores and grading notes](performance.md) · [ENARSI portfolio](../README.md)
