# EIGRP-02 — Verification

Check `show ip eigrp neighbors` on R2 and `show ip route 3.3.3.3` on R2 and R1. Brackets show administrative distance and metric. The 256 increase is the recorded difference across one additional hop.

| Check | Expected | Recorded result |
|---|---|---|
| R2 route to 3.3.3.3/32 | Internal via R3 | D [90/130816] |
| R1 route to 3.3.3.3/32 | Internal via R2 | D [90/131072] |
| R2 neighbors | Preserve both | R1 and R3 remained up |
| R1 Lo0 → R3 Lo0 | Loopback reachability | 5/5 |
| R3 Lo0 → R1 Lo0 | Return reachability | 5/5 |

Replay with `ping 3.3.3.3 source 1.1.1.1` on R1 and `ping 1.1.1.1 source 3.3.3.3` on R3. Both sourced tests passed in the recorded session. No reload or persistence test is documented.

[Investigation](README.md) · [Replay comparison](corrected.yaml)
