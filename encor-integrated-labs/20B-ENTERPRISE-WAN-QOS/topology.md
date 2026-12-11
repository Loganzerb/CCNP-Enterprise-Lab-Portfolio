# Lab 20B topology and addressing

The saved topology connects five IOSv nodes (`iosv-159-3-m3`) and two Alpine Desktop nodes (`desktop-3-13-2-xfce`). The figure and port table follow the original CML interface and link definitions. Blue marks the preferred WAN path, amber the configured floating path, and green the endpoint LANs. [Evidence scope](scope.md)

![Enterprise WAN QoS architecture with client and server LANs, preferred and floating WAN paths, and recorded R2 policy results](topology.svg)

[Topology SVG](topology.svg) · [Topology PNG](topology.png) · [Verification guide](verification/README.md)

## Routed links

| Segment | First endpoint | Second endpoint |
|---|---|---|
| Client LAN `10.20.10.0/24` | PC-CLIENT `eth0` · `10.20.10.10/24` | R1-CORE `Gi0/0` · `10.20.10.1/24` |
| Core to edge A `10.20.12.0/30` | R1-CORE `Gi0/1` · `10.20.12.1/30` | R2-EDGE-A `Gi0/0` · `10.20.12.2/30` |
| Core to edge B `10.20.13.0/30` | R1-CORE `Gi0/2` · `10.20.13.1/30` | R3-EDGE-B `Gi0/0` · `10.20.13.2/30` |
| Edge A to ISP A `198.51.100.0/30` | R2-EDGE-A `Gi0/1` · `198.51.100.1/30` | R4-ISP-A `Gi0/0` · `198.51.100.2/30` |
| Edge B to ISP B `203.0.113.0/30` | R3-EDGE-B `Gi0/1` · `203.0.113.1/30` | R5-ISP-B `Gi0/0` · `203.0.113.2/30` |
| ISP interconnect `192.0.2.0/30` | R4-ISP-A `Gi0/1` · `192.0.2.1/30` | R5-ISP-B `Gi0/1` · `192.0.2.2/30` |
| Server LAN `10.20.40.0/24` | R4-ISP-A `Gi0/2` · `10.20.40.1/24` | PC-SERVER `eth0` · `10.20.40.10/24` |

PC-CLIENT uses `10.20.10.1` as its default gateway. PC-SERVER uses `10.20.40.1`.

| Router | Role | Loopback0 |
|---|---|---|
| R1-CORE | Client LAN gateway and forward-path selection | `1.1.1.1/32` |
| R2-EDGE-A | Primary branch edge and QoS enforcement | `2.2.2.2/32` |
| R3-EDGE-B | Alternate branch edge | `3.3.3.3/32` |
| R4-ISP-A | Server gateway and return-path selection | `4.4.4.4/32` |
| R5-ISP-B | Alternate transit to R4 | `5.5.5.5/32` |

## Saved static routes

| Preference | Client LAN to server LAN | Server LAN to client LAN |
|---|---|---|
| Preferred static (AD 1) | R1 → R2 → R4. R1 next hop `10.20.12.2`. | R4 → R2 → R1. R4 next hop `198.51.100.1`. |
| Floating static (AD 10) | R1 → R3 → R5 → R4. R1 next hop `10.20.13.2`. | R4 → R5 → R3 → R1. R4 next hop `192.0.2.2`. |

The R3/R5 path bypasses R2's traffic policy. The session results cover the preferred path through R2. A fresh CML import, boot, route test and QoS replay remain pending. [All static routes and next hops](configs/README.md#static-routing) · [Verification and recovery checks](verification/README.md)

## Saved QoS policy on R2-EDGE-A

R2 classifies and marks client-to-server traffic entering `Gi0/0`. The egress policy on `Gi0/1` schedules it using the assigned DSCP.

| Interface or stage | Selector or policy | Configured treatment |
|---|---|---|
| `Gi0/0` input `MARK-IN` | PC-CLIENT to PC-SERVER, UDP destination port 5001 | `VOICE` sets EF (46) |
| `Gi0/0` input `MARK-IN` | PC-CLIENT to PC-SERVER, TCP destination port 5002 | `BUSINESS` sets AF21 (18) |
| `Gi0/0` input `MARK-IN` | Remaining traffic | `class-default` sets CS0 |
| `Gi0/1` output `WAN-SHAPE` | Parent shaper | 2,000,000-bps aggregate target, invokes `WAN-OUT` |
| `WAN-OUT` child | `VOICE-EF`, DSCP EF | LLQ, `priority 1200` kbps |
| `WAN-OUT` child | `BUSINESS-AF21`, DSCP AF21 | CBWFQ, `bandwidth 300` kbps under congestion |
| `WAN-OUT` child | Remaining traffic | `class-default` |

The final checkpoint retains AF21 marking and hierarchical QoS. The temporary ingress policer and AF31 mismatch belong to earlier test phases. [Policy architecture](operation.md) · [Saved configuration excerpts](configs/README.md#saved-r2-policy)

## Verification evidence and limits

| Check | Captured or reported result |
|---|---|
| Ingress marking | CLI counters recorded 895 EF and 2,041 AF21 markings. The original lab record reported 15 cumulative CS0 markings. [Marking evidence](verification/marking.md) |
| Temporary ingress policer | The above-CIR test offered about 1.05 Mbps and delivered 500 kbps to the receiver. Router counters and iPerf both counted 932 dropped or missing datagrams. The policer was removed from the final configuration. [Policing evidence](verification/policing.md) |
| Final hierarchical QoS | The captured parent showed a 2 Mbps target. The lab record reported interface output drops rising from 155 to 575 while individual queues reported zero drops. The precise drop mechanism, shaping accuracy and scheduling guarantees remain unresolved. [Output counters and iPerf reports](verification/traffic-performance.md#final-hqos-counters) |
| AF31 fault and AF21 recovery | During the mismatch, AF31-marked TCP reached the server while bypassing the egress AF21 class. Restoring AF21 increased both ingress and egress business matches by 2,391. [Fault and recovery captures](troubleshooting/README.md#fault-and-recovery-counter-comparison) |

The [five-phase traffic comparison](verification/traffic-performance.md) retains the complete per-phase throughput, loss, and jitter table. Baseline and marking phases used individual flows. LLQ, LLQ with CBWFQ, and hierarchical QoS used concurrent flows. The workloads and IOSv platform limitations constrain performance comparisons. [Evidence scope and measurement limits](scope.md#platform-and-measurement-limits)

[Overview](README.md) · [Verification](verification/README.md) · [Evidence scope](scope.md)
