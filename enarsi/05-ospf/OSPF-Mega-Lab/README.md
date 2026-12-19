# OSPF Mega Lab — Level 1 enterprise troubleshooting

![Seven IOSv routers connected across area 0, stub area 10 and NSSA area 20, with link subnets and router IDs](topology.svg)

[SVG](topology.svg) · [2× PNG](topology.png) · [Tickets](tickets.md) · [Troubleshooting](troubleshooting.md) · [Verification](verification.md) · [Topology](topology.md)

## Overview

This CCNP ENARSI exercise uses seven Cisco IOSv routers, seven physical links and three OSPF areas. Multiple faults coexist in one persistent topology. The twelve-ticket Level 1 series is complete according to the lab owner.

## Network architecture

- Area 0 — R1-CORE, R2-CORE and R7-EDGE form a redundant backbone triangle. R3-STUB-ABR and R5-NSSA-ABR connect the two branches.
- Area 10 — R3 is the ABR and R4-BRANCH is the internal router. Compare ordinary stub and totally stubby operation.
- Area 20 — R5 is the ABR and R6-NSSA-ASBR originates external reachability through the NSSA.

The [topology reference](topology.md) provides all router IDs, loopback addresses, interface endpoints and /30 transit subnets. Area assignments describe the intended design, while actual IOS state is part of the investigation.

## Start once

1. Import [initial.yaml](initial.yaml) into Cisco Modeling Labs. This is the Rapid Mega Lab starting configuration corresponding to the owner's final export. It uses CML schema 0.0.4.
2. Start all seven IOSv routers and wait for console provisioning. Open the IOS consoles and use the topology reference for intended design. Keep the YAML unopened during troubleshooting.
3. Ask an instructor or ChatGPT to present one ticket at a time, or use the [investigation briefs](tickets.md). Preserve repairs across tickets and keep the same CML instance.
4. Capture the symptom, diagnosis, exact changes and before-and-after IOS checks using the entry template in the [troubleshooting log](troubleshooting.md). Review the [completion evidence](verification.md) after replay. Save verified changes before proceeding.

The [alternate source variant](source-variant.yaml) preserves the separately supplied original Mega Lab YAML byte-for-byte. It shares the physical topology but has different preloaded fault settings, including the passive interface, NSSA area type, DR priorities and presence of the Ticket 012 /24 static route. Use the Rapid starting file for this twelve-ticket replay. The OSPF MD5 key in both files is disposable lab data.

## Troubleshooting coverage

The [twelve ticket briefs](tickets.md) cover adjacency and DR/BDR election, authentication, interface cost, area and passive-interface mismatches, MTU, stub/NSSA behavior, LSA translation, redistribution policy and route selection. Each brief includes suggested IOS verification commands.

## Learning outcomes

- Distinguish adjacency establishment, DR/BDR election, database synchronization and SPF route selection.
- Trace intra-area, inter-area and external advertisements across ABRs and ASBRs using the LSDB and routing table.
- Investigate policy matching and redistribution using prefix lists, route maps, Type 7 and Type 5 LSAs.
- Compare prefix length, administrative distance and forwarding lookups before changing routing policy. Use sourced pings and traceroute when testing actual reachability.

## Completion status

**Level 1 complete (12 of 12 tickets, owner-reported).** The final configuration export supplied after Ticket 012 supports comparison with the Rapid starting configuration. See the [completion summary](verification.md#completion-summary) for observed configuration differences, the Ticket 012 caveat and evidence limits. The replay files have not been independently imported or executed in CML for publication.

[Section 05](../README.md)
