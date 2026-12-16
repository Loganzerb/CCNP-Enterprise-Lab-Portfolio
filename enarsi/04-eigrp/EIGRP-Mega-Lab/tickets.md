# Trouble tickets

For the revised replay, change only the assigned device. Use the indicated observer for verification.

## MEGA-01 — K-value compatibility · R5

Restore AS 100 adjacency with R3. Keep stub routing.

Verify on R5 with `show ip eigrp neighbors`.

## MEGA-02 — MD5 authentication · R6

Restore authenticated peering with R4. Keep MD5.

Verify on R6 with `show ip eigrp neighbors`.

## MEGA-03 — Stub route advertisement · R5

Advertise the local static /24 while retaining stub, connected and summary policies.

Verify on R3 with `show ip route 172.31.50.0`.

## MEGA-04 — Named EIGRP adjacency · R4

Restore named IPv4 peering with R8. Preserve IPv6.

Verify on R4 with `show ip eigrp neighbors`.

## MEGA-05 — Route summarization · R3

Summarize Lo10 and Lo11 toward R1 only. Suppress both /24s on that link.

Verify on R1 with `show ip route 172.16.10.0 255.255.254.0`.

## MEGA-06 — Outbound route filtering · R7

Restore the loopback advertisement to R2 while keeping outbound filtering.

Verify on R2 with `show ip route 7.7.7.7`.

## MEGA-07 — Unequal-cost load balancing · R1

Install two unequal paths to R4 Loopback0. Preserve interface metrics in this replay.

Verify on R1 with `show ip route 4.4.4.4`.

## MEGA-08 — Static route redistribution · R7

Redistribute the static /24 and preserve the outbound policy.

Verify on R2 with `show ip route 172.31.70.0`.

## MEGA-09 — IPv6 EIGRP adjacency · R8

Restore IPv6 peering with R4 while keeping IPv4 up.

Verify on R8 with `show ipv6 eigrp neighbors`.

## MEGA-10 — IPv6 route advertisement · R8

Advertise the IPv6 loopback internally. Preserve both address families.

Verify on R4 with `show ipv6 route 2001:DB8:8::1/128`.

[Diagnosis and reference changes](troubleshooting.md) · [Recorded results](verification.md) · [Lab overview](README.md)
