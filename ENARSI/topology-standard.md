# Portfolio topology standard

[RD-01 Redistribution direction](03-REDISTRIBUTION/RD-01/topology.svg) sets the visual reference. Use the navy background, Segoe UI type, dark device cards with colored accent bars, and blue, amber and green palette across the portfolio. Identify nodes by their CML name, give each a short role, and explain the colors and line styles used by that diagram. Keep genuine CML screenshots in their evidence locations and identify them as captures.

## File and directory naming

Use uppercase hyphenated names for top-level portfolio collections and numbered sections. Keep `README.md` as the entry point and use lowercase hyphenated names for supporting Markdown files. Match SVG and 2× PNG basenames (for example, `topology.svg` and `topology.png`). Publish a reusable standalone CML checkpoint as `CML-LAB.yaml`; preserve source names in provenance notes. Use descriptive checkpoint names for distinct configurations and `initial.yaml` / `corrected.yaml` for ENARSI troubleshooting pairs.

## Select a level of detail

| Complexity | Show in the illustration | Document in Markdown |
|---|---|---|
| Simple | Compact RD-01 layout, interface addressing and a short operational verification table | Full evidence, any calculated metrics and test limitations |
| Intermediate | Device roles, connections, important subnet and protocol labels, and a short verification summary | Long address lists, policies and procedures |
| Complex | Architecture grouped into logical domains, every physical link and logical overlay, essential labels, and four to six concise operational results | Complete addressing, port pairs, policies, configuration details, detailed verification and limitations |

Draw each physical bundle member as a separate solid line when individual cabling matters. Use a dashed line for each logical overlay and make its meaning clear in the legend. Source the verification summary from documented observations. Identify reported or captured results, saved configuration, and open tests where each applies.

Link the engineering companion and verification from the README alongside the topology exports. Embed the SVG with native Markdown so it fits the content column. Review the full illustration and an 840-pixel-wide preview. Fix crowding in the layout or move technical details to Markdown. Commit the SVG and its matching 2× PNG together.

## Generate a simple ENARSI figure

The ENARSI renderer derives wiring and IPv4 addressing from `corrected.yaml`. On Windows, use Python 3.10 or newer, Segoe UI, PyYAML and Playwright. Install Playwright Chromium or give the renderer a local Chrome path. Run from the repository root.

```powershell
python -m pip install PyYAML playwright
python -m playwright install chromium
python ENARSI/tools/render_topologies.py RD-01
python ENARSI/tools/render_topologies.py --check RD-01
```

Omit the drill ID to select every completed drill. With local Chrome, pass `--browser "C:\Program Files\Google\Chrome\Application\chrome.exe"`. Keep the browser build and fonts consistent for byte-for-byte PNG checks.

Add the drill’s summary and investigation device to [topology-data.json](tools/topology-data.json). Use `verificationTable` with the exact first-column header to include a recorded Markdown table. When evidence is in prose or spread across tables, provide `columns` and `rows` with concise, sourced excerpts. The renderer reads the title and section branding from the drill README and path.

The automatic layouts cover two- and three-device chains and the four-device dual-ASBR diamond. Other layouts can give every node an `[x, y]` card position under `layout`. Leave at least 185 logical pixels between linked card edges. Use an optional `linkNotes` entry for a documented overlay or design detail, keyed by the left and right device and interface as shown by RT-03. Verify the matching exports in the local drill folders and the section distribution ZIP.

## Section 04 EIGRP figures

Run `python ENARSI/tools/render_topologies.py EIGRP-01 EIGRP-02 EIGRP-Mega-Lab` and repeat with `--check`. The standalone entries use `eigrpOnly` for their legend. The [enterprise figure](04-EIGRP/EIGRP-Mega-Lab/topology.svg) uses an `enterprise` grid of card positions, roles and accents. Its compact horizontal links use 128 pixels for subnets and port pairs. The [interface map](04-EIGRP/EIGRP-Mega-Lab/README.md#interface-map) gives every endpoint. The MEGA-07 inset reports observed path metrics.

## Section 05 OSPF figure

The [OSPF Mega Lab figure](05-OSPF/OSPF-Mega-Lab/topology.svg) uses the portfolio palette with distinct accents for the backbone, stub area and NSSA. Its [topology reference](05-OSPF/OSPF-Mega-Lab/topology.md) documents the interface map and its [verification summary](05-OSPF/OSPF-Mega-Lab/verification.md) identifies final configuration evidence and open operational checks.

## Generate an ENCOR figure

Register the graph and source files in [encor-topology-data.json](tools/encor-topology-data.json). Simple and intermediate ENCOR figures use the existing grid renderer and its recorded verification table. Existing entries default to the intermediate layout. For an architecture-first diagram, set `"complexity": "complex"` and point `complex_layout` to a JSON file in [complex-topologies](tools/complex-topologies/). Use the [implementation flagship](tools/complex-topologies/flagship.json) as a reference.

A complex layout gives each device a position, a card width and a short role. Each route follows the matching link in graph order and carries the endpoint ports, an SVG path, and any essential labels. The graph supplies device IDs and accents, physical and logical paths, and source-document paths. The layout adds domain boxes, a legend and verification rows. Put complete engineering tables and sources in Markdown.

```powershell
python ENARSI/tools/render_encor_topologies.py 06-ETHERCHANNEL/topology.svg
python ENARSI/tools/render_encor_topologies.py --check-svg
python ENARSI/tools/render_encor_topologies.py --check ENCOR-IMPLEMENTATION-PORTFOLIO/topology.svg
python ENARSI/tools/render_encor_topologies.py --preview "$env:TEMP\encor-topology-preview" ENCOR-IMPLEMENTATION-PORTFOLIO/topology.svg
```

Pass repository-relative SVG paths to limit a run. `--check-svg` compares complex SVGs without a browser. `--check` compares both exports using the installed Chromium and fonts. `--preview` produces standalone 840-pixel images for readability review. Use the workstation’s admission controls for browser rendering.

## Portfolio audit

| Collection | Illustrations | Readability refinements |
|---|---:|---:|
| ENARSI routing fundamentals, filtering and redistribution | 22 | 0 |
| ENARSI EIGRP | 3 | 0 |
| ENARSI OSPF | 1 | 0 |
| ENCOR standalone modules | 27 | 0 |
| ENCOR implementation case diagrams | 20 | 0 |
| ENCOR flagship and integrated lab overviews | 4 | 4 |
| **Total** | **77** | **4** |

The four refined ENCOR overviews use the architecture-first layout. The campus FHRP illustration uses the standard topology.svg and topology.png filenames. The native AAA workbench screenshot and QoS measurement chart remain in the supporting evidence. [AAA capture](../20-AAA-DEVICE-SECURITY/verification/README.md) · [QoS measurements](../ENCOR-INTEGRATED-LABS/20B-ENTERPRISE-WAN-QOS/verification/traffic-performance.png)
