# SPAN, RSPAN and ERSPAN

I tested three ways to copy traffic for analysis. Local SPAN delivered switch-port copies to the attached analyzer. RSPAN carried copies over a temporary Layer 2 VLAN. ERSPAN sent encapsulated copies to a routed endpoint. Each result is a separate historical test.

**Status** · Packet delivery verified in all three exercises. The December 5 checkpoint retains the normal switching configuration and contains no mirror sessions. Practice score 25/26 graded and 26/26 corrected.

## Local SPAN

![SW3 local SPAN copies traffic in both directions on Gi0/2 to PC1 through Gi0/3](topology-local-span.svg)

Engineering diagram of the historical test on saved CML wiring. [Topology PNG](topology-local-span.png)

On SW3-ACCESS, session 1 mirrored both directions of Gi0/2 toward R1-CORE. Gi0/3 delivered the copies to PC1-CLIENT on eth0.

**Reconstructed example from the recorded settings.**

```cisco
monitor session 1 source interface GigabitEthernet0/2 both
monitor session 1 destination interface GigabitEthernet0/3
```

Use `show monitor session 1` to check source/destination bindings, then capture on the analyzer. The session record confirms a local session and **five packets captured with zero kernel drops**. They included VRRP, an IPv6 router advertisement, HSRP, and BGP. The captured BGP unicast addressed to R1 supplied evidence that the analyzer received a copy.

The session record reports removal after testing and restoration of PC1's port to static access VLAN 10. The final SW3 export confirms Gi0/3 static access VLAN 10 and no session statement. Practice score 5/5.

## Remote SPAN

![SW1 mirrors its R2-facing Gi0/3 into RSPAN VLAN 999 and SW3 delivers the copies to PC1](topology-rspan.svg)

Engineering diagram of the historical test on saved CML wiring. [Topology PNG](topology-rspan.png)

| Role | Historical session 1 setting |
|---|---|
| Source switch SW1-DIST-A | Both directions of Gi0/3 toward R2-EDGE-A feed remote-span VLAN 999. |
| Transport | SW1 Gi0/2 connects to SW3 Gi0/0. VLAN 999 was configured as `remote-span` at both ends and added without removing existing allowed VLANs. |
| Destination switch SW3-ACCESS | Receives VLAN 999 and mirrors to Gi0/3, connected to PC1 eth0. |

**Reconstructed examples from the recorded settings.**

SW1 source and transport:

```cisco
vlan 999
 remote-span
exit
interface GigabitEthernet0/2
 switchport trunk allowed vlan add 999
exit
monitor session 1 source interface GigabitEthernet0/3 both
monitor session 1 destination remote vlan 999
```

SW3 transport and destination:

```cisco
vlan 999
 remote-span
exit
interface GigabitEthernet0/0
 switchport trunk allowed vlan add 999
exit
monitor session 1 source remote vlan 999
monitor session 1 destination interface GigabitEthernet0/3
```

Use `show monitor session 1` on both switches, plus `show vlan remote-span` and `show interfaces trunk` to check transport. The session record reports VLAN 999 active and forwarding, **five packets captured with zero kernel drops**, and HSRP, VRRP, and NTP observed. The analyzer received a copy of the unicast NTP client packet from `2.2.2.2` to `1.1.1.1`. That observation establishes remote mirror delivery for that packet.

The lab record confirms removal of both sessions and VLAN 999 and restoration of trunk VLANs 10, 20, 30, and 99. The saved transport-port allow lists match and the exported switch configurations contain no RSPAN session or VLAN 999 references. Practice scores 7/7 for the source and 6/6 for the destination.

## ERSPAN

![R1 mirrors both directions of Gi1, encapsulates copies from 1.1.1.1, and sends GRE to PC2 for capture](topology-erspan.svg)

Engineering diagram of the historical test. The dashed arrow shows GRE delivery over the routed lab. [Topology PNG](topology-erspan.png)

R1-CORE session 1 was an ERSPAN source on Gi1 in both directions. It set origin `1.1.1.1`, destination `10.30.40.100`, and ERSPAN ID 100. The observed session MTU was 1464 and the final test state was administratively enabled.

**Reconstructed example from the recorded settings.**

```cisco
monitor session 1 type erspan-source
 source interface GigabitEthernet1 both
 destination
  erspan-id 100
  ip address 10.30.40.100
  origin ip address 1.1.1.1
 exit
 no shutdown
```

The initial attempt omitted administrative activation. Adding `no shutdown` corrected it. Use `show monitor session 1` to confirm the source, destination, and enable state before inspecting the capture.

**Command used on PC2 in the original session:**

```sh
sudo timeout 20 tcpdump -ni eth0 -vv -c 5 'ip proto 47 and src host 1.1.1.1'
```

The captured-packet summary records **five packets and zero kernel drops**. It reports outer IPv4 source `1.1.1.1`, destination `10.30.40.100`, GRE IP protocol 47, GRE protocol type `0x88BE`, and sequence numbers 253–257. That evidence establishes encapsulated delivery to PC2. Explicit decoding of the ERSPAN session ID and the inner Ethernet frames was untested.

Removal instructions followed the exercise. The historical session supplied no independent confirmation of their execution. Offline inspection of the finished export found no ERSPAN session retained on R1. Practice score 7/8 graded, 8/8 corrected.

## Results and limits

| Method | Transport | Analyzer | Packets | Kernel drops |
|---|---|---|---:|---:|
| Local SPAN | Local switch port | PC1 | 5 | 0 |
| RSPAN | Temporary VLAN 999 across the SW1–SW3 trunk | PC1 | 5 | 0 |
| ERSPAN | GRE across the routed lab | PC2 | 5 | 0 |
| Total | Three separate test captures | | **15** | **0** |

These are summarized observations. The counts describe each capture and its reported kernel drops. Loss rate beyond these samples, inner-frame decoding, and fresh CML replay remain unverified.

[Cisco SPAN and RSPAN configuration](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst3850/software/release/37e/consolidated_guide/b_37e_consolidated_3850_cg/configuring_span_and_rspan.html) · [Cisco ERSPAN configuration](https://www.cisco.com/c/en/us/td/docs/routers/ios-xe/lan-wan/lan-wan/m_lnsw-conf-erspan.html)

[Flexible NetFlow](../flexible-netflow/README.md) · [Project overview](../../README.md)
