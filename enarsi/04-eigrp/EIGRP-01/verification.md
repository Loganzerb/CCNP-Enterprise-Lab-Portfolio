# EIGRP-01 — Verification

On R2 use `show ip eigrp neighbors` and `show ip route eigrp`. The record establishes route type and reachability. It does not supply both route metrics.

| Check | Expected | Recorded result |
|---|---|---|
| R2 branch adjacency | R3 on Gi0/1 | Restored |
| R2 remote loopbacks | Both internal | D 1.1.1.1/32 and D 3.3.3.3/32 |
| R1 Lo0 → R3 Lo0 | Loopback reachability | 5/5 |
| R3 Lo0 → R1 Lo0 | Return reachability | 5/5 |

Replay with `ping 3.3.3.3 source 1.1.1.1` on R1 and `ping 1.1.1.1 source 3.3.3.3` on R3. Both sourced tests passed in the recorded session. No reload or persistence test is documented.

[Investigation](README.md) · [Replay comparison](corrected.yaml)
