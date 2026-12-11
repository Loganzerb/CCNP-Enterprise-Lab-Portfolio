# RD-08 — Verification

The results below are from the practice session.

| Device and check | Recorded result |
|---|---|
| R1 route to `172.16.20.0/24` | `O E2 [110/20]` via R2. The Type 5 LSAs from both ASBRs carried tag 200. |
| R4 route to `172.16.10.0/24` | `D EX [170/51456]`, two equal-cost successors via R2 and R3, tag 100 on both. |
| Loopback reachability | R1 to R4 and R4 to R1 each returned 5/5 using the loopback source. |

Each direction checks for the tag previously assigned to routes exported from the destination domain. The deny sequence precedes the permit-and-tag sequence.

## Initial YAML and live output

The original YAML has `EIGRP-TO-OSPF deny 10` with `match tag 200` on R2. The first live `show route-map` instead showed `EIGRP-TO-OSPF permit 10` matching tag 100. The session provided diagnostic guidance to change the live sequence action from permit to deny. The follow-up output showed deny 10 matching tag 100 and permit 20 setting tag 200. The corrected YAML reaches that same final state by changing the original match from 200 to 100 and retaining the original deny action. The reason for the initial file/live mismatch was not established.

The [corrected YAML](corrected.yaml) reconstructs the verified repair. Independent reimport and boot testing, and failover testing, were outside this packaging run. IOSv TFTP bootstrap delays remain unresolved.

[Drill overview](README.md)
