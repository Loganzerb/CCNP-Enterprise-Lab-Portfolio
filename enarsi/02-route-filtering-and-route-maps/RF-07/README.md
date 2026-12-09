# RF-07 — Integrated Route Filtering and Route Maps

![R1 and R2 with the eBGP link and R2's advertised loopbacks](topology.svg)

## Ticket

R1 in AS 65001 learns four prefixes from R2 in AS 65002. Reject `172.16.30.0/24`, assign local preference 200 to `172.16.20.0/24`, and accept the other two prefixes at the default local preference. Make the repair on R1 and verify that the eBGP session stays established.

Start with the [initial CML lab](initial.yaml). Inspect the prefix lists, the order of the inbound route-map clauses, and the BGP detail for each advertised prefix.

## Diagnosis and repair

R1 applies `IMPORT` inbound from neighbor `10.12.12.2`. The permit entry in prefix list `BLOCK-PREFIX` correctly selects `172.16.30.0/24`. The original route-map clause, `route-map IMPORT permit 5`, accepts that match. Change sequence 5 to **deny** and retain its match statement.

```ios
route-map IMPORT deny 5
 match ip address prefix-list BLOCK-PREFIX
route-map IMPORT permit 10
 match ip address prefix-list PREFERRED
 set local-preference 200
route-map IMPORT permit 20
```

Sequence 10 gives the preferred prefix local preference 200. Sequence 20 accepts the remaining routes without setting an attribute. R1's detailed BGP output shows local preference 100 for both.

## Assessment

First attempt **20/20** · Reviewed **20/20** · **H0** (independent). The corrected YAML reconstructs the recorded running policy. Its boot behavior and the persistence of the live correction remain unconfirmed.

[Corrected CML lab](corrected.yaml) · [Recorded verification](verification.md) · [PNG topology](topology.png)
