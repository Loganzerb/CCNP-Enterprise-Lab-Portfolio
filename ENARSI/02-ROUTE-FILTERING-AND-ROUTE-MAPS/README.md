# ENARSI Section 02 — Route Filtering and Route Maps

Seven two-router Cisco Modeling Labs drills trace an inbound routing policy from the configured match through to the routes R1 can install and the destinations it can reach. The first five use EIGRP AS 100. The last two use eBGP between AS 65001 and AS 65002.

| Drill | Investigation | Recorded checks |
|---|---|---|
| [RF-01 — Standard ACL route filtering](RF-01/README.md) | Identify the network blocked by a named standard ACL. | [EIGRP and sourced pings](RF-01/verification.md) |
| [RF-02 — Exact prefix-list matching](RF-02/README.md) | Match the advertised prefix length while admitting other routes. | [Prefix list and reachability](RF-02/verification.md) |
| [RF-03 — Prefix-length range](RF-03/README.md) | Allow the /24 boundary and filter more-specific routes inside a /16. | [Boundary cases](RF-03/verification.md) |
| [RF-04 — Distribute-list direction](RF-04/README.md) | Apply the existing filter to routes R1 receives from R2. | [Adjacency, routes and probes](RF-04/verification.md) |
| [RF-05 — Route-map sequencing](RF-05/README.md) | Preserve an explicit rejection while admitting the other EIGRP routes. | [Route-map and accepted routes](RF-05/verification.md) |
| [RF-06 — Route-map match and set](RF-06/README.md) | Apply local preference 200 to one BGP prefix and retain all four routes. | [Guided recovery and BGP attributes](RF-06/verification.md) |
| [RF-07 — Integrated inbound policy](RF-07/README.md) | Reject one prefix, prefer another and accept the remaining two at default preference. | [BGP, RIB and four sourced probes](RF-07/verification.md) |

## Using the labs

Import a drill's `initial.yaml` in CML (lab version `0.0.4`, image definition `iosv-159-3-m3`). Read the ticket, investigate R1, and compare your findings with the diagnosis and verification pages. Each SVG and PNG illustrates the topology in that drill's YAML.

The verification pages summarize checks performed in the original sessions. The corrected YAMLs are reconstructions of the repairs. Packaging included structural validation. Booting those files and confirming that the final live policies survived reload remain open.

## Results

**123/140** on the first attempt and **140/140** after guided review. Six drills were completed independently. RF-06 required guided configuration recovery. [Section performance and review topics](performance.md)

[ENARSI index](../README.md)
