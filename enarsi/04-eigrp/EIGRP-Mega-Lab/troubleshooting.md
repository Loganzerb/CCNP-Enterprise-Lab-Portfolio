# Enterprise EIGRP investigations

[Ticket requirements and verification commands](tickets.md) · [Recorded IOSv results](verification.md) · [Port map](README.md#interface-map)

The investigations below compare the [initial](initial.yaml) and [corrected](corrected.yaml) files. Commands are replay checks. Configuration differences describe the reference solution. Only the recorded observations establish live behavior. Each result applies at the time of its check.

## MEGA-01

### K-value compatibility on R5-BRANCH

R5 Gi0/0 could not peer with R3 Gi0/2 on 10.35.0.0/30. Without that adjacency the stub could exchange no branch routes. Compare `show ip protocols` on both ends and check `show ip eigrp neighbors` before investigating individual prefixes.

R5 alone configured `metric weights 0 1 0 1 1 0` under `router eigrp 100`. K4 differed from the peer default. The reference removes this override to restore matching metric weights and keeps stub routing. R5 then saw the expected 10.35.0.1 on Gi0/0. The neighbor check leaves static export to MEGA-03.

## MEGA-02

### MD5 authentication on R6-BRANCH

R6 Gi0/0 lost its authenticated path to R4 Gi0/2 across 10.46.0.0/30. Compare `show key chain WAN-KEY` and `show ip eigrp interfaces detail` on both sides, including the active key ID and lifetime. Inspect R4’s IPv4 af-interface and R6’s classic interface configuration.

Both specify MD5 and WAN-KEY, but key 1 on R6 used `key-string LabKey101` while R4 used `key-string LabKey100`. The replay matches R6 to R4. Different key material prevents digest validation even when chain names agree. R6 saw the expected 10.46.0.1 on Gi0/0 in `show ip eigrp neighbors`. No independent final configuration capture establishes that MD5 remained enabled.

## MEGA-03

### Stub advertisements on R5-BRANCH

R3 lacked a route to 172.31.50.0/24 even after peering recovered. On R5 compare `show ip route 172.31.50.0`, `show ip protocols` and `show running-config | section router eigrp`. The Null0 static and `redistribute static metric 1000000 100 255 1 1500` already exist.

The stub limited export to `eigrp stub connected summary`. The reference expands it to `eigrp stub connected summary static`. R3’s `show ip route 172.31.50.0` confirmed the expected external route [170/53760] via 10.35.0.2 on the Gi0/2 link to R5 Gi0/0. The route alone cannot confirm all retained stub options.

## MEGA-04

### Named IPv4 adjacency on R4-DIST

R8 Gi0/0 lacked IPv4 route exchange with R4 Gi0/3 on 10.48.0.0/30. Use `show running-config | section router eigrp` on R4. The network statement covers the link, but the IPv4 interface policy suppresses hellos.

The reference changes `passive-interface` to `no passive-interface` under `router eigrp ENTERPRISE` → `address-family ipv4 unicast autonomous-system 100` → `af-interface GigabitEthernet0/3`. R4’s `show ip eigrp neighbors` confirmed all four expected IPv4 peers including 10.48.0.2. IPv6 requires a separate test.

## MEGA-05

### Summarization toward R1-CORE

R3 advertised two component networks without the required aggregate toward R1 Gi0/1. This exposed individual branch changes to the core. Confirm Lo10 and Lo11 with `show ip route connected` and inspect `show running-config interface GigabitEthernet0/0` on R3.

The initial interface lacked a summary. The reference adds `ip summary-address eigrp 100 172.16.10.0 255.255.254.0` on R3 Gi0/0 only. The aligned /23 covers 172.16.10.0/24 and 172.16.11.0/24. R1’s `show ip route 172.16.10.0 255.255.254.0` confirmed the expected internal [90/514560] via 10.13.0.2. Check `show ip eigrp topology all-links` for each /24 by advertising neighbor. Component suppression from R3 remains unconfirmed and R2 could still offer specifics.

## MEGA-06

### Outbound prefix filtering on R7-EDGE

R2 lacked the internal path to R7 Lo0, 7.7.7.7/32. Compare `show ip protocols` and `show ip prefix-list EDGE-OUT` on R7. The loopback matches the process, but the outbound distribute-list on Gi0/0 denies it before sequence 10 can permit it.

The reference changes `ip prefix-list EDGE-OUT seq 5 deny 7.7.7.7/32` to `ip prefix-list EDGE-OUT seq 5 permit 7.7.7.7/32`. R2’s `show ip route 7.7.7.7` confirmed internal [90/156160] via 10.27.0.2 on R2 Gi0/2. The reference keeps the filter attached, though its remaining permit-all means no IPv4 prefixes are excluded. The RIB cannot establish the final attachment.

## MEGA-07

### Why increasing variance did not install the second path

R1-CORE initially installed only one path to R4-DIST Lo0, 4.4.4.4/32. Traffic could not use the R3 leg. The investigation crossed two routers because R1 could select only routes its neighbors advertised.

1. **Check local limits.** R1 had `maximum-paths 1` and `variance 1` under `router eigrp 100`. The first allowed one installed path and the second excluded higher-cost alternatives. Adjusting both still left one route. The replay uses `maximum-paths 2` and `variance 2`. The precise live commands were not captured.
2. **Trace the missing advertisement.** Compare `show ip eigrp topology all-links` on R1 and R3 with `show ip route 4.4.4.4`. In the original session R3 preferred R3 → R1 → R2 → R4 at computed distance **309792**. The direct R3 → R4 path cost **770592**. Split horizon kept R3 from advertising its selected path back out Gi0/0 to R1. Increasing variance on R1 could not create the missing advertisement.
3. **Correct the original design.** Check `show interfaces GigabitEthernet0/1` on R3 toward R4 Gi0/1. The original `delay 3000` represented 30,000 µs in ten-microsecond units. The correction to `delay 500` reduced it to 5,000 µs. This lowered the direct path’s composite metric so R3 could select R4 and advertise toward R1. Both supplied replay YAMLs already contain 500. Only R1 needs adjustment in this replay.
4. **Verify installation.** R1’s route entry then showed both paths. The IOSv observations below are authoritative for this run.

| R1 exit | Path to R4 | Next hop | Metric | Traffic share count |
|---|---|---|---:|---:|
| Gi0/0 | R1 → R2 → R4 | 10.12.0.2 | 284192 | 240 |
| Gi0/1 | R1 → R3 → R4 | 10.13.0.2 | 514592 | 133 |

### Eligibility and traffic distribution

DUAL selects a successor along a least-cost loop-free path. A neighbor’s reported distance is its own distance to the destination. The local computed distance incorporates the incoming path’s metric information and local link cost. Feasible distance is the lowest distance retained since the route last transitioned from active to passive. A feasible successor must report a distance strictly below that local feasible distance. Comparing the two final R1 metrics alone cannot prove this condition. The session record lacks a complete set of reported distances.

Variance applies after feasibility. With the reference multiplier of 2, the metric limit is 2 × 284192 = 568384. The secondary metric 514592 fits, and two installation slots allow both paths. The lower-cost path receives more forwarding weight. Counts of 240 and 133 express relative shares, not measured packet counts or throughput. No traffic distribution or failover test was captured. MEGA-07 received full credit without an assistance penalty.

Protocol references include [RFC 7868 on DUAL](https://datatracker.ietf.org/doc/html/rfc7868) and [Cisco’s unequal-cost example](https://www.cisco.com/c/en/us/support/docs/ip/enhanced-interior-gateway-routing-protocol-eigrp/13677-19.html).

## MEGA-08

### Static redistribution on R7-EDGE

R2 lacked 172.31.70.0/24 despite the outbound policy allowing it. Check `show ip route 172.31.70.0` and `show ip protocols` on R7. A Null0 static existed locally but no redistribution statement injected it into AS 100.

The reference adds `redistribute static metric 1000000 0 255 1 1500` under `router eigrp 100`. R2’s `show ip route 172.31.70.0` confirmed external [170/28160] via 10.27.0.2 across R2 Gi0/2 to R7 Gi0/0. Zero seed delay models the reported 1,000 µs total delay. The exact seed command and final outbound policy lack independent capture.

## MEGA-09

### IPv6 neighbor formation on R8-BRANCH

R8 could not exchange IPv6 routes with R4 on 2001:DB8:48::/64. Compare `show ipv6 interface brief` and `show ipv6 protocols` with the R8 IPv6 process. Gi0/0 already had `ipv6 eigrp 100`, but `passive-interface GigabitEthernet0/0` suppressed hellos under `ipv6 router eigrp 100`.

The reference removes that passive setting. R8’s `show ipv6 eigrp neighbors` confirmed R4 Gi0/3 as FE80::5054:FF:FE1F:9BA7 on local Gi0/0. Link-local values may change on import. This check did not establish simultaneous IPv4 continuity.

## MEGA-10

### IPv6 loopback origination on R8-BRANCH

R4 still lacked an internal route to 2001:DB8:8::1/128. Compare `show ipv6 eigrp interfaces` with `show running-config interface Loopback0` on R8. The address existed, but only the transit interface participated in IPv6 EIGRP.

The reference adds `ipv6 eigrp 100` to Loopback0. R4’s `show ipv6 route 2001:DB8:8::1/128` confirmed an internal AS 100 route [90/3077120] via FE80::5054:FF:FE17:664D on Gi0/3 toward R8 Gi0/0. End-to-end IPv6 forwarding and persistence remain untested in the supplied record.

[Return to the enterprise lab](README.md)
