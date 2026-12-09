# RF-03 — Prefix-length range

![RF-03 EIGRP topology](topology.svg)

## Ticket

On R1, deny routes within `172.16.0.0/16` whose prefix lengths are /25 through /32. Permit all other eligible EIGRP routes arriving on GigabitEthernet0/0. Start with [initial.yaml](initial.yaml).

## Diagnosis and resolution

Sequence 10 of `ROUTE-FILTER` uses `deny 172.16.0.0/16 ge 24 le 32`. Its lower bound includes /24, suppressing three routes that R1 needs. Raise the lower bound to 25. For IPv4, `ge 25` alone includes /25 through /32.

```ios
ip prefix-list ROUTE-FILTER seq 10 deny 172.16.0.0/16 ge 25
ip prefix-list ROUTE-FILTER seq 20 permit 0.0.0.0/0 le 32
```

R2 also advertises `172.17.60.0/25`. Its length is within the deny range, but the network lies outside `172.16.0.0/16`, so sequence 20 permits it.

## Assessment

First attempt **15/20** with H0 (independent). After review **20/20**. The theory deduction concerned the inclusive upper bound of `le`. A prefix equal in length to that bound qualifies when its network bits and any lower bound also match.

[Corrected reconstruction](corrected.yaml) · [Recorded verification](verification.md) · [PNG topology](topology.png)
