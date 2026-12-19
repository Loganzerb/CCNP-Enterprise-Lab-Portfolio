"""Build architecture-first SVGs from authored layouts and the shared ENCOR graph."""

from html import escape

from render_topologies import COLOR, FONT, MARGIN, WIDTH, label, rect


ACCENTS = {"blue": "OSPF", "amber": "focus", "green": "EIGRP", "neutral": "muted"}


def stroke(path, color, width=3, dashed=False):
    dash = ' stroke-dasharray="9 7"' if dashed else ""
    return (f'<path d="{escape(path)}" fill="none" stroke="{COLOR[color]}" stroke-width="{width}" '
            f'stroke-linecap="round" stroke-linejoin="round"{dash}/>')


def positioned_label(item, size=18, weight=600):
    x, y, text, anchor, color, *size_override = item
    return label(x, y, text, size_override[0] if size_override else size,
                 ACCENTS.get(color, color), weight, anchor)


def device_card(name, accent, box):
    x, y, width, role = box
    return [
        f'<g data-device="{escape(name)}">',
        rect(x, y, width, 66, "card", 12, "outline"),
        rect(x + 1, y + 10, 4, 46, accent, 2),
        label(x + 16, y + 29, name, 23, "white", 700),
        label(x + 16, y + 53, role, 18, accent, 600),
        "</g>",
    ]


def verification_panel(verification, y, kicker):
    if not 4 <= len(verification) <= 6 or any(len(row) != 2 or not all(row) for row in verification):
        raise ValueError("A complex layout needs four to six concise verification results")
    rows = (len(verification) + 1) // 2
    span = WIDTH - 2 * MARGIN
    bottom = y + 46 + 50 * rows
    elements = [
        rect(MARGIN, y, span, bottom - y, "card", 12, "outline"),
        rect(MARGIN + 1, y + 1, span - 2, 35, "header", 10),
        label(MARGIN + 19, y + 25, "Operational verification", 22, "white", 700),
        label(WIDTH - MARGIN - 19, y + 24, kicker, 16, "muted", 700, "end"),
        rect(MARGIN + 1, y + 87, span - 2, 50, "alternate"),
        stroke(f"M{WIDTH // 2} {y + 37} V{bottom - 2}", "outline", 1),
    ]
    for index, (title, result) in enumerate(verification):
        x = (MARGIN + 19, WIDTH // 2 + 18)[index % 2]
        baseline = y + 58 + 50 * (index // 2)
        elements.extend((label(x, baseline, title, 20, "white", 700),
                         label(x, baseline + 22, result, 18)))
    return elements, bottom + 23


def architecture_diagram(data, layout):
    """Compose a presentation around a complete, explicitly routed device graph."""
    nodes = {node["id"]: node for node in data["nodes"]}
    if nodes.keys() != layout["devices"].keys() or len(nodes) != len(data["nodes"]):
        raise ValueError("Complex layout device IDs must match the topology graph")
    if len(data["links"]) != len(layout["routes"]):
        raise ValueError("Complex layout needs one route per physical link or logical overlay")
    legend_y = layout["legend_y"]
    panel, height = verification_panel(layout["verification"], legend_y + 24, layout["verification_kicker"])
    description = layout.get("description", data["description"] + " See the companion for evidence scope.")
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" '
        f'viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="diagram-title diagram-desc">',
        f'<title id="diagram-title">{escape(layout["title"])}</title>',
        f'<desc id="diagram-desc">{escape(description)}</desc>',
        rect(0, 0, WIDTH, height, "background"),
        f'<g font-family="{FONT}">',
        label(MARGIN, 39, data["brand"], 16, "OSPF", 700),
        label(WIDTH - MARGIN, 39, layout["kicker"], 16, "muted", 600, "end"),
        label(MARGIN, 82, layout["title"], 38, "white", 700),
        label(MARGIN, 115, layout["subtitle"], 21),
    ]
    for domain in layout["domains"]:
        elements.append(rect(*domain["box"], "background", 14, "outline"))
    for domain in layout["domains"]:
        for index, item in enumerate(domain["labels"]):
            elements.append(positioned_label(item, 18 if index else 19, 600 if index else 700))

    annotations = list(layout.get("labels", []))
    for link, route in zip(data["links"], layout["routes"], strict=True):
        a, b, caption, accent, *kind = link
        left, right = route["from"], route["to"]
        if (left.split()[0], right.split()[0]) != (a, b) or not route["path"]:
            raise ValueError(f"Complex layout route must follow graph order for {a} and {b}")
        logical = kind == ["logical"]
        link_type = "logical" if logical else "physical"
        description = route.get("description", caption)
        elements.extend((
            f'<g data-link="{link_type}" data-from="{escape(left)}" data-to="{escape(right)}">',
            f'<title>{escape(f"{left} ↔ {right} · {description}")}</title>',
            stroke(route["path"], ACCENTS[accent], dashed=logical),
            "</g>",
        ))
        annotations.extend(route.get("labels", []))
    elements.extend(positioned_label(item) for item in annotations)
    for name, box in layout["devices"].items():
        elements.extend(device_card(name, ACCENTS[nodes[name]["accent"]], box))
    for x, accent, caption, dashed in layout["legend"]:
        color = ACCENTS[accent]
        elements.extend((stroke(f"M{x} {legend_y - 6} H{x + 38}", color, dashed=dashed),
                         label(x + 50, legend_y, caption, 18, color, 600)))
    elements.extend((*panel, "</g>", "</svg>"))
    return "\n".join(elements) + "\n", WIDTH, height