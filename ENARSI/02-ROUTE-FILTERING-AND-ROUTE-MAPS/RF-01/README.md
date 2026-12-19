# RF-01 — Standard ACL route filtering

![RF-01 EIGRP topology](topology.svg)

## Ticket

R1 should learn R2's `172.16.10.0/24` and `172.16.20.0/24` routes and reject `172.16.30.0/24`. Keep the EIGRP 100 adjacency and reachability to R2's loopback. Start with [initial.yaml](initial.yaml).

## Diagnosis and resolution

R1 applies the standard ACL `ROUTE-FILTER` to inbound EIGRP updates on GigabitEthernet0/0. Its first entry denies `172.16.20.0 0.0.0.255`. This excludes the required .20 route and lets the unwanted .30 route reach the following `permit any` entry.

Change the address in the deny entry to `172.16.30.0` and keep the permit entry last. The standard ACL matches the route's network address. It does not test the prefix length.

```ios
ip access-list standard ROUTE-FILTER
 10 deny 172.16.30.0 0.0.0.255
 20 permit any
```

## Assessment

First attempt **20/20** with H0 (independent). After review **20/20**.

[Corrected reconstruction](corrected.yaml) · [Recorded verification](verification.md) · [PNG topology](topology.png)
