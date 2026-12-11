# ENARSI topology standard

[RD-01 Redistribution direction](03-redistribution/RD-01/topology.svg) is the visual reference. The generator applies the same layout and styling to new ENARSI diagrams.

## Figure layout

- Use the `#101e30` navy canvas, 32-pixel margins and Segoe UI with Arial fallback. Follow the section identifier with the drill title and a one-sentence implementation description.
- Label the top right **Corrected topology illustration**. Keep native CML screenshots in their evidence locations and identify them as captures.
- Use aligned dark device cards and a vertical accent bar. Use blue for OSPF, green for EIGRP and amber for investigation devices and redistribution boundaries. Keep other protocols neutral. Show the blue, green and amber key on every diagram and apply those colors to cards or links according to their roles. Name the role on the card and the routing protocol on the link.
- Show CML node names, interface abbreviations, configured IPv4 addresses and CIDR prefixes. Label design-only values, such as the configured OSPF costs on RD-03, as design values.
- Keep the **Operational verification** table beneath the topology. Use observed results from the local `verification.md`. Preserve distinctions such as intentionally filtered prefixes, calculated metrics and untested behavior. Keep the full evidence and limitations in the verification page.
- Commit `topology.svg` and its matching `topology.png` together. Use a 1,120-pixel SVG width and a 2,240-pixel PNG width, with height determined by the layout and evidence. Link the SVG, PNG and verification page relative to the drill README.

## Generate a drill figure

Use Python 3.10 or newer on Windows with Segoe UI. Install PyYAML and Playwright, then install Playwright Chromium or supply the path to local Chrome. Run from the repository root.

```powershell
python -m pip install PyYAML playwright
python -m playwright install chromium
python enarsi/tools/render_topologies.py RD-01
python enarsi/tools/render_topologies.py --check RD-01
```

Omit the drill ID to generate or check every completed drill. With local Chrome, pass `--browser "C:\Program Files\Google\Chrome\Application\chrome.exe"`. Use the same browser build and fonts when checking the PNG byte for byte.

Add the drill’s summary and investigation device to [topology-data.json](tools/topology-data.json). Use `verificationTable` with the exact first-column header to include a recorded Markdown table. For evidence reported in prose or spread across several tables, provide `columns` and `rows` with concise, sourced excerpts. The renderer reads title and section branding from the drill README and path, and derives wiring and addressing from `corrected.yaml`.

The automatic layouts cover two- and three-device chains and the four-device dual-ASBR diamond. Other horizontal layouts can give every node an `[x, y]` card position under `layout`. Leave at least 185 logical pixels between linked card edges. Use an optional `linkNotes` entry for a documented overlay or design detail, keyed by the left and right device and interface as shown by RT-03. Extend the renderer for wiring or IOS address formats outside those supported by the shared layout. Inspect the exports at README width and full size, then verify the matching copies in the local drill folders and the section distribution ZIP.

## Portfolio audit

| Collection | Illustrations audited | Illustration pairs updated | Illustration pairs preserved |
|---|---:|---:|---:|
| ENARSI 01 Routing Fundamentals | 6 | 6 | 0 |
| ENARSI 02 Route Filtering and Route Maps | 7 | 7 | 0 |
| ENARSI 03 Redistribution | 9 | 9 | 0 |
| ENCOR standalone modules | 27 | 27 | 0 |
| ENCOR implementation case diagrams | 20 | 20 | 0 |
| ENCOR flagship and integrated lab overviews | 4 | 4 | 0 |
| **Total** | **73** | **73** | **0** |

The genuine AAA workbench screenshot keeps its original file. The portfolio banner and QoS measurements chart are outside the topology count. [AAA capture and evidence](../20-AAA-DEVICE-SECURITY/verification/README.md) · [QoS measurements chart](../encor-integrated-labs/20B-ENTERPRISE-WAN-QOS/verification/traffic-performance.png)

All 51 ENCOR explanatory figures use the RD-01 visual style. Each PNG is a 2× export of its current SVG, including the 19 standalone pairs whose earlier versions used different compositions. The earlier enterprise artwork remains available in Git history. [EtherChannel SVG](../06-ETHERCHANNEL/topology.svg) · [EtherChannel PNG](../06-ETHERCHANNEL/topology.png)

## Generate an ENCOR figure

The ENCOR renderer reuses the ENARSI palette, typography and SVG primitives. Its device grid grows to fit campus and WAN layouts. Solid lines show physical connections or bundles, and dashed lines identify logical connections. Each figure gives the colors meanings specific to the lab. The verification table summarizes recorded results and identifies evidence limitations relevant to the figure. Flagship layouts can supplement the graph with saved addressing, routing or policy tables.

Update [ENCOR figure data](tools/encor-topology-data.json) against the saved configuration and evidence before regenerating a figure. Preserve the existing SVG and PNG paths, including the campus FHRP pair. The same dependencies and browser requirements apply as for ENARSI.

```powershell
python enarsi/tools/render_encor_topologies.py 06-ETHERCHANNEL/topology.svg
python enarsi/tools/render_encor_topologies.py --check
python enarsi/tools/render_encor_topologies.py --preview "$env:TEMP\encor-topology-preview"
```

Supply one or more repository-relative SVG paths to limit a run. An unrestricted check compares all 51 pairs with freshly rendered exports. Use the same browser build and font installation for byte-for-byte PNG checks. Previews use the width of a typical GitHub README content column.
