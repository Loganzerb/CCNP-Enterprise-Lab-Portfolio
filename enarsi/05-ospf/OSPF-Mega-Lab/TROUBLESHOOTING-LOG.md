# OSPF Mega Lab | Troubleshooting log

[Lab instructions](README.md) · [Topology and addressing](TOPOLOGY.md)

Append one entry per completed incident after ChatGPT confirms verification. Keep earlier entries intact. Include the IOS prompts and relevant output so the result can be checked later.

## Entry template

````markdown
### <Ticket ID> — <Verified date>

- Reported symptom and acceptance criteria
- Devices and interfaces investigated
- Diagnosis and supporting observations

**Before**
```text
<Commands and output>
```

**Configuration changes**
```text
<Exact commands by router, or why no change was needed>
```

**After**
```text
<Repeated checks and output>
```

**Verification result** — <How the evidence meets the criteria and when success was confirmed>
````

## Completed incidents

## Completion summary

The owner reports completion of all twelve Level 1 investigations. The final supplied CML configuration export has the same seven-router, seven-link topology and schema 0.0.4 as the Rapid initial file. Configuration comparison supports the following observations. Live CLI transcripts were not supplied with these files.

| Ticket | Final configuration evidence and limits |
|---|---|
| 001 | R1 and R2 have explicit OSPF priorities and R2 has a 40-second dead interval. Actual elected roles require operational output. |
| 002 | R1 and R7 have matching message-digest authentication configured on their shared link. Adjacency state requires operational output. |
| 003 | R1 retains a cost of 100 on its R2-facing interface, while the initial explicit cost of 500 on R2 is absent. The selected route and metric require RIB evidence. |
| 004 | The R3–R4 transit is assigned to area 10 at both ends. |
| 005 | The Rapid initial passive-interface restriction on R3 is absent from the final export. |
| 006 | The initial explicit 1400-byte IP MTU on R5's backbone-facing interface is absent from the final export. |
| 007 | The R5 and R6 OSPF processes both specify area 20 NSSA. |
| 008 | R3 and R4 specify ordinary area 10 stub in the final export. The intermediate totally stubby investigation and Type 3 LSA suppression require LSDB output. |
| 009 | The final OSPF processes on R6 and R5 both include connected redistribution. The redistribution statement on R6 does not reference the configured EXT-ONLY route map. The precise installed external routes require RIB and LSDB output. |
| 010 | R5 remains the NSSA ABR. Type 7-to-Type 5 translation requires corresponding LSDB entries on the NSSA and backbone. |
| 011 | R1's static redistribution prefix list permits the original 203.0.113.0/24. Actual advertised routes require LSDB evidence. |
| 012 | The Rapid starting file contains a static 172.16.10.0/24 on R2, absent from the final export. The owner reported a learned OSPF 172.16.10.1/32. These prefixes differ in length. Longest-prefix matching governs forwarding to the host; removing the /24 static did not establish a same-prefix administrative-distance conflict. The separate R4 static 172.16.1.1/32 remains in the final export. |

The final export supports configuration-level comparisons. No complete set of before-and-after operational outputs, final simultaneous adjacency and LSA snapshots, or independent CML replay test was provided. The commands in the [ticket table](README.md#troubleshooting-coverage) are suggested checks for a future replay.

The original named Mega Lab source and the Rapid initial YAML are copied without edits. The final supplied export was reviewed as completion evidence and is kept outside the student replay package.
