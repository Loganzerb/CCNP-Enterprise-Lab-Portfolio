# RD-05 — RIB Eligibility

![Corrected rib eligibility topology](topology.svg)

## Ticket

Restore the OSPF route to the active RIB on R2 so EIGRP can import it. Change R2 only. Start with the [initial CML lab](initial.yaml).

## Correction

A static route for the same prefix at the default administrative distance of 1 displaced the OSPF route on R2. Remove the competing static. Keep the redistribution policy and both routing processes.

```cisco
no ip route 172.16.10.0 255.255.255.0 10.12.12.1
```

## Assessment

**15/15**. Corrective configuration, operational verification and theory each earned 5/5.

[Initial CML lab](initial.yaml) · [Corrected CML lab](corrected.yaml) · [Verification evidence](verification.md) · [PNG topology](topology.png) · [Section 03](../README.md)
