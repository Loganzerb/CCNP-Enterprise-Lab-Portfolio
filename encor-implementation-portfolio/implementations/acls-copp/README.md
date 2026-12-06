# ACLs and control plane policing

The lab separated management access, server-bound transit filtering, and ICMP traffic directed to the router itself. A server-facing ACL recorded the targeted Telnet deny. On R2, ingress CoPP accounted for the 50 missing ICMP replies while a separate probe to PC2 succeeded.

**Status:** Configuration verified. Extended ACL and CoPP enforcement verified in the recorded session. VTY enforcement remains unverified. [Project overview](../../README.md)

## Lab design

![Campus and branch security topology showing the VTY filter, server-facing Telnet ACL, and a 50 conformed to 50 exceeded CoPP split](topology.svg)

This independently drawn diagram shows relevant physical links and the logical control-plane test. [Topology PNG](topology.png)

| Control | Placement | Scope |
|---|---|---|
| `VTY-MGMT` | R2, inbound on VTY 0–4 | Permits source `10.30.10.0/24`. Explicitly denies and logs other sources. |
| `BRANCH-FILTER` | R4 Gi0/2, outbound toward PC2 | Denies TCP destination port 23 from `10.30.10.0/24` to `10.30.40.100`. Permits other IPv4 traffic. |
| `COPP-POLICY` | R2 control-plane input | Matches ICMP echo requests to the R2 campus address `10.30.10.2`. Polices the matching class at 8,000 bps with a 1,500-byte normal burst. |

## Selected implementation examples

These examples retain the security directives checked against the private final checkpoint. Existing SSH and AAA on R2 were preserved.

**R2 management source restriction**

~~~ios
ip access-list standard VTY-MGMT
 permit 10.30.10.0 0.0.0.255
 deny any log
line vty 0 4
 access-class VTY-MGMT in
~~~

**R4 server-facing filter**

~~~ios
ip access-list extended BRANCH-FILTER
 deny tcp 10.30.10.0 0.0.0.255 host 10.30.40.100 eq telnet
 permit ip any any
interface GigabitEthernet0/2
 ip access-group BRANCH-FILTER out
~~~

**R2 control-plane classifier and policer**

~~~ios
ip access-list extended COPP-ICMP
 permit icmp any host 10.30.10.2 echo
class-map match-all COPP-ICMP-CLASS
 match access-group name COPP-ICMP
policy-map COPP-POLICY
 class COPP-ICMP-CLASS
  police cir 8000 bc 1500 conform-action transmit exceed-action drop
control-plane
 service-policy input COPP-POLICY
~~~

## Recorded enforcement

| Test | Reported result | Evidence boundary |
|---|---|---|
| VTY permit test | The SSH attempt from a permitted source was unsuccessful. A mistyped password was suspected. | The cause was unconfirmed. The other positive and negative VTY enforcement trials were skipped. |
| PC1 Telnet probe to PC2 | `nc -w 3 10.30.40.100 23` produced **1 match** on the deny entry. The final permit counter showed **205 matches**. | The deny counter confirms matching traffic hit the ACL and was blocked. The permit value is the reported final counter. |
| R1 control-plane burst to R2 | `ping 10.30.10.2 source 10.30.10.1 repeat 100 size 1000 timeout 1` returned **50/100 replies**, with **4 ms** average successful RTT. | Addresses and test parameters identify traffic destined to R2 itself. |
| R1 transit probe to PC2 | Source `10.30.10.1` to `10.30.40.100` received **5/5 replies**, with **3 ms** average RTT. | Separate forwarding check for the tested transit traffic. |

The observed policer counters match the burst test exactly.

| Counter | Packets | Bytes | Disposition |
|---|---:|---:|---|
| COPP-ICMP-CLASS classified | 100 | 101,400 | Matched the ICMP echo class. |
| Conformed | 50 | 50,700 | Transmit. |
| Exceeded | 50 | 50,700 | Drop. |
| Class-default | 650 | 62,790 | Observed drop rate 0 bps. |

The **50 exceeded packets** equal the **50 unanswered requests**. The class-default observation applies to the recorded counter snapshot. The test verifies this policer under the specified traffic pattern.

## Verification and troubleshooting

- Check `show access-lists VTY-MGMT` and `show running-config | section line vty` for match criteria and placement. Verify credentials and AAA separately before any future permit or deny trial.
- Check `show ip interface GigabitEthernet0/2` on R4 for outbound application. Compare `show access-lists BRANCH-FILTER` before and after a controlled test. An initial wrong-device ACL was removed from R2 and verified clean before deploying on R4. The initial attempt was excluded from scoring.
- Compare `show policy-map control-plane` before and after the router-local stress test, including the conformed and exceeded counters. Use a separate routed destination to check transit service.

## Evidence scope

The final export confirms the ACLs, attachments, and policing settings. Packet counts, timings, and troubleshooting observations are reported from the session. Full private device configurations and credentials were excluded from this portfolio. The scope remains the selected enforcement tests.

[Project overview](../../README.md)
