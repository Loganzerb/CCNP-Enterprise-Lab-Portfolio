# Engineering lessons

## Match the test to the fault domain

LACP member failure proved that the surviving member could keep the bundle operational. The later static bundle and MST configuration changed what the network would do on replay, so the previous results remain associated with their own test stages. Tracking the R1-to-R2 next hop proved withdrawal and restoration of the PC2 host route. The backup test exercised another next hop within the same lab and leaves physical WAN diversity and precise convergence unmeasured. [EtherChannel](implementations/etherchannel/README.md) · [IP SLA and object tracking](implementations/ip-sla-object-tracking/README.md)

## Verify what each observation establishes

A BGP best path may lose installation to a route learned elsewhere. A counter increase on the NetFlow exporter demonstrates sending from the router and leaves the receiving collector to verify separately. The ERSPAN capture proves delivery of GRE packets to PC2 and leaves ERSPAN metadata and inner frames undecoded. Keeping these boundaries explicit makes each result reproducible at the right point in the forwarding path. [BGP policy](implementations/bgp-routing-policy/README.md) · [Flexible NetFlow](implementations/flexible-netflow/README.md) · [Mirroring](implementations/span-rspan-erspan/README.md)

## Separate control-plane and transit observations

CoPP classified the 100 ICMP requests addressed to R2. Its 50 conforming and 50 exceeding packets matched the observed reply and loss counts. A separate 5/5 probe to PC2 verified transit reachability during that test. The branch ACL was checked on R4's server-facing outbound interface after the temporary wrong-device configuration was removed. [ACLs and CoPP](implementations/acls-copp/README.md)

## Separate service setup from client verification

An SSH login and privilege observation verified R2's initial AAA exercise. The later VTY ACL test did not establish its enforcement because the login failed for an unconfirmed reason. Running YANG management processes on R1 verified initialization. Successful NETCONF authentication and RESTCONF requests remain separate checks, just as reachability of the NTP source remains distinct from synchronization. [SSH and AAA](implementations/ssh-aaa/README.md) · [NETCONF and RESTCONF](implementations/netconf-restconf/README.md) · [NTP](implementations/ntp/README.md)

[Project overview](README.md) · [Final verification matrix](verification.md)
