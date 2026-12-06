# IP SLA and object tracking

R1 automatically withdrew an IPv4 host route when its monitored next hop failed, then restored the route when reachability returned. The exercise verified forwarding to the same server before the failure, through the floating route, and after recovery.

**Status:** Configuration and three-phase forwarding verified in the recorded session. [Project overview](../../README.md)

## Lab design

![R1’s tracked and floating next hops for the PC2 host route with baseline, failure, and recovery results](topology.svg)

The diagram identifies R1's observed next-hop selections and the physical links available toward the branch. It is based on the saved CML checkpoint and the reported session phases. [Topology PNG](topology.png)

| Route to PC2, 10.30.40.100/32 | R1 interface | Next hop | Administrative distance | Condition |
|---|---|---|---:|---|
| Primary | Gi2 | R2 at 10.30.12.2 | 1 | Track 10 Up and next hop resolvable. |
| Floating backup | Gi3 | R3 at 10.30.13.2 | 10 | Primary route unavailable and backup next hop resolvable. |

The probe checks the directly attached primary next hop, `10.30.12.2`. This keeps the health check specific to that adjacency. The separate server probes test whether the installed path can deliver traffic in each phase. The design provides next-hop redundancy toward a shared branch network. A fault farther downstream with R2 still answering the probe falls outside this check.

## Selected implementation example

These are the relevant R1 directives checked against the private final export. IP SLA 10 uses ICMP echo, a five-second frequency, a 500 ms threshold, and a 1,000 ms timeout.

~~~ios
ip sla 10
 icmp-echo 10.30.12.2 source-interface GigabitEthernet2
  threshold 500
  timeout 1000
  frequency 5
ip sla schedule 10 life forever start-time now
track 10 ip sla 10 reachability
ip route 10.30.40.100 255.255.255.255 10.30.12.2 track 10
ip route 10.30.40.100 255.255.255.255 10.30.13.2 10
~~~

An initial schedule attempt failed because the default threshold exceeded the configured timeout. Setting the threshold to 500 ms resolved the timer relationship. This correction was ungraded because the original requirements omitted the threshold. The final checkpoint retains the operation, track, and both route statements.

## Recorded failure and recovery

| Phase | Physical action on R1 | SLA / Track 10 | Installed next hop | PC2 ping |
|---|---|---|---|---|
| Baseline | Gi2 in service | OK / Up | R2 `10.30.12.2`, AD 1 | **5/5**, 3 ms average RTT |
| Failure | Gi2 administratively shut | Timeout / Down | R3 `10.30.13.2`, AD 10 | **5/5**, 5 ms average RTT |
| Recovery | Gi2 restored | OK / Up | R2 `10.30.12.2`, AD 1 | **5/5**, 4 ms average RTT |

During the controlled failure, the primary static route withdrew and the floating route installed. When Gi2 recovered, the tracked route returned automatically. The **15/15 replies** are the sum of the three five-probe tests in the observed states. The session did not measure the transition interval, continuity of ongoing flows, or protection against loss of a fully independent WAN.

## Verification and troubleshooting

| Check | Commands for review | Evidence to compare |
|---|---|---|
| Probe configuration and result | `show ip sla configuration 10`, `show ip sla statistics 10` | Destination, source interface, timers, and return code. |
| Track state | `show track 10` | Reachability, transition, and route tracking relationship. |
| Route choice | `show ip route 10.30.40.100`, `show ip cef 10.30.40.100 detail` | Prefix length, next hop, and forwarding adjacency for each phase. |
| Interface and packet test | `show ip interface brief`, `ping 10.30.40.100 repeat 5` | Gi2 state and successful forwarding to the server after the route settles. |

An interface-down failure also affects direct next-hop resolution. These results show the combined probe, track, and routing behavior for the selected failure scenario. A test with Gi2 still up and the echo unanswered would isolate the tracking trigger from interface and next-hop loss.

## Evidence scope

The saved checkpoint establishes the configured mechanism. The failover phases and measurements are summarized from the actual session. Full CLI transcripts and new CML replay were outside this documentation pass.

[Project overview](../../README.md)
