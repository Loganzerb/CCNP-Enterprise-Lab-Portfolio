# RT-04 — Verification

Observed CLI evidence (summarized from the training session; not a verbatim console transcript):

Static AD 115 verified after OSPF withdrawal; no neighbors; transit-source ping 5/5; FULL/DR and OSPF AD 110 restored; loopback-source ping 5/5.

Failover is protocol withdrawal, not physical path redundancy.
Configuration save not independently confirmed in supplied output.
