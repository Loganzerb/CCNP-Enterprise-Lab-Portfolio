# RF-02 — Exact prefix-list matching

![RF-02 EIGRP topology](topology.svg)

## Ticket

Filter R2's `172.16.30.0/24` on R1 while accepting the other eligible EIGRP routes. Preserve the inbound prefix-list attachment on GigabitEthernet0/0. Start with [initial.yaml](initial.yaml).

## Diagnosis and resolution

Sequence 10 of `ROUTE-FILTER` denies the exact prefix `172.16.30.0/25`. R2 advertises a /24, so the route falls through to the catch-all permit. Replace the /25 with the advertised /24.

```ios
ip prefix-list ROUTE-FILTER seq 10 deny 172.16.30.0/24
ip prefix-list ROUTE-FILTER seq 20 permit 0.0.0.0/0 le 32
```

## Assessment

First attempt **18/20** with H0 (independent). After review **20/20**. The theory deduction concerned the default route and host routes. An exact `0.0.0.0/0` entry selects only the default route. A /32 identifies a single host. Adding `le 32` to the /0 entry covers every IPv4 prefix length.

[Corrected reconstruction](corrected.yaml) · [Recorded verification](verification.md) · [PNG topology](topology.png)
