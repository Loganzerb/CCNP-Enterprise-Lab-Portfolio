# 19 — SSH and AAA: Privileged management access

**Final status — Authentication and EXEC authorization verified.** I configured SSH version 2 and local AAA on R2-EDGE-A, then logged in from R1-CORE and verified the resulting privilege level.

## Design

![R1-CORE and R2-EDGE-A on the campus network with the recorded SSH session and resulting privilege level](topology.svg)

[Topology PNG](topology.png) · [Project overview](../../README.md)

The diagram shows selected physical campus links from the saved topology and the logical R1-to-R2 SSH session reported during the exercise. Both routers have on-link campus addresses, with R1 Gi1 at `10.30.10.1/24` and R2 Gi0/0 at `10.30.10.2/24`. The Layer 2 forwarding path was outside the recorded test.

## Implementation

| Control | Final setting and evidence |
|---|---|
| Local login authentication | AAA default login method uses the local user database. |
| EXEC authorization | AAA default EXEC authorization uses the local user database. The saved credential entry specifies privilege 15 and a Type 9 secret. |
| SSH transport | SSH version 2 and SSH-only input on VTY 0–4 in the saved configuration. |
| Authentication timing | Timeout corrected from 120 to 60 seconds. The session reported three retries, the IOS default, which is implicit in the checkpoint. |
| Host key | The session recorded a 2048-bit RSA key. The modulus size is a session observation. |

Selected R2 commands verified against the final private checkpoint. Account material and the host key are omitted.

```cisco
aaa new-model
aaa authentication login default local
aaa authorization exec default local
ip domain name enterprise.local
ip ssh time-out 60
ip ssh version 2
line vty 0 4
 transport input ssh
```

The later access-control drill added `access-class VTY-MGMT in` under those VTY lines. The earlier login result establishes local AAA and SSH behavior for its test state. VTY ACL enforcement remains unverified.

## Recorded verification

I initiated SSH from R1 to R2 at `10.30.10.2`. Authentication succeeded, and the local AAA authorization allowed a privileged EXEC session. The original session reported this result from `show privilege`:

```text
Current privilege level is 15
```

For inspection, use `show ip ssh` to confirm the SSH version, timeout, and retry settings. Review the AAA method lists and VTY stanza separately before checking the result of a login. This separates transport setup from account authentication, EXEC authorization, and the later source restriction. [Cisco IOS SSH verification guidance](https://www.cisco.com/c/en/us/td/docs/ios-xml/ios/sec_usr_ssh/configuration/15-mt/sec-usr-ssh-15-mt-book/sec-secure-shell.html)

[Back to project overview](../../README.md)
