# Evidence and checkpoint scope

| Evidence type | Use |
|---|---|
| Saved configuration | The private CML checkpoint was exported December 3, 2026 Eastern, with device configuration timestamps extending into December 4 UTC. The embedded settings take precedence when the original CML notes describe the initial environment. |
| Recorded session observation | The owner's session record supplies test outcomes and measurements. The first release uses summarized observations because the source package did not include original console transcripts for those results. |
| Historical exercise | A configuration exercised earlier and replaced or removed before export. Examples reconstructed from the session record are labeled as such. |
| Pending or skipped verification | A check outside the recorded session or a chapter left for future implementation. No new CML import, boot, or replay was performed for this release. |

## Differences that affect replay

- SW2-DIST-B Gi0/0 is a static Po1 member and carries an additional `spanning-tree portfast edge` statement. Review this against the inter-switch link role before relying on it. The private source was left as supplied. [STP protection](implementations/stp-protection/README.md)
- Port and trunk stanzas reference VLANs 10, 20, 30, and 99, but the exported switch running configurations omit explicit VLAN creation stanzas. Check `show vlan brief` when restoring the lab. The absence of those stanzas does not establish the VLAN state during the original tests. [Campus VLANs](implementations/vlan-trunking-dtp/README.md)
- SW1 Gi0/2 explicitly uses DTP desirable. SW3 Gi0/0 carries VLAN settings without an explicit `switchport mode` line, so the current operational negotiation mode needs a live check. [Trunking](implementations/vlan-trunking-dtp/README.md)
- PC1's export uses R1's physical LAN addresses for its persistent defaults. The first-hop redundancy exercises separately tested the virtual IPv4 gateways. [HSRP and VRRP](implementations/hsrp-vrrp/README.md)
- The export retains static EtherChannel, MST, and the BGP export filter. Earlier negotiated bundles, Rapid PVST+ exercises, temporary BGP policies, NAT rules, and temporary NAT test routes belonged to separate stages. [Implementation index](README.md#implementation-index)
- The R4–R5 Ethernet link is addressed for both families and excluded from OSPF in the saved settings. The GRE overlay shares R2–R4's underlay and adds no physical link. [Wiring and addresses](topology.md)

## Public material

The original CML export and full device configurations are private. The portfolio uses independently authored diagrams, topology tables, and small configuration examples. IKEv2 and NTP key material, credentials, vendor-generated text, and device identifiers were excluded. Future operational evidence should include the command, device, and test stage after a privacy review.

[Project overview](README.md) · [Progress tracker](progress.md)
