# RF-06 — BGP route-map match and set

![RF-06 topology](topology.svg)

## Ticket

R1 in AS 65001 receives four prefixes from R2 in AS 65002. Give only `172.16.20.0/24` local preference 200 and retain the default of 100 for the other three. Keep all four reachable. Start with the [initial CML lab](initial.yaml).

## Original fault

R1 applied `IMPORT` inbound from `10.12.12.2`. The original sequence 10 correctly referenced `PREFERRED`, which selected exactly `172.16.20.0/24`, but set local preference **150**. The original sequence 20 already permitted the remaining prefixes. Changing 150 to 200 is the sole device-configuration delta in the reconstructed YAML.

## Guided recovery

During the attempt, the learner set 200 and introduced the spelling `PREFFERED` in the match clause. R1 showed an empty list under that name and the intended entry under `PREFERRED`. All four incoming prefixes then displayed local preference 200. After the name was corrected, sequence 20 was temporarily missing. Only the preferred prefix was accepted.

Guided recovery restored both clauses below and called for an inbound soft refresh with `clear ip bgp 10.12.12.2 soft in`. The subsequent neighbor summary showed four received prefixes.

```cisco
route-map IMPORT permit 10
 match ip address prefix-list PREFERRED
 set local-preference 200
route-map IMPORT permit 20
```

## Assessment

First attempt **10/20**, guided review **20/20**, assistance **H4**. The learner earned the independent theory and operational verification points. The recovered configuration was assessed during guided review. The corrected YAML reconstructs that final policy. Its boot and final-policy persistence remain unconfirmed.

[Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png)
