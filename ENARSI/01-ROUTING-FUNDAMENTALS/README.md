# ENARSI Section 01 — Routing Fundamentals

Six focused Cisco CML troubleshooting drills aligned with ENARSI Layer 3 routing and forwarding fundamentals. Each scenario uses two IOSv routers.

## Results

- First attempt: **113/120 (94.2%)**
- After guided theory review: **120/120** (not an independent retest)
- Practical: **90/90**; five H0 drills, one H1 drill; no corrective command assistance.
- Theory lesson: 9/10 first attempt, 10/10 after correction (separate from practical drill scoring).

| Drill | First attempt | After review | Assistance |
|---|---:|---:|---|
| [RT-01 — Administrative Distance](RT-01/README.md) | 20/20 | 20/20 | H0 |
| [RT-02 — Longest Prefix Match](RT-02/README.md) | 20/20 | 20/20 | H0 |
| [RT-03 — Recursive Next-Hop Resolution](RT-03/README.md) | 20/20 | 20/20 | H1 |
| [RT-04 — Floating Static Routes](RT-04/README.md) | 19/20 | 20/20 | H0 |
| [RT-05 — RIB and FIB](RT-05/README.md) | 17/20 | 20/20 | H0 |
| [RT-06 — Integrated Routing Troubleshooting](RT-06/README.md) | 17/20 | 20/20 | H0 |

## Usage
Import each `initial.yaml` file into CML (schema 0.0.4, iosv-159-3-m3). Start both routers and investigate the named device. Read the solution only afterward. Corrected YAMLs are reconstructed, structurally parsed, and not independently boot-tested. All six live corrections were operationally verified. Diagrams are explanatory, not screenshots.

## Lessons and review priorities
- AD compares competing routes to identical prefixes; forwarding uses longest prefix match.
- BGP next hop must be recursively reachable from the receiving router.
- Floating static backup for OSPF: AD 111–254.
- RIB stores selected routes; FIB supplies optimized forwarding lookups; adjacency supplies rewrite information. Supported IOS platforms may fall back to process switching without CEF. This is a priority review topic.

H0 = independent diagnosis; H1 = diagnostic command guidance. Verification commands are not counted as corrective assistance.

[ENARSI index](../README.md)
