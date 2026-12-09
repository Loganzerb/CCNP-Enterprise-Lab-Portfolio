# RF-04 — EIGRP distribute-list direction

![RF-04 topology](topology.svg)

## Ticket

R1 must reject `172.16.30.0/24` from R2 while continuing to learn the other eligible prefixes. Keep the EIGRP AS 100 adjacency and both entries in `ROUTE-FILTER`. Start with the [initial CML lab](initial.yaml).

## Diagnosis and resolution

On R1, the original prefix list already denied the exact /24 at sequence 10 and permitted the remaining IPv4 prefixes at sequence 20. The EIGRP distribute list applied that policy to updates **sent** on GigabitEthernet0/0. R2 advertised the target network to R1 in the opposite direction.

Apply the same prefix list to incoming updates on R1.

```cisco
router eigrp 100
 no distribute-list prefix ROUTE-FILTER out GigabitEthernet0/0
 distribute-list prefix ROUTE-FILTER in GigabitEthernet0/0
```

The theory checkpoint covered an OSPF distinction. An inbound OSPF distribute list can suppress a route from the local routing table while its LSA remains in the link-state database. The practical exercise used EIGRP.

## Assessment

First attempt **20/20**, reviewed **20/20**, assistance **H0**. The corrected YAML reconstructs the recorded change. Final save confirmation and a CML boot test of that file are outstanding.

[Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png)
