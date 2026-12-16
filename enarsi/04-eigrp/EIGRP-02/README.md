# EIGRP-02 — Missing route advertisement

![R1-CORE through R2-DIST to R3-BRANCH in EIGRP AS 100](topology.svg)

## Ticket

Both AS 100 adjacencies work, yet the core and distribution routers lack 3.3.3.3/32. Traffic to the branch loopback has no EIGRP route.

[Initial CML lab](initial.yaml) · [SVG](topology.svg) · [2× PNG](topology.png)

## Isolation and repair

On R3-BRANCH check `show ip interface brief`, `show ip route 3.3.3.3` and `show ip protocols`. Compare `show ip eigrp interfaces` with `show running-config | section router eigrp`. An operational Loopback0 establishes a local address. The Gi0/0 adjacency to R2 proves only that the transit interface participates.

R3 initially matched only `network 10.23.23.0 0.0.0.3`. Adding the host match below enrolled Loopback0 and originated its /32 internally. Neither transit interface needed a change.

Reference change on R3-BRANCH from the YAML comparison

```cisco
router eigrp 100
 network 3.3.3.3 0.0.0.0
```

[Corrected reference](corrected.yaml) · [Verification commands and results](verification.md) · [Section 04](../README.md)

The commands describe a replay procedure. The corrected reference has not been independently boot-tested.
