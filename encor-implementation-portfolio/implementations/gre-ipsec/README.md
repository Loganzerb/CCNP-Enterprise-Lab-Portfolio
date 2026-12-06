# 11 — GRE and IPsec: Protected branch tunnel

**Status: Complete.** I built point-to-point GRE between the enterprise edge and branch routers, applied IKEv2-negotiated ESP transport protection, and verified tunnel reachability alongside the crypto session and data-plane counters.

## Design

![R2 and R4 with a physical /30 underlay and a separate GRE overlay protected by IKEv2 and ESP transport mode](topology.svg)

[Topology PNG](topology.png) · [Project overview](../../README.md)

This independently authored diagram separates the physical link in the saved topology from the logical protected overlay.

| Layer | R2-EDGE-A | R4-BRANCH |
|---|---|---|
| Physical WAN · `198.51.100.0/30` | Gi0/1 · `198.51.100.1/30` | Gi0/0 · `198.51.100.2/30` |
| GRE overlay · `10.255.24.0/30` | Tunnel0 · `10.255.24.1/30` | Tunnel0 · `10.255.24.2/30` |

GRE supplies the routed tunnel. Transport-mode ESP protects the GRE header and its inner packet. The outer IP addresses remain available for underlay forwarding. The IPsec profile attaches protection to Tunnel0 at both ends. The 1,400-byte IP MTU leaves headroom for encapsulation, and the 1,360-byte MSS setting accounts for IPv4 and TCP base headers.

## Implementation

Selected implementation settings were checked against the saved CML configuration. Peer keyring secrets remain private.

| Component | Saved setting |
|---|---|
| IKEv2 proposal | AES-256-CBC, SHA-256 integrity, Diffie-Hellman group 14 |
| IKEv2 peer authentication | Pre-shared key on both peers |
| ESP transform | AES-256 and SHA256-HMAC in transport mode |
| Tunnel profile | `GRE-IPSEC-PROFILE` on both Tunnel0 interfaces |
| Overlay size settings | IP MTU 1400 and TCP MSS 1360 on both ends |

```cisco
crypto ikev2 proposal GRE-PROPOSAL
 encryption aes-cbc-256
 integrity sha256
 group 14
crypto ipsec transform-set GRE-TRANSFORM esp-aes 256 esp-sha256-hmac
 mode transport
crypto ipsec profile GRE-IPSEC-PROFILE
 set transform-set GRE-TRANSFORM
 set ikev2-profile GRE-IKEV2-PROFILE
!
! R2-EDGE-A tunnel settings
interface Tunnel0
 ip address 10.255.24.1 255.255.255.252
 ip mtu 1400
 ip tcp adjust-mss 1360
 tunnel source GigabitEthernet0/1
 tunnel destination 198.51.100.2
 tunnel protection ipsec profile GRE-IPSEC-PROFILE
```

R4 uses `10.255.24.2/30`, sources from Gi0/0, and targets `198.51.100.1`. The checkpoint uses group 14 for IKEv2 and omits IPsec perfect forward secrecy (PFS).

## Verification

The original CML session recorded the following results. The command column shows how to check the corresponding layer.

| Layer | Verification command | Recorded session result |
|---|---|---|
| Crypto session | `show crypto session detail` | **UP-ACTIVE**, two active IPsec SAs |
| IKEv2 | `show crypto ikev2 sa` | **READY** |
| Protected traffic | `show crypto ipsec sa` | GRE selected as IP protocol **47**, replay protection enabled |
| Overlay reachability | Source a tunnel-to-tunnel ping from the local Tunnel0 address | **5/5** protected replies |

The same verification reported **5** encapsulations, **5** encryptions, **5** decapsulations, **5** decryptions, and **5** integrity verifications. Send and receive errors were both **0**.

## Troubleshooting and limits

Start with reachability to the WAN peer from the tunnel source interface. Then check IKEv2 and ESP separately. Pair tunnel probes with the current ESP counters so that a successful ping is supported by evidence of protected forwarding.

The session tested tunnel-endpoint ICMP and recorded active security associations and counters. Application throughput, path MTU behavior, rekey behavior, and outage recovery remain unverified. The public record summarizes original session observations.

[Back to project overview](../../README.md)
