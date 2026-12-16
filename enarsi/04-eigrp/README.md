# ENARSI Section 04 — EIGRP

Two three-router drills isolate different causes of lost reachability. The enterprise lab then keeps eight IOSv routers running across ten tickets. Each repair changes the starting conditions for the next investigation.

[Performance dashboard](performance.md) · [MEGA-07 engineering case](EIGRP-Mega-Lab/troubleshooting.md#mega-07) · [ENARSI index](https://github.com/Loganzerb/CCNP-Enterprise-Lab-Portfolio/tree/main/enarsi)

| Start here | Investigation | Evidence | Diagram |
|---|---|---|---|
| [EIGRP-01](EIGRP-01/README.md) | Why did R2 lose a neighbor? | [Adjacency and forwarding](EIGRP-01/verification.md) | [Topology](EIGRP-01/topology.svg) |
| [EIGRP-02](EIGRP-02/README.md) | Why did a working peer omit a /32? | [Metrics and forwarding](EIGRP-02/verification.md) | [Topology](EIGRP-02/topology.svg) |
| [Enterprise mega lab](EIGRP-Mega-Lab/README.md) | [Ten tickets](EIGRP-Mega-Lab/tickets.md) across IPv4 and IPv6 | [Investigations](EIGRP-Mega-Lab/troubleshooting.md) · [Results](EIGRP-Mega-Lab/verification.md) | [Topology](EIGRP-Mega-Lab/topology.svg) |

## Replay and evidence

Import the chosen `initial.yaml` into CML. Allow time for initial IOSv TFTP provisioning before diagnosing routing faults. The delay remains an infrastructure limitation. Compare the result against `corrected.yaml` after troubleshooting. These reconstructed references have not been independently boot-tested. Verification pages summarize recorded sessions. Commands presented for replay are diagnostic suggestions, not terminal transcripts.

EIGRP-03 stopped when practice moved to the persistent lab. Its initial YAML remains in the local archive with no solution or credit.
