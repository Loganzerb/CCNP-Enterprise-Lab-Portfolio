# 10 — VRF-Lite: Overlapping IPv4 addresses on R4

**Status: Complete.** I used two routing contexts on the branch router to verify that separate VRFs can reuse the same IPv4 address. I then tested the address from each VRF and from the global table.

## Design

![VRF-Lite diagram showing R4's two VRFs, their overlapping loopbacks and separate Null0 routes](topology.svg)

[Topology PNG](topology.png) · [Project overview](../../README.md)

This independently authored diagram shows the local routing contexts in the saved CML checkpoint.

| IPv4 lookup context on R4-BRANCH | Route distinguisher | Local interface and address | Static discard route |
|---|---|---|---|
| CORPORATE | 65000:10 | Loopback100 · `172.16.10.1/24` | `192.168.100.0/24` via Null0 |
| GUEST | 65000:20 | Loopback200 · `172.16.10.1/24` | `192.168.200.0/24` via Null0 |
| Global table | — | Separate from the two VRF loopbacks | — |

Binding each loopback to its VRF places the connected prefix in that context. A VRF-aware ping selects that context for its route lookup. The Null0 route in each VRF installs a deliberate discard destination and gives each table a distinct entry to inspect.

## Implementation

Selected commands verified against the saved R4 configuration.

```cisco
vrf definition CORPORATE
 rd 65000:10
 address-family ipv4
 exit-address-family
vrf definition GUEST
 rd 65000:20
 address-family ipv4
 exit-address-family
interface Loopback100
 vrf forwarding CORPORATE
 ip address 172.16.10.1 255.255.255.0
interface Loopback200
 vrf forwarding GUEST
 ip address 172.16.10.1 255.255.255.0
ip route vrf CORPORATE 192.168.100.0 255.255.255.0 Null0
ip route vrf GUEST 192.168.200.0 255.255.255.0 Null0
```

## Verification

The original CML session recorded the following results. The command column shows how to inspect the equivalent state on R4.

| Lookup context | Verification command | Recorded session result |
|---|---|---|
| CORPORATE | `ping vrf CORPORATE 172.16.10.1` | **5/5** local replies |
| GUEST | `ping vrf GUEST 172.16.10.1` | **5/5** local replies |
| Global | `ping 172.16.10.1` | **0/5**, as expected for the recorded global lookup |

Use `show vrf` and `show ip route vrf CORPORATE` or `show ip route vrf GUEST` to compare interface bindings, connected entries, and the separate discard routes. If a probe fails, confirm the routing context before changing interface or IP settings. A match on a Null0 route intentionally discards the packet.

These tests establish local R4 routing-context isolation. Inter-router VRF forwarding and route leaking remain untested.

[Back to project overview](../../README.md)
