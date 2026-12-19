# Troubleshooting log — OSPF Mega Lab Level 2

**Completed CML session (owner-reported).** Build `OSPF-L2-R2-20261219`, ten IOSv routers and ten physical links. The numbered tickets follow the recorded exercise. Ticket 015 was addressed early, and Ticket 016 was final validation.

The owner supplied the ticket resolutions and final operational observations along with the student and completed CML exports. Each entry identifies the fault and compares the actual stored configurations. Symptoms follow the exercise brief or the technical effect of the documented fault. Commands listed here are suitable for verification during replay. Individual console transcripts are unavailable, so the outcomes distinguish confirmed configuration changes from the supplied final live results.

## Ticket 001 — Hello and Dead timers

- **Affected:** R1 G0/0 and R2 G0/0 (Area 0).
- **Symptom and root cause:** Direct IPv4 adjacency missing despite operational interfaces. R2 used Hello 5 / Dead 20 seconds, inconsistent with R1's broadcast-link timers of 10 / 40.
- **Correction:** R2 G0/0 removed `ip ospf hello-interval 5` and replaced `ip ospf dead-interval 20` with `ip ospf dead-interval 40`. The broadcast Hello default is 10 seconds.
- **Verification:** On both routers, `show ip ospf neighbor` and `show ip ospf interface g0/0`.
- **Outcome:** Corrected timers are supported by the export. R1's expected physical OSPFv2 neighbors were reported FULL in final verification.
- **ENARSI objective:** Troubleshoot OSPF adjacency negotiation and interface timers.

## Ticket 002 — MTU mismatch

- **Affected:** R2 G0/2 and R5 G0/0 (Area 0).
- **Symptom and root cause:** An inconsistent IP MTU can prevent DBD exchange from completing. R5 G0/0 had `ip mtu 1400`, against the lab standard of 1500.
- **Correction:** Removed the R5 G0/0 IP MTU override, restoring default behavior.
- **Verification:** `show ip interface g0/0` on R5, `show ip interface g0/2` on R2, and `show ip ospf neighbor` on both endpoints.
- **Outcome:** The override is absent in the completed export. No individual MTU or neighbor-state transcript is available. The final NSSA remote-route result supports routing through the restored core-to-NSSA path.
- **ENARSI objective:** Distinguish database-exchange failures from initial Hello negotiation.

## Ticket 003 — MD5 authentication

- **Affected:** R1 G0/2 and R3 G0/0 (Area 0).
- **Symptom and root cause:** Authentication mismatch on the ABR uplink prevents valid OSPF packet exchange. R3 used the deliberately incorrect MD5 key with key ID 1.
- **Correction:** R3 G0/0 now uses the same key ID 1 and disposable lab-only MD5 key as R1. Message-digest authentication remains configured at both ends.
- **Verification:** `show ip ospf interface g0/0` on R3, `show ip ospf interface g0/2` on R1, and `show ip ospf neighbor` on both.
- **Outcome:** Matching authentication configuration in the completed export. The final R1 physical-neighbor result was FULL for its expected peers.
- **ENARSI objective:** Diagnose OSPF authentication compatibility while preserving the configured authentication mechanism.

## Ticket 004 — DR/BDR election

- **Affected:** R3 G0/1 and R4 G0/0 (Area 10).
- **Symptom and root cause:** Both endpoints had priority 0 on the broadcast segment, leaving neither eligible for DR or BDR election.
- **Correction:** The export shows `ip ospf priority 90` on R4 G0/0, with R3 G0/1 still priority 0. It also shows priority 100 added on R3 G0/0, the separate uplink toward R1.
- **Verification:** `show ip ospf interface g0/1` on R3, `show ip ospf interface g0/0` on R4, and `show ip ospf neighbor` on both.
- **Outcome:** R4 is eligible for election and R3 is ineligible on the branch segment. Exact live DR/BDR roles were not supplied. The additional R3 uplink priority is documented in the comparison below.
- **ENARSI objective:** Troubleshoot election eligibility and the effect of per-interface priority on broadcast OSPF.

## Ticket 005 — Stub/NSSA mismatch

- **Affected:** R5 and R6 (Area 20).
- **Symptom and root cause:** NSSA interface adjacency/policy mismatch. R5 declared Area 20 stub while R6 declared it NSSA.
- **Correction:** R5 changed its Area 20 configuration from `area 20 stub` to `area 20 nssa`. The final line includes the later Ticket 014 default-origination repair.
- **Verification:** `show ip ospf`, `show ip ospf interface`, and `show ip ospf neighbor` on R5 and R6.
- **Outcome:** Both Area 20 endpoint policies agree as NSSA in the completed file. The final R6 remote inter-area and NSSA External Type 2 default routes were observed.
- **ENARSI objective:** Identify area-type incompatibility and the routing capabilities of NSSAs.

## Ticket 006 — Interface cost

- **Affected:** R2 G0/1 toward R7 G0/1 (Area 0).
- **Symptom and root cause:** Directional path-cost distortion from an explicit OSPF cost 70 on R2's alternate core link.
- **Correction:** Removed `ip ospf cost 70` from R2 G0/1. The export retains a process reference bandwidth of 1000 Mbps, allowing the normal GigabitEthernet-derived cost.
- **Verification:** `show ip ospf interface g0/1` on R2 and `show ip route ospf` on R2 and R7.
- **Outcome:** The override is absent. Exact pre/post path-selection output for this ticket was not supplied.
- **ENARSI objective:** Troubleshoot directional OSPF cost and SPF path preference.

## Ticket 007 — Type 3 filtering

- **Affected:** R1 Area 30 ABR, R8 and R9.
- **Symptom and root cause:** Inter-area policy blocked R2's identity prefix from the transit area. R1 applied `area 30 filter-list prefix TO-AREA30 in` with sequence 5 denying 10.255.2.2/32.
- **Correction:** Sequence 5 now reads `ip prefix-list TO-AREA30 seq 5 permit 10.255.2.2/32`. The catch-all permit at sequence 100 and the ABR filter attachment remain.
- **Verification:** `show ip prefix-list TO-AREA30` on R1, `show ip ospf database summary 10.255.2.2` and `show ip route 10.255.2.2` on R8.
- **Outcome:** The previously denied prefix is permitted in the completed policy. No individual LSDB or RIB output was provided for this prefix.
- **ENARSI objective:** Troubleshoot ABR Type 3 filtering and prefix-list matching.

## Ticket 008 — Passive interface

- **Affected:** R8 G0/1 and R9 G0/0 (Area 30).
- **Symptom and root cause:** R8's passive-interface setting suppressed OSPF Hellos toward R9, blocking their transit adjacency.
- **Correction:** Removed `passive-interface GigabitEthernet0/1` from R8 OSPF process 1. Loopback0 remains passive.
- **Verification:** `show ip ospf interface g0/1` on R8, `show ip ospf neighbor` on R8 and R9.
- **Outcome:** The transit interface is no longer configured passive. The later reported FULL virtual link demonstrates operational transit reachability at final verification.
- **ENARSI objective:** Distinguish interface participation from passive prefix advertisement.

## Ticket 009 — Virtual link

- **Affected:** R1 and R9, with R8 as a transit router.
- **Symptom and root cause:** R9's physically separated Area 0 lacked a reciprocal virtual-link configuration. R1 already referenced R9's router ID through normal Area 30.
- **Correction:** Added `area 30 virtual-link 1.1.1.1` under R9 OSPF process 1. R1 retains `area 30 virtual-link 9.9.9.9`.
- **Verification:** `show ip ospf virtual-links` and `show ip ospf neighbor` on R1 and R9, with `show ip route 10.255.10.10` on R1.
- **Outcome:** Owner observed the R1–R9 virtual link UP with FULL adjacency, point-to-point logical network type and transit Area 30. R1 learned R10's loopback as an intra-area route.
- **ENARSI objective:** Troubleshoot virtual links and backbone continuity through a normal area.

## Ticket 010 — Inter-area summarization

- **Affected:** R3 ABR, R4 branch, and routers outside Area 10.
- **Symptom and root cause:** The configured /24 range covered only one of R4's two service /24s.
- **Correction:** Replaced `area 10 range 10.10.40.0 255.255.255.0` with `area 10 range 10.10.40.0 255.255.252.0` on R3. The /22 includes 10.10.40.0/24 and 10.10.41.0/24, as well as 10.10.42.0/24 and 10.10.43.0/24.
- **Verification:** `show ip ospf database summary 10.10.40.0` and `show ip route 10.10.40.0` on R1, and `show ip ospf` on R3.
- **Outcome:** Actual /22 configuration is verified in the completed file. The RIB and LSA contents for this aggregate were not supplied. The original design prescribed a narrower /23 covering exactly the two service prefixes.
- **ENARSI objective:** Troubleshoot ABR summarization, component networks and summary-mask scope.

## Ticket 011 — NSSA Type 7 translation

- **Affected:** R6 ASBR, R5 NSSA ABR and the non-NSSA domain.
- **Symptom and root cause:** R6's connected redistribution used `nssa-only`, restricting the external advertisement to the NSSA and preventing ordinary Type 7 translation eligibility for 192.0.2.0/24.
- **Correction:** Removed `nssa-only` from R6's connected redistribution. Final command is `redistribute connected metric 20 subnets route-map R6-EXPORT`. Its route map still matches 192.0.2.0/24.
- **Verification:** `show ip ospf database nssa-external 192.0.2.0` on R5 and R6, `show ip ospf database external 192.0.2.0` and `show ip route 192.0.2.0` on R1.
- **Outcome:** Exported redistribution policy now permits translation. The individual Type 7/Type 5 LSAs were not supplied.
- **ENARSI objective:** Investigate NSSA external advertisement and ABR translation eligibility.

## Ticket 012 — Redistribution filtering

- **Affected:** R1 ASBR and routers expecting its external prefix.
- **Symptom and root cause:** The exact-match prefix-list entry for 203.0.113.0/25 did not select the connected service prefix 203.0.113.0/24.
- **Correction:** Changed sequence 10 to `ip prefix-list R1-EXTERNALS seq 10 permit 203.0.113.0/24`. R1-EXPORT still selects the two permitted documentation networks for connected redistribution.
- **Verification:** `show ip prefix-list R1-EXTERNALS`, `show route-map R1-EXPORT` on R1, and `show ip ospf database external 203.0.113.0` on a receiving router.
- **Outcome:** The completed export matches the connected /24. No individual external LSA or recipient route output was supplied.
- **ENARSI objective:** Troubleshoot redistribution admission and exact prefix-length matching.

## Ticket 013 — Administrative distance

- **Affected:** R2 and the R4 identity prefix 10.255.4.4/32.
- **Symptom and root cause:** Static Null0 /32 at AD 1 could win over the equal-prefix OSPF route (AD 110) on R2 and discard matching traffic.
- **Correction:** Removed `ip route 10.255.4.4 255.255.255.255 Null0 1` on R2.
- **Verification:** `show ip route 10.255.4.4`, `show ip cef 10.255.4.4` and a sourced ping to the prefix from R2.
- **Outcome:** The competing static is absent in the actual export. The planned floating fallback at AD 250 is also absent. An individual R2 route lookup and ping result were not supplied.
- **ENARSI objective:** Troubleshoot the interaction of administrative distance, exact prefix length and forwarding.

## Ticket 014 — NSSA default origination

- **Affected:** R5 ABR and R6 NSSA ASBR.
- **Symptom and root cause:** Area 20 had no NSSA default origination by R5, even though R5 held an upstream static default via 10.0.25.1.
- **Correction:** R5 now has `area 20 nssa default-information-originate`. Its static upstream default is preserved.
- **Verification:** `show ip ospf database nssa-external 0.0.0.0` and `show ip route 0.0.0.0` on R6, plus `show ip ospf` on R5.
- **Outcome:** The owner observed 0.0.0.0/0 on R6 as OSPF NSSA External Type 2, AD 110, metric 1, next hop 10.20.56.1.
- **ENARSI objective:** Troubleshoot default-route origination into an NSSA and identify the installed route type.

## Ticket 015 — OSPFv3 area mismatch

**Repaired early in the exercise.**

- **Affected:** R7 G0/0 and R1 G0/1 in the IPv6 core overlay.
- **Symptom and root cause:** R7 G0/0 used `ipv6 ospf 10 area 1` while R1 used Area 0 on the link.
- **Correction:** R7 G0/0 now uses `ipv6 ospf 10 area 0`. Process 10 and the IPv6 link addresses remain.
- **Verification:** `show ipv6 ospf interface g0/0` on R7 and `show ipv6 ospf neighbor` on R1 and R7 (or the applicable `show ospfv3` equivalents).
- **Outcome:** The corrected area assignment is present in the export. The owner reported FULL OSPFv3 adjacencies on R1 with R2 (2.2.2.2) and R7 (7.7.7.7) during final verification.
- **ENARSI objective:** Isolate OSPFv3 area compatibility independently of IPv4 OSPF and compare address-family configuration.

## Ticket 016 — Final end-to-end verification

**Final validation ticket.** Scope included the converged backbone, NSSA, IPv6 overlay, virtual link and remote reachability. The exercise required confirmation of the cumulative configuration repairs.

Suggested replay checks on R1 are `show ip ospf neighbor`, `show ipv6 ospf neighbor` / `show ospfv3 neighbor`, `show ip ospf virtual-links` and `show ip route 10.255.10.10`. On R6, use `show ip route 0.0.0.0` and `show ip route 10.255.10.10`.

### Owner-reported live observations

| Device or relationship | Observation |
|---|---|
| R1 OSPFv2 physical adjacencies | FULL with expected physical neighbors |
| R1 OSPFv3 | FULL with R2 (2.2.2.2) and R7 (7.7.7.7) |
| R1 ↔ R9 virtual link | UP, FULL, transit Area 30, logical network type point-to-point |

| Router | Installed prefix | OSPF route classification | AD | Metric | Next hop |
|---|---|---|---:|---:|---|
| R1 | 10.255.10.10/32 | Intra-area | 110 | 4 | 10.30.18.2 |
| R6 | 0.0.0.0/0 | NSSA External Type 2 | 110 | 1 | 10.20.56.1 |
| R6 | 10.255.10.10/32 | Inter-area | 110 | 7 | 10.20.56.1 |

These results are the supplied observations from the completed CML session. Individual console transcripts are unavailable. A new CML import and convergence run, packet-forwarding tests and individual ticket transcripts remain unverified for this publication.

**ENARSI objective:** Correlate adjacency, virtual-link state, route classification, path metric and next-hop selection across multiple OSPF areas and address families.

## Offline validation and configuration comparison

Validation was performed against the original student YAML and the actual completed export using PyYAML with duplicate-key rejection and a comparison of the router configurations by interface and routing-process context.

| Static check | Student | Completed |
|---|---|---|
| YAML parses without duplicate mapping keys | Pass | Pass |
| CML topology schema version and lab timestamp | 0.0.4, present | 0.0.4, present |
| IOSv routers | 10 unique IDs and labels | 10 matching IDs and labels |
| Physical connections | 10 | 10 identical link records |
| Node interface IDs, labels, physical slots and link references | Valid | Identical inventory, valid |
| Router hostname, addresses and IPv4 OSPF network statements | Match topology | Match student |
| Intended fault settings / ticket-specific changes | Faults present for 001–015 | All 15 repair topics reflected in the export, with caveats below |
| CML re-import or fresh boot | Unverified | Unverified |

The files' topology records match exactly, including all physical endpoints and interface identifiers. The export changes several canvas coordinates, lab title and timestamp. These changes do not affect physical connectivity.

The numbered entries record the material routing configuration deltas. The comparison accounted for command ordering, CLI section delimiters, blank lines, IPv6 hexadecimal case, `no ip domain-lookup` versus `no ip domain lookup`, IOS-generated headers and version/default lines, implicit interface enablement in running configuration, and equivalent redistribution syntax with implicit metric type 2. The completed export also materializes IOS interface media/speed/duplex defaults, console/access settings, other system defaults and the IOSv notices.

### Differences requiring review

| Area | Source target or earlier configuration | Actual completed export |
|---|---|---|
| DR eligibility | Target R3 G0/1 priority 100 and R4 G0/0 priority 0 | R3 G0/1 remains 0, R4 G0/0 is 90. R3 G0/0 has an extra priority 100 on the separate R1 uplink. The motivation for that extra change is unrecorded. |
| Area 10 type | Target diagram specifies totally stubby | Both routers remain ordinary stub, with `area 10 stub` and no `no-summary` on R3. |
| Summary | Original target is 10.10.40.0/23 | Ticket 010 uses 10.10.40.0/22, including two additional /24s beyond the documented service networks. |
| R2 fallback | Target floating Null0 route for 10.255.4.4/32 with AD 250 | Ticket 013 removes the competing static entirely. |
| OSPFv3 process configuration | Student uses classic `ipv6 router ospf 10` with passive Loopback0 and adjacency logging on R1/R2/R7 | R1 and R7 use `router ospfv3 10` with an IPv6 unicast address family and router ID. Their explicit passive Loopback0 commands are absent. R2 retains the classic process and passive loopback. Explicit classic adjacency-logging lines are absent in all three. The owner observed FULL R1 adjacencies, but the process-style and passive/logging differences were not separately investigated. |
| IPv6 CEF on other routers | No explicit IPv6 CEF setting on non-core nodes | Export includes `no ipv6 cef` on R3, R4, R5, R6, R8, R9 and R10. IPv6 is scoped to the core, but the reason for this exported setting is not recorded. |

The completed YAML preserves these differences as supplied. In particular, its lab description and notes retain the original starting-state wording, although the file title says Full Attempt and the router configuration text contains the repairs.

### Source provenance

Both YAMLs are exact copies of their source bytes.

| File | SHA-256 |
|---|---|
| [Student YAML](ENARSI-OSPF-Advanced-Mega-Lab.yaml) (21,998 bytes) | `488731ab27ea9b928a85e463b472a48203957d5ffd946e8598074ad04bf0993f` |
| [Completed YAML](ENARSI-OSPF-Advanced-Mega-Lab-Completed.yaml) (56,864 bytes) | `45f00389d90f69a7b8f6ff5eaf32479097148ae9b964e8f0f9871eef53cebcd4` |

The original completed export filename was `ENARSI OSPF Advanced Mega Lab - Rebuild R2 - Full Attempt.yaml`.

### Security and licensing review

The training configurations use private or reserved documentation networks, lab hostnames and disposable OSPF MD5 authentication values (including the intentionally incorrect student value). Review of the two YAML files found no login passwords, access secrets, API tokens, private keys or personal identifying information. The completed export includes the original IOSv exec, incoming and login notices on all ten routers. Those notices are preserved.

The published assets are topology/configuration YAML, Markdown and diagram files. They contain no IOSv VM images, proprietary executables or CML runtime artifacts. Cisco's public CML resources describe sharing extracted configurations in YAML and provide examples retaining the IOSv notices. Users need their own licensed reference platform.

- [CML configuration extraction](https://developer.cisco.com/docs/modeling-labs/extracting-configurations/)
- [CiscoDevNet example export retaining IOSv notices](https://github.com/CiscoDevNet/cml-community/blob/master/lab-topologies/basic-forwarding-behavior.yaml)
- [CML VM image licensing and usage](https://developer.cisco.com/docs/modeling-labs/vm-images-for-cml-labs/)

[Level 2 README](README.md) · [Topology and addressing](TOPOLOGY.md)
