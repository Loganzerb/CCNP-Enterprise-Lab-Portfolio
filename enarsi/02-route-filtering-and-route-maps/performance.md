# Section 02 performance — Route Filtering and Route Maps

| Drill | First attempt | After review | Assistance | First-attempt result |
|---|---:|---:|---|---|
| [RF-01](RF-01/README.md) | 20/20 | 20/20 | H0 | Identified the wrong subnet in the standard ACL. |
| [RF-02](RF-02/README.md) | 18/20 | 20/20 | H0 | Solved the lab independently. Reviewed default-route versus host-route matching. |
| [RF-03](RF-03/README.md) | 15/20 | 20/20 | H0 | Solved the lab independently. Reviewed the inclusive upper length boundary of `le`. |
| [RF-04](RF-04/README.md) | 20/20 | 20/20 | H0 | Repaired the EIGRP distribute-list direction. |
| [RF-05](RF-05/README.md) | 20/20 | 20/20 | H0 | Restored acceptance of eligible routes after the explicit deny. |
| [RF-06](RF-06/README.md) | 10/20 | 20/20 | H4 | Corrected the preference value. Needed guidance to recover the match reference and catch-all. |
| [RF-07](RF-07/README.md) | 20/20 | 20/20 | H0 | Independently verified rejection, selective preference and default acceptance. |
| **Section 02** | **123/140 (87.9%)** | **140/140 (100%)** | **6 H0, 1 H4** | All seven have recorded operational verification. |

The first-attempt total combines **95/105 practical points (90.5%)** and **28/35 theory points (80.0%)**. H0 denotes independent troubleshooting. RF-06 received H4 for guided corrective configuration. The reviewed column records the outcome of guided review in the same sessions. No independent retest was recorded.

## What the missed points covered

- **RF-02.** An exact `0.0.0.0/0` entry matches the default route. A /32 identifies one host, and `0.0.0.0/0 le 32` spans every IPv4 prefix length.
- **RF-03.** `ge` and `le` include their endpoints. For example, a /28 under a matching base prefix satisfies `le 28`. In this ticket the deny range starts at /25, so an in-range /24 must pass.
- **RF-06.** A correct set value alone did not produce the intended table. The recovery required matching the defined prefix-list name, restoring unconditional permit sequence 20, and refreshing the inbound policy. R1 then accepted four routes and applied local preference 200 only to `172.16.20.0/24`. [Recorded recovery](RF-06/verification.md)

Across Sections 01 and 02, the 13 drills total **236/260 (90.8%)** on first attempt and **260/260 (100%)** after review.

[Section 02 drill index](README.md)
