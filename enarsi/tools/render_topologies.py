"""Render RD-01-style SVG and 2× PNG figures from CML YAML and drill evidence."""

import argparse
from collections import Counter
from html import escape
from ipaddress import IPv4Address, IPv4Interface
import json
from pathlib import Path
import re


ENARSI = Path(__file__).resolve().parents[1]
WIDTH = 1120
MARGIN = 32
FONT = "Segoe UI, Arial, sans-serif"
COLOR = {
    "background": "#101e30", "card": "#182c41", "outline": "#344b61",
    "header": "#243b50", "alternate": "#1d3247", "white": "#f3f7fb",
    "text": "#d4e7f8", "muted": "#aec4d6", "OSPF": "#9ccbfa",
    "EIGRP": "#8bdeb9", "focus": "#f5bc75",
}


def rect(x, y, width, height, fill, radius=0, stroke="none"):
    return (f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" '
            f'fill="{COLOR[fill]}" stroke="{COLOR.get(stroke, stroke)}"/>')


def label(x, y, value, size, color="text", weight=400, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" '
            f'fill="{COLOR[color]}" text-anchor="{anchor}">{escape(value)}</text>')


def parse_node(node):
    """Read conventional IOS interface and routing stanzas."""
    stanzas = {}
    stanza = []
    for line in node["configuration"].splitlines():
        if not line.strip():
            continue
        if line[0].isspace():
            stanza.append(line.strip())
        else:
            stanza = stanzas.setdefault(line, [])
    addresses = {}
    for name, commands in stanzas.items():
        if name.startswith("interface "):
            for command in commands:
                if address := re.fullmatch(r"ip address (\S+) (\S+)", command):
                    addresses[name.removeprefix("interface ")] = IPv4Interface("/".join(address.groups()))
    processes = {
        (match[1].upper(), match[2]): commands
        for name, commands in stanzas.items()
        if (match := re.fullmatch(r"router (ospf|eigrp|bgp) (\d+)", name))
    }
    return {
        "name": node["label"],
        "kind": "switch" if node["node_definition"] == "iosvl2" else "router",
        "ports": {port["id"]: port["label"] for port in node["interfaces"]},
        "addresses": addresses,
        "processes": processes,
        "stanzas": stanzas,
    }


def short_port(name):
    for long, short in (("GigabitEthernet", "Gi"), ("FastEthernet", "Fa"),
                        ("Ethernet", "Eth"), ("Loopback", "Lo"), ("Port-channel", "Po")):
        if name.startswith(long):
            return short + name[len(long):]
    return name


def participation(node, port, peer):
    """Resolve IPv4 routing configured on a linked interface or to a directly connected peer."""
    address = node["addresses"].get(port)
    commands = node["stanzas"].get("interface " + port, [])
    protocols = {}
    for (routing, number), process_commands in node["processes"].items():
        for command in process_commands:
            match = re.fullmatch(r"network (\S+) (\S+)(?: area (\S+))?", command)
            if routing in ("OSPF", "EIGRP") and match and address:
                network, wildcard, area = match.groups()
                mask = int(IPv4Address(wildcard)) ^ 0xFFFFFFFF
                if int(address.ip) & mask == int(IPv4Address(network)) & mask:
                    protocols[routing] = (number, area)
            if routing == "BGP" and peer and command.startswith(f"neighbor {peer.ip} remote-as "):
                protocols[routing] = (number, command.split()[-1])
        for command in commands:
            match = re.fullmatch(r"ip ospf (\d+) area (\S+)", command)
            if routing == "OSPF" and match and match[1] == number:
                protocols[routing] = (number, match[2])
    return protocols


def link_details(left, port_a, right, port_b):
    address_a = left["addresses"].get(port_a)
    address_b = right["addresses"].get(port_b)
    left_protocols = participation(left, port_a, address_b)
    right_protocols = participation(right, port_b, address_a)

    if address_a and address_b and address_a.network != address_b.network:
        raise ValueError(f"Subnet mismatch on {left['name']}–{right['name']}")
    address = address_a or address_b
    subnet = str(address.network) if address else f"{short_port(port_a)} ↔ {short_port(port_b)}"
    if "OSPF" in left_protocols and "OSPF" in right_protocols:
        number, area = left_protocols["OSPF"]
        other, other_area = right_protocols["OSPF"]
        if area != other_area:
            raise ValueError(f"OSPF area mismatch on {left['name']}–{right['name']}")
        processes = number if other == number else f"{number}/{other}"
        cost = next((command.split()[-1] for command in left["stanzas"]["interface " + port_a]
                     if command.startswith("ip ospf cost ")), None)
        detail = f"{left['name']} cost {cost} (design)" if cost else None
        return subnet, f"OSPF {processes} · Area {area}", "OSPF", detail
    if "EIGRP" in left_protocols and left_protocols["EIGRP"] == right_protocols.get("EIGRP"):
        return subnet, f"EIGRP AS {left_protocols['EIGRP'][0]}", "EIGRP", None
    if "BGP" in left_protocols and "BGP" in right_protocols:
        left_as, right_as = left_protocols["BGP"]
        kind = "iBGP" if left_as == right_as else "eBGP"
        return subnet, f"{kind} · AS {left_as} ↔ {right_as}", "muted", None
    return subnet, "Physical link", "muted", None


def draw_card(x, y, width, height, node, investigation):
    boundary = any(command.startswith("redistribute ") for commands in node["processes"].values()
                   for command in commands)
    protocols = list(dict.fromkeys("iBGP" if protocol == "BGP" and any(
        line.endswith(f"remote-as {number}") for line in commands
    ) else f"BGP AS {number}" if protocol == "BGP" else protocol
        for (protocol, number), commands in node["processes"].items()))
    color = next((protocol for protocol, _ in node["processes"] if protocol in ("OSPF", "EIGRP")), "muted")
    role = " / ".join(protocols) or node["kind"].capitalize()
    if boundary:
        role = "Redistribution · repair" if investigation else "Redistribution · reference"
        color = "focus"
    elif investigation:
        role, color = "Under investigation", "focus"
    shapes = [
        rect(x, y, width, height, "card", 12, "outline"),
        rect(x + 1, y + 13, 4, height - 26, color, 2),
        label(x + 17, y + 37, node["name"], 28, "white", 700),
        label(x + 18, y + 64, role, 16, color, 600),
    ]
    for index, (port, address) in enumerate(node["display_ports"].items()):
        baseline = y + 91 + 23 * index
        shapes.append(label(x + 18, baseline, short_port(port), 15, "muted", 600))
        shapes.append(label(x + 82, baseline, str(address) if address else "Layer 2", 15))
    return shapes


def read_table(verification, metadata):
    if "verificationTable" not in metadata:
        return metadata["columns"], metadata["rows"]
    lines = verification.splitlines()
    for index, line in enumerate(lines[:-2]):
        if line.startswith("| " + metadata["verificationTable"] + " |"):
            table = [line]
            for row in lines[index + 2:]:
                if not row.startswith("|"):
                    break
                table.append(row)
            headers, *rows = [[cell.strip().replace(chr(96), "") for cell in row.strip("|").split("|")]
                              for row in table]
            return headers, rows
    raise ValueError(f"Missing verification table: {metadata['verificationTable']}")


def draw_table(y, headers, rows, measure, legend=None):
    available = WIDTH - 2 * MARGIN
    if not rows or any(len(row) != len(headers) for row in rows):
        raise ValueError("Verification rows must match their column headers")
    widths = [
        max(measure(value, 15, 600) if index == 0 else measure(value, 16, 400)
            for index, value in enumerate(column)) + 34
        for column in zip(headers, *rows, strict=True)
    ]
    space = (available - sum(widths)) / len(headers)
    if space < 0:
        raise ValueError("Verification rows are too wide. Condense the evidence excerpts.")
    elements = [
        label(MARGIN, y, "Operational verification", 24, "white", 600),
        label(WIDTH - MARGIN, y, "RECORDED PRACTICE RESULTS", 13, "muted", 600, "end"),
        rect(MARGIN, y + 18, available, 34, "header", 4),
    ]
    for index, row in enumerate([headers, *rows]):
        header = index == 0
        row_y = y + 18 + 37 * index
        if not header:
            elements.append(rect(MARGIN, row_y, available, 36, "card" if index % 2 else "alternate"))
        x = MARGIN + 16
        for value, width in zip(row, widths, strict=True):
            elements.append(label(round(x, 2), row_y + 23, value, 15 if header else 16,
                                  "muted" if header else "white", 600 if header else 400))
            x += width + space
    end = y + 18 + 37 * (len(rows) + 1)
    elements.append(label(MARGIN, end + 25, "Source · verification.md", 14, "muted"))
    for x, title, color in legend or (
        (630, "OSPF", "OSPF"),
        (704, "EIGRP", "EIGRP"),
        (782, "Investigation / redistribution boundary", "focus"),
    ):
        elements.append(rect(x, end + 12, 4, 15, color, 2))
        elements.append(label(x + 11, end + 25, title, 14, color, 600))
    return elements, end + 50


def place_cards(nodes, links, metadata):
    names = list(nodes)
    height = max(139, 108 + 23 * max(len(node["display_ports"]) - 1 for node in nodes.values()))
    if "layout" in metadata:
        if set(metadata["layout"]) != set(names):
            raise ValueError("Explicit layout must position every CML node")
        return metadata["layout"], 222, height
    if len(names) == 2 and len(links) == 1:
        return dict(zip(names, [(132, 156), (726, 156)], strict=True)), 262, height
    if len(names) == 3 and len(links) == 2:
        degree = Counter(endpoint for link in links for endpoint in (link[0], link[2]))
        center, = [name for name, count in degree.items() if count == 2]
        ordered = [name for name in names if name != center]
        ordered.insert(1, center)
        return dict(zip(ordered, [(32, 156), (449, 156), (866, 156)], strict=True)), 222, height
    if len(names) == 4:
        diamond = {(names[0], names[1]), (names[0], names[2]), (names[1], names[3]), (names[2], names[3])}
        connected = {tuple(sorted((a, b), key=names.index)) for a, _, b, _ in links}
        if diamond == connected and len(links) == 4:
            middle = 156 + (height + 56) // 2
            positions = [(32, middle), (449, 156), (449, 156 + height + 56), (866, middle)]
            return dict(zip(names, positions, strict=True)), 222, height
    raise ValueError("Add an explicit layout for this graph")


def draw_links(positions, width, height, nodes, links, notes):
    elements = []
    for a, port_a, b, port_b in links:
        if positions[a][0] > positions[b][0]:
            a, port_a, b, port_b = b, port_b, a, port_a
        left, left_y = positions[a]
        right, right_y = positions[b]
        subnet, protocol, color, detail = link_details(nodes[a], port_a, nodes[b], port_b)
        detail = notes.get(f"{a}:{port_a}–{b}:{port_b}", detail)
        begin, end = left + width, right
        if end - begin < 185:
            raise ValueError(f"Leave at least 185 logical pixels for link labels ({a}–{b})")
        mid = (begin + end) / 2
        start_y, end_y = left_y + height // 2, right_y + height // 2
        track = start_y
        if start_y == end_y:
            wire = f"M{begin} {start_y} H{end}"
        else:
            # Fan wires out from the shared card, then run horizontally under the labels.
            if sum(positions[name][0] == left for name in positions) == 1:
                start_y += 20 if end_y > start_y else -20
                elbow = begin + 14
                track = end_y
            else:
                end_y += 20 if start_y > end_y else -20
                elbow = end - 14
            wire = f"M{begin} {start_y} H{elbow} V{end_y} H{end}"
        elements.extend([
            f'<path d="{wire}" fill="none" stroke="{COLOR[color]}" stroke-width="3" '
            'stroke-linejoin="round" stroke-linecap="round"/>',
            label(mid, track - 13, subnet, 17, "white", 600, "middle"),
            label(mid, track + 24, protocol, 15, color, 600, "middle"),
        ])
        if detail:
            elements.append(label(mid, track + 45, detail, 14, "muted", 400, "middle"))
    return elements


def enterprise_diagram(nodes, links, metadata, headers, rows, measure):
    """Arrange the AS 100 core square and its four access links on a fixed grid."""
    grid = metadata["enterprise"]
    if grid.keys() != nodes.keys():
        raise ValueError("Position every enterprise router")
    legend = [(440, "Core", "OSPF"), (540, "Distribution", "focus"),
              (684, "Branch / edge", "EIGRP"), (842, "Physical link", "OSPF")]
    table, height = draw_table(679, headers, rows, measure, legend)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title desc">',
        '<title id="title">Enterprise EIGRP troubleshooting</title>',
        f'<desc id="desc">{escape(metadata["description"])} See README for all endpoints.</desc>',
        rect(0, 0, WIDTH, height, "background"),
        f'<g font-family="{FONT}">',
        label(32, 40, "ENARSI  /  04  EIGRP", 14, "OSPF", 700),
        label(1088, 40, "CORRECTED TOPOLOGY ILLUSTRATION", 14, "muted", 600, "end"),
        label(32, 83, "EIGRP-Mega-Lab  |  Enterprise troubleshooting", 31, "white", 700),
        label(32, 116, metadata["description"], 18),
        label(32, 183, "AS 100", 24, "OSPF", 700),
        label(32, 211, "Ports follow link order", 16),
        label(32, 235, "Left to right or top to bottom", 16),
    ]
    for a, pa, b, pb in links:
        x, y = grid[a][:2]
        u, v = grid[b][:2]
        subnet = link_details(nodes[a], pa, nodes[b], pb)[0]
        ports = f"{short_port(pa)} · {short_port(pb)}"
        if y == v and x < u:
            wire = f"M{x + 168} {y + 42} H{u}"
            tx, ty, anchor = (x + 168 + u) // 2, y + 42, "middle"
        elif x == u and y < v:
            wire = f"M{x + 84} {y + 84} V{v}"
            tx, ty, anchor = x + 100, (y + 84 + v) // 2, "start"
        elif y == v and x > u:
            wire = f"M{u + 168} {y + 42} H{x}"
            tx, ty, anchor = (u + 168 + x) // 2, y + 42, "middle"
            ports = f"{short_port(pb)} · {short_port(pa)}"
        else:
            raise ValueError(f"Unexpected enterprise link {a} to {b}")
        elements.extend([
            f'<path d="{wire}" stroke="{COLOR["OSPF"]}" stroke-width="3"/>',
            label(tx, ty - 10, subnet, 16, "white", 600, anchor),
            label(tx, ty + 22, ports, 15, "muted", 600, anchor),
        ])
    for name, (x, y, role, accent) in grid.items():
        elements.extend([
            rect(x, y, 168, 84, "card", 10, "outline"),
            rect(x + 1, y + 12, 4, 60, accent, 2),
            label(x + 14, y + 35, name, 21, "white", 700),
            label(x + 14, y + 61, role, 15, accent, 600),
        ])
    elements.extend([
        label(32, 525, "MEGA-07   /   4.4.4.4/32", 16, "focus", 700),
        label(32, 558, "R1 → R2 → R4", 20, "white", 600),
        label(224, 558, "284192   ·   preferred", 18),
        label(32, 591, "R1 → R3 → R4", 20, "white", 600),
        label(224, 591, "514592   ·   alternate", 18),
    ])
    return "\n".join([*elements, *table, "</g>", "</svg>"]) + "\n", height


def diagram(folder, metadata, measure):
    import yaml

    readme = (folder / "README.md").read_text(encoding="utf-8")
    verification = (folder / "verification.md").read_text(encoding="utf-8")
    headers, rows = read_table(verification, metadata)
    drill = folder.name
    title = readme.splitlines()[0].removeprefix(f"# {drill} — ")
    if title == readme.splitlines()[0]:
        raise ValueError("Expected drill README title in the form # ID — Title")
    section, section_name = folder.parent.name.split("-", 1)
    lab = yaml.safe_load((folder / "corrected.yaml").read_text(encoding="utf-8"))
    by_id = {node["id"]: parse_node(node) for node in lab["nodes"]}
    nodes = {node["name"]: node for node in by_id.values()}
    if "enterprise" not in metadata and metadata["investigation"] not in nodes:
        raise ValueError("Investigation device is missing from the corrected YAML")
    for node in nodes.values():
        node["display_ports"] = dict(node["addresses"])
    links = []
    for link in lab["links"]:
        left, right = by_id[link["n1"]], by_id[link["n2"]]
        port_a, port_b = left["ports"][link["i1"]], right["ports"][link["i2"]]
        left["display_ports"].setdefault(port_a, None)
        right["display_ports"].setdefault(port_b, None)
        links.append((left["name"], port_a, right["name"], port_b))

    if "enterprise" in metadata:
        return enterprise_diagram(nodes, links, metadata, headers, rows, measure)

    positions, width, card_height = place_cards(nodes, links, metadata)
    card_boxes = [(x, y, x + width, y + card_height) for x, y in positions.values()]
    for index, (left, top, right, bottom) in enumerate(card_boxes):
        if left < MARGIN or right > WIDTH - MARGIN or top < 156:
            raise ValueError("Card placement exceeds the diagram margins")
        if any(left < r + 12 and right + 12 > l and top < b + 12 and bottom + 12 > t
               for l, t, r, b in card_boxes[:index]):
            raise ValueError("Cards must have at least 12 logical pixels of clearance")

    legend = None
    if metadata.get("eigrpOnly"):
        legend = [(688, "EIGRP router and link", "EIGRP"), (888, "Under investigation", "focus")]
    table, height = draw_table(max(y for _, y in positions.values()) + card_height + 55,
                               headers, rows, measure, legend)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="diagram-title diagram-desc">',
        f'<title id="diagram-title">{escape(drill + " | " + title)}</title>',
        f'<desc id="diagram-desc">{escape(metadata["description"])} Addresses and wiring follow '
        'the corrected CML YAML. The table summarizes recorded practice results.</desc>',
        rect(0, 0, WIDTH, height, "background"),
        f'<g font-family="{FONT}">',
        label(MARGIN, 40, f"ENARSI  /  {section}  {section_name.replace('-', ' ').upper()}", 14, "OSPF", 700),
        label(WIDTH - MARGIN, 40, "CORRECTED TOPOLOGY ILLUSTRATION", 14, "muted", 600, "end"),
        label(MARGIN, 83, f"{drill}  |  {title}", 31, "white", 700),
        label(MARGIN, 116, metadata["description"], 18),
        *draw_links(positions, width, card_height, nodes, links, metadata.get("linkNotes", {})),
    ]
    for name, (x, y) in positions.items():
        elements.extend(draw_card(x, y, width, card_height, nodes[name], name == metadata["investigation"]))
    return "\n".join([*elements, *table, "</g>", "</svg>"]) + "\n", height


CHECK_TEXT = """
(inkOnly = false) => {
    const canvas = inkOnly ? document.createElement('canvas').getContext('2d') : null;

    function textBox(node) {
        if (!canvas) return node.getBBox();
        // Font line boxes include leading. For close-spaced labels, measure the visible glyphs.
        const style = getComputedStyle(node);
        canvas.font = `${style.fontWeight} ${style.fontSize} ${style.fontFamily}`;
        canvas.textAlign = {start: 'left', middle: 'center', end: 'right'}[style.textAnchor];
        const metrics = canvas.measureText(node.textContent);
        return {
            x: node.x.baseVal.getItem(0).value - metrics.actualBoundingBoxLeft,
            y: node.y.baseVal.getItem(0).value - metrics.actualBoundingBoxAscent,
            width: metrics.actualBoundingBoxLeft + metrics.actualBoundingBoxRight,
            height: metrics.actualBoundingBoxAscent + metrics.actualBoundingBoxDescent,
        };
    }

    const boxes = [...document.querySelectorAll('svg text')].map(node => {
        const {x, y, width, height} = textBox(node);
        const matrix = node.getCTM();
        const start = new DOMPoint(x, y).matrixTransform(matrix);
        const end = new DOMPoint(x + width, y + height).matrixTransform(matrix);
        return {value: node.textContent, box: {x: start.x, y: start.y,
            width: end.x - start.x, height: end.y - start.y}};
    });
    const height = document.querySelector('svg').height.baseVal.value;
    const width = document.querySelector('svg').width.baseVal.value;
    const problems = [];
    for (const [index, {value, box: a}] of boxes.entries()) {
        if (a.x < 30 || a.x + a.width > width - 30 || a.y < 25 || a.y + a.height > height - 14)
            problems.push('Canvas margin: ' + value);
        for (const {value: other, box: b} of boxes.slice(0, index)) {
            if (a.x < b.x + b.width && b.x < a.x + a.width &&
                a.y < b.y + b.height && b.y < a.y + a.height)
                problems.push('Text overlap: ' + value + ' / ' + other);
        }
    }
    return problems;
}
"""


def main():
    from playwright.sync_api import sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("drills", nargs="*", help="Drill IDs (default: all completed drill folders)")
    parser.add_argument("--browser", help="Path to Chromium or Chrome (default: Playwright Chromium)")
    parser.add_argument("--check", action="store_true", help="Verify existing SVG and PNG without writing")
    options = parser.parse_args()
    metadata = json.loads(Path(__file__).with_name("topology-data.json").read_text(encoding="utf-8"))
    folders = {file.parent.name: file.parent for file in ENARSI.glob("*/*/corrected.yaml")}
    requested = sorted(options.drills or folders)
    if missing := set(requested) - (metadata.keys() & folders.keys()):
        parser.error("Missing drill folder or metadata: " + ", ".join(sorted(missing)))

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(executable_path=options.browser)
        page = browser.new_page(device_scale_factor=2)

        def measure(value, size, weight):
            return page.evaluate(
                """([value, font]) => {
                    const context = document.createElement('canvas').getContext('2d');
                    context.font = font;
                    return Math.ceil(context.measureText(value).width);
                }""",
                [value, f"{weight} {size}px {FONT}"],
            )

        for drill in requested:
            folder = folders[drill]
            svg, height = diagram(folder, metadata[drill], measure)
            page.set_viewport_size({"width": WIDTH, "height": height})
            page.set_content('<body style="margin:0;line-height:0">' + svg + "</body>")
            if problems := page.evaluate(CHECK_TEXT):
                raise ValueError(f"{drill}: " + "; ".join(problems))
            png = page.locator("svg").screenshot(animations="disabled")
            svg_path, png_path = folder / "topology.svg", folder / "topology.png"
            if options.check:
                if svg_path.read_text(encoding="utf-8") != svg or png_path.read_bytes() != png:
                    raise ValueError(f"{drill}: generated files differ from the checked-in exports")
            else:
                svg_path.write_text(svg, encoding="utf-8", newline="\n")
                png_path.write_bytes(png)
            print(f"{drill}: {WIDTH * 2} × {height * 2} PNG, SVG text bounds passed")
        browser.close()


if __name__ == "__main__":
    main()
