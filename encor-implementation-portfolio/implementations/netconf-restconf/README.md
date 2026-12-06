# 21 — NETCONF and RESTCONF: Model-driven management services

**Final status — Configuration and process initialization verified.** I enabled the NETCONF and RESTCONF services on R1-CORE and verified the management processes. Client authentication and API exchanges remain unverified.

## Design

![R1-CORE campus connectivity and separate configured NETCONF over SSH and RESTCONF over HTTPS services](topology.svg)

[Topology PNG](topology.png) · [Project overview](../../README.md)

The diagram shows saved campus connectivity and R1's configured services. PC1 illustrates a campus endpoint; the reported process check took place on R1.

| Management surface | Configured behavior |
|---|---|
| NETCONF | `netconf-yang` enables NETCONF over SSH on default TCP port 830. |
| RESTCONF | `restconf` and `ip http secure-server` enable the HTTPS service on default TCP port 443. HTTP authentication uses the local database, and the cleartext HTTP server is disabled. |
| Management prerequisites | R1's saved configuration contains local login and EXEC authorization, a local privilege-15 account with a Type 9 secret, SSH version 2, and SSH-only input on VTY 0–4. The original session reported a 2048-bit RSA host key. |

The process check established device-side initialization. Remote TCP reachability, identity acceptance, and successful requests require separate verification. [Cisco IOS XE NETCONF process verification](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/prog/configuration/1716/b_1716_programmability_cg/netconf-protocol.html)

## Implementation

I corrected the SSH version from 1.99 to 2.0. The initial NETCONF work set the SSH port without starting the service. The final configuration explicitly enables NETCONF-YANG. I changed HTTP authentication from `enable` to `local` before verifying the final RESTCONF settings.

Selected commands checked against R1's final private checkpoint.

```cisco
aaa new-model
aaa authentication login default local
aaa authorization exec default local
ip domain name enterprise.local
ip ssh version 2
no ip http server
ip http authentication local
ip http secure-server
netconf-yang
restconf
```

The saved configuration uses the default NETCONF and HTTPS ports and shows SSH-only input across VTY 0–4 in three stanzas. The RSA modulus size remains a session observation. Account credentials, SSH key material and HTTPS certificates remain private.

## Recorded verification

The original session reported all eight management processes **Running**. The list summarizes the observation.

| Management process group | Observed processes |
|---|---|
| Configuration and synchronization | `confd`, `nesd`, `syncfd` |
| Transport and authentication | `ncsshd`, `dmiauthd`, `nginx` |
| Data and publication | `ndbmand`, `pubd` |

For device-side inspection, use `show platform software yang-management process` to examine process state, `show ip ssh` for SSH settings, and `show ip http server status` to check HTTP and HTTPS configuration.

The NETCONF client authentication test ended before verification. The session notes suspected a password-entry issue and left the cause unconfirmed. RESTCONF client communication was skipped. The executed scope ends with process initialization. NETCONF XML exchange, RESTCONF requests, YANG data retrieval, API-driven changes, and end-to-end API authentication remain unverified.

[Back to project overview](../../README.md)
