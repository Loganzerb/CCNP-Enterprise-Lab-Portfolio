# Flexible NetFlow

I built an ingress flow monitor on R1-CORE to characterize IPv4 traffic on the campus edge and export aged records to the branch server. The recorded session verified collection, cache aging, and router-side export.

**Status** · Retained in the December 5 checkpoint. Collector reception and decoding remain untested. Practice score 26/26, independent and corrected.

## Lab design

![R1 Gi1 monitors IPv4 campus ingress and exports NetFlow v9 from Loopback0 to PC2 over the routed lab](topology.svg)

Engineering diagram based on saved CML wiring and export configuration. The dashed path represents export over the routed lab. [Topology PNG](topology.png) · [Project overview](../../README.md)

| Component | Setting and purpose |
|---|---|
| `IPV4-RECORD` | Keys identify the IPv4 source, destination, protocol, and transport ports. Collected fields record byte and packet totals and first and last system-uptime timestamps. |
| `IPV4-EXPORTER` | Targets PC2-SERVER at `10.30.40.100` on UDP 2055, sourced from R1 Loopback0 `1.1.1.1`. Reported format NetFlow v9. Configured template timeout 60 seconds. |
| `IPV4-MONITOR` | Binds the record and exporter. Active aging 60 seconds, inactive aging 15 seconds. The platform reported 200,000 allocated cache entries. |
| R1 Gi1 | Applies the IPv4 monitor on campus ingress. Gi1 `10.30.10.1/24` connects to SW3 Gi0/2. |
| PC2 | Export destination `10.30.40.100/24` on eth0, connected to R4 Gi0/2 `10.30.40.1/24`. |

## Configuration and design decisions

Match fields define which packets share a cache entry. Collected fields describe the resulting flow. The monitor ages entries and passes the records to the exporter. The 60-second template timer controls template refresh separately from flow aging. [Cisco Flexible NetFlow overview](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/fnetflow/configuration/15-mt/fnf-15-mt-book/fnf-fnetflow.html)

**Selected implementation example checked against the saved R1 configuration.**

```cisco
flow record IPV4-RECORD
 match ipv4 source address
 match ipv4 destination address
 match ipv4 protocol
 match transport source-port
 match transport destination-port
 collect counter bytes
 collect counter packets
 collect timestamp sys-uptime first
 collect timestamp sys-uptime last
exit
flow exporter IPV4-EXPORTER
 destination 10.30.40.100
 source Loopback0
 transport udp 2055
 template data timeout 60
exit
flow monitor IPV4-MONITOR
 record IPV4-RECORD
 exporter IPV4-EXPORTER
 cache timeout active 60
exit
interface GigabitEthernet1
 ip flow monitor IPV4-MONITOR input
```

The final export retains the three objects and their interface attachment. Exporter output reported NetFlow v9, and monitor output reported 15-second inactive aging and 200,000 allocated entries. The checkpoint omits explicit commands for those operational values.

## Verification and reported results

| Check | Example commands or source | Recorded result |
|---|---|---|
| PC1 to PC2 IPv4 reachability | PC1 `ping -c 5 10.30.40.100` | 5/5 replies, average RTT **11.385 ms**. |
| Monitor cache | R1 `show flow monitor IPV4-MONITOR cache` | 7 current entries, 54 added, 47 aged. Of those aged flows, 13 hit the active timeout and 34 hit the inactive timeout. |
| Export transport | R1 `show flow exporter IPV4-EXPORTER statistics` | 51 successfully sent export packets, 1,940 bytes. |
| Export client | Same exporter statistics | 47 successfully exported flow records, 1,363 bytes. |

The displayed cache included BGP (TCP 179), OSPF (IP protocol 89), HSRP (UDP 1985), and DHCP (UDP 67/68). The specific ICMP probe flow was absent from the displayed cache snapshot. The table summarizes the original session measurements.

## Troubleshooting and limits

Check the interface and direction first when a flow is missing. An ingress monitor measures traffic entering its attachment point. Compare cache creation and aging to exporter counters, and use receiver-side decoding to verify delivery independently. This exercise verified router-side sends. PC2-side UDP reception, template decoding, and fresh CML replay remain untested.

[Packet mirroring](../span-rspan-erspan/README.md) · [Project overview](../../README.md)
