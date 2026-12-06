# 12 — NTP: Internal source and authenticated client settings

**Status: Configuration complete. Synchronization and authenticated exchange pending.** I configured R1 as a lab time source and R2 to use an authenticated NTP association sourced from its loopback.

## Design

![NTP design showing the internal R1 time source, the loopback-sourced R2 association and the pending operational check](topology.svg)

[Topology PNG](topology.png) · [Project overview](../../README.md)

This independently authored diagram shows the configured NTP relationship and the direct R1–R2 physical link. The client association uses the routed loopback addresses.

| Role | Node and source interface | Saved setting |
|---|---|---|
| Internal source | R1-CORE Loopback0 · `1.1.1.1/32` | `ntp master 3` |
| Client | R2-EDGE-A Loopback0 · `2.2.2.2/32` | Server `1.1.1.1`, key ID 10, source Loopback0 |
| Authentication | Both routers | MD5 authentication, trusted key ID 10 |

The lab uses MD5 as a legacy IOS configuration exercise. The shared key value is omitted. Using loopbacks separates the configured NTP source and destination from a particular transit interface, provided routing can reach both addresses.

## Implementation

Selected commands were checked against the saved CML configuration. Both devices require the same locally supplied value for authentication key 10.

```cisco
! R1-CORE
ntp authenticate
ntp trusted-key 10
ntp source Loopback0
ntp master 3
!
! R2-EDGE-A
ntp authenticate
ntp trusted-key 10
ntp server 1.1.1.1 key 10 source Loopback0
```

## Verification

The commands are inspection examples. The recorded ping result comes from the original CML session summary.

| Check | Verification command | Evidence |
|---|---|---|
| Loopback-to-loopback IP reachability | On R2, `ping 1.1.1.1 source Loopback0` | **5/5** replies recorded in the original session |
| NTP peer reach and authentication | `show ntp associations detail` | Pending a captured exchange and source acceptance |
| Local clock synchronization | `show ntp status` | Pending a synchronized status and observed local stratum on R2 |

## Troubleshooting and limits

Use the loopback-sourced ping to check routing and the return path. If NTP does not exchange packets, check UDP/123 reachability with the same source and destination, then check that the client and server agree on key ID and the shared key value. Confirm association acceptance and local clock status separately.

The ping established IP reachability. Authenticated NTP exchange, R2 clock synchronization, and R2's operational stratum remain unverified.

[Back to project overview](../../README.md)
