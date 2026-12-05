# Evidence and checkpoint scope

| Evidence type | Use |
|---|---|
| Final saved configuration | The private December 5, 2026 CML export is the final reference. The earlier December 3 checkpoint supports the original publication pass. The comparison matched 10 device definitions, 14 physical links, and all interface addressing across both exports. |
| Recorded session observation | Test descriptions and numerical results reproduce the owner's session record. Summaries identify which device and stage produced each finding. |
| Historical exercise | Earlier stages retain their original configuration scope. Recreated examples are labeled reconstructed. Final absence supports a saved-state finding and provides no new live cleanup transcript. |
| Pending, skipped or intentionally omitted | Operational limits remain open even when all attempted configuration requirements have been corrected. No fresh CML boot, replay, failover test or API transaction was performed for this publication. |

## Replay and checkpoint details

- The export retains static EtherChannel and MST. Earlier LACP, PAgP and Rapid PVST+ are distinct historical phases. The temporary BGP best-path policies and NAT/PAT rules were removed or replaced. R2's outbound campus filter remains in the export.
- SW2-DIST-B Gi0/0 is an inter-switch Po1 member and still contains `spanning-tree portfast edge`. Campus ports and trunks reference VLANs 10, 20, 30 and 99 without standalone VLAN creation stanzas in the running-config text. Check the VLAN database before replay. SW1 Gi0/2 explicitly uses DTP desirable. SW3 Gi0/0's operational mode remains a live check because its stanza omits an explicit `switchport mode` command. [Campus VLANs](implementations/vlan-trunking-dtp/README.md) · [STP protection](implementations/stp-protection/README.md)
- PC1 saves R1's physical campus addresses as its defaults. The FHRP tests used the virtual IPv4 gateways. The R4–R5 Ethernet link remains outside OSPF. GRE uses the R2–R4 Ethernet underlay. [Wiring and addresses](topology.md)
- R1 retains Flexible NetFlow, IP SLA with tracking and two PC2 host routes, SSH/AAA, and NETCONF/RESTCONF. R2 retains SSH/AAA, its VTY ACL and CoPP. R4 retains the outbound branch filter. NetFlow version 9 and the 15-second inactive timeout were observed in the session; the export does not write those settings as explicit commands.
- No local SPAN, RSPAN, or ERSPAN monitor session appears in the final export. SW3 Gi0/3 is again a VLAN 10 access port, and the RSPAN trunks list VLANs 10, 20, 30 and 99. ERSPAN removal was unconfirmed during the live session. The saved checkpoint now establishes its absent state. [Mirroring](implementations/span-rspan-erspan/README.md)

## Publication scope

The original CML files and complete device configurations remain private. The public project uses independently authored diagrams, addressing tables, small feature-specific examples, and sanitized session summaries. The repository excludes the CML exports, vendor banners and software, pre-shared keys, NTP auth values, password hashes, RSA data, certificates, and device licensing metadata from this release.

[Project overview](README.md) · [Final verification matrix](verification.md) · [Engineering lessons](lessons-learned.md)
