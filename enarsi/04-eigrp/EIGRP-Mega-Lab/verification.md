# Recorded operational evidence

All ten [ticket targets and verification commands](tickets.md) have corresponding recorded IOSv outcomes. Brackets show administrative distance and metric. D marks an internal IPv4 route and D EX an external one. Link-local addresses may change on import.

| Ticket | Observer | Recorded result |
|---|---|---|
| 01 | R5 | 10.35.0.1 on Gi0/0 |
| 02 | R6 | 10.46.0.1 on Gi0/0 |
| 03 | R3 | D EX 172.31.50.0/24 [170/53760] via 10.35.0.2 |
| 04 | R4 | Four peers including 10.48.0.2 on Gi0/3 |
| 05 | R1 | D 172.16.10.0/23 [90/514560] via 10.13.0.2 |
| 06 | R2 | D 7.7.7.7/32 [90/156160] via 10.27.0.2 |
| 07 | R1 | 4.4.4.4/32 via 10.12.0.2 metric 284192, 10.13.0.2 metric 514592. Shares 240 and 133 |
| 08 | R2 | D EX 172.31.70.0/24 [170/28160] via 10.27.0.2 |
| 09 | R8 | FE80::5054:FF:FE1F:9BA7 on Gi0/0 |
| 10 | R4 | 2001:DB8:8::1/128 internal AS 100 [90/3077120] via FE80::5054:FF:FE17:664D on Gi0/3 |

## Evidence limits

Each check demonstrates the targeted result at that moment. No final simultaneous snapshot, persistence test or failover test was supplied. Confirm MD5, stub options, outbound filtering, summary suppression toward R1 and dual-stack preservation from final configs. R1 may still receive the /24s via R2.

MEGA-07 originally had R3 reaching R4 through R1. R3 Gi0/1 showed 30,000 µs of delay. After the baseline correction, R1 installed both next hops. R2 remained the preferred path.

[Engineering analysis](troubleshooting.md) · [Lab overview](README.md)
