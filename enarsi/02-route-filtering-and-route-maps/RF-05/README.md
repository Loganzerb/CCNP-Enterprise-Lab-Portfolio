# RF-05 — Route-map sequencing and implicit deny

![RF-05 topology](topology.svg)

## Ticket

R1 must reject `172.16.30.0/24` and learn R2's other eligible EIGRP routes. Preserve the prefix list and the inbound route-map attachment on GigabitEthernet0/0. Start with the [initial CML lab](initial.yaml).

## Diagnosis and resolution

In the original YAML, `BLOCK-PREFIX` permits the exact /24 as a match for `route-map ROUTE-FILTER deny 10`. Sequence 10 therefore rejects that prefix. The route map ends there, so every other prefix falls through to the implicit deny.

Append one unconditional permit to R1's route map.

```cisco
route-map ROUTE-FILTER permit 20
```

A prefix that matches sequence 10 is rejected immediately. All others reach sequence 20, which has no match condition. The practical check is that R1 installs the three allowed routes from R2 while the target /24 stays absent.

## Assessment

First attempt **20/20**, reviewed **20/20**, assistance **H0**. The corrected YAML reconstructs the recorded change. Final save confirmation and a CML boot test of that file are outstanding.

[Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png)
