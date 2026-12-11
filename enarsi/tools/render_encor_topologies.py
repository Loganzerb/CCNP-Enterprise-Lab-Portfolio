"""Render ENCOR topology illustrations in the shared RD-01 visual style."""

import argparse
from base64 import b64decode
from collections import defaultdict
from functools import cache
from heapq import heappop, heappush
from html import escape
import json
import os
from pathlib import Path
import struct
from urllib.parse import quote

from render_topologies import CHECK_TEXT, COLOR, FONT, MARGIN, WIDTH, label, rect


ROOT = Path(__file__).resolve().parents[2]
ACCENTS = {"blue": "OSPF", "amber": "focus", "green": "EIGRP", "neutral": "muted"}
CARD_WIDTH = 224
COLUMN_PITCH = 390
ROW_GAP = 112


def wrap(text, width, size, weight, measure):
    lines = []
    line = ""
    for word in text.split():
        candidate = f"{line} {word}" if line else word
        if measure(candidate, size, weight) <= width:
            line = candidate
        else:
            if not line or measure(word, size, weight) > width:
                raise ValueError(f"Cannot fit {word!r} in {width} pixels")
            lines.append(line)
            line = word
    return lines + [line]


def card_content(node, measure, card_width):
    x, y = 18, 0
    content_width = card_width - 2 * x
    color = ACCENTS[node["accent"]]
    name = node["id"]
    size = next((size for size in (27, 24, 21, 19, 17) if measure(name, size, 700) <= content_width), None)
    elements = []
    if size:
        elements.append(label(x, 36, name, size, "white", 700))
        y = 62
    else:
        lines = wrap(name.replace("-", "- "), content_width, 19, 700, measure)
        for row, line in enumerate(lines):
            elements.append(label(x, 32 + row * 24, line.replace("- ", "-"), 19, "white", 700))
        y = 32 + len(lines) * 24
    for line in wrap(node["role"], content_width, 16, 600, measure):
        elements.append(label(x, y, line, 16, color, 600))
        y += 23
    y += 7
    for field, value in node.get("details", []):
        field_width = measure(field, 15, 600)
        if field_width + measure(value, 15, 400) <= content_width - 11:
            elements.append(label(x, y, field, 15, "muted", 600))
            elements.append(label(x + max(58, field_width + 10), y, value, 15))
            if measure(value, 15, 400) + max(58, field_width + 10) > content_width:
                elements[-1] = label(x + field_width + 10, y, value, 15)
            y += 22
        else:
            elements.append(label(x, y, field, 15, "muted", 600))
            y += 22
            for line in wrap(value, content_width, 15, 400, measure):
                elements.append(label(x, y, line, 15))
                y += 22
            y += 4
    return color, elements, max(99, y + 1)


def collides(a, b):
    return a[0] < b[2] and a[2] > b[0] and a[1] < b[3] and a[3] > b[1]


def bounds(a, b, pad=0):
    return (min(a[0], b[0]) - pad, min(a[1], b[1]) - pad,
            max(a[0], b[0]) + pad, max(a[1], b[1]) + pad)


def segments(points):
    return list(zip(points, points[1:]))


def port_sides(a, b):
    left, top = a
    right, bottom = b
    if top != bottom:
        return ("S", "N") if top < bottom else ("N", "S")
    return ("E", "W") if left < right else ("W", "E")


def graph_ports(nodes, boxes, links, sides):
    # Allocate a separate side slot for each incident edge. The opposite position
    # orders the ports at forks so that adjoining wires fan out directly.
    incidents = defaultdict(list)
    for index, (a, b, *_) in enumerate(links):
        sa, sb = sides.get(index + 1) or port_sides(nodes[a]["at"], nodes[b]["at"])
        for side, local, remote, endpoint in ((sa, a, b, 0), (sb, b, a, 1)):
            col, row = nodes[remote]["at"]
            incidents[local, side].append((col if side in "NS" else row, index, endpoint))
    ports = {}
    for (name, side), entries in incidents.items():
        x, y, right, bottom = boxes[name]
        count = len(entries)
        span = right - x if side in "NS" else bottom - y
        # Parallel links use compact, symmetric spacing near the center of the card.
        pitch = min(43, (span - 32) // max(1, count - 1))
        for rank, (_, index, endpoint) in enumerate(sorted(entries)):
            offset = round((span + (2 * rank - count + 1) * pitch) / 2)
            anchor, outside = {
                "N": ((x + offset, y), (x + offset, y - 16)),
                "S": ((x + offset, bottom), (x + offset, bottom + 16)),
                "W": ((x, y + offset), (x - 16, y + offset)),
                "E": ((right, y + offset), (right + 16, y + offset)),
            }[side]
            ports[index, endpoint] = anchor, outside
    return ports


def routing_grid(boxes, ports, width, top, bottom):
    xs = {MARGIN, width - MARGIN}
    ys = {top - 28, bottom + 30}
    for x, y, right, lower in boxes.values():
        xs.update((x - 16, right + 16))
        ys.update((y - 16, lower + 16))
    for _, (x, y) in ports.values():
        xs.add(x)
        ys.add(y)
    for coordinates in (xs, ys):
        ordered = sorted(coordinates)
        for a, b in zip(ordered, ordered[1:]):
            if b - a >= 29:
                coordinates.update(round(a + (b - a) * ratio) for ratio in (0.25, 0.5, 0.75))
    return sorted(xs), sorted(ys)


def simplify(points):
    result = [points[0]]
    for a, b, c in zip(points, points[1:], points[2:]):
        if not (a[0] == b[0] == c[0] or a[1] == b[1] == c[1]):
            result.append(b)
    return result + [points[-1]]


def route(start, finish, grid, obstacles, used):
    """Find a short orthogonal path with clear cards and distinct wire tracks."""
    xs, ys = grid
    start_cell = (xs.index(start[0]), ys.index(start[1]))
    end_cell = (xs.index(finish[0]), ys.index(finish[1]))
    queue = [(0, 0, *start_cell, -1)]
    costs = {(*start_cell, -1): 0}
    parents = {}
    while queue:
        _, cost, ix, iy, direction = heappop(queue)
        state = (ix, iy, direction)
        if cost != costs[state]:
            continue
        if (ix, iy) == end_cell:
            points = [(xs[ix], ys[iy])]
            while state in parents:
                state = parents[state]
                points.append((xs[state[0]], ys[state[1]]))
            return list(reversed(points))
        p = xs[ix], ys[iy]
        for nx, ny, axis in ((ix - 1, iy, 0), (ix + 1, iy, 0), (ix, iy - 1, 1), (ix, iy + 1, 1)):
            if not (0 <= nx < len(xs) and 0 <= ny < len(ys)):
                continue
            q = xs[nx], ys[ny]
            envelope = bounds(p, q, 1)
            if any(collides(envelope, box) for box in obstacles):
                continue
            distance = abs(q[0] - p[0]) + abs(q[1] - p[1])
            penalty = 0
            for a, b in used:
                if collides(envelope, bounds(a, b, 7)):
                    same_axis = (a[1] == b[1]) if axis == 0 else (a[0] == b[0])
                    penalty += distance * 8 if same_axis else 5
            updated = cost + distance + penalty + (38 if direction not in (-1, axis) else 0)
            successor = (nx, ny, axis)
            if updated < costs.get(successor, float("inf")):
                costs[successor] = updated
                parents[successor] = state
                estimate = abs(finish[0] - q[0]) + abs(finish[1] - q[1])
                heappush(queue, (updated + estimate, updated, *successor))
    raise ValueError(f"No clear route between {start} and {finish}")


def chip_positions(wire, width):
    for (x, y), (right, bottom) in sorted(segments(wire),
                                           key=lambda s: -sum(abs(a - b) for a, b in zip(*s))):
        length = abs(right - x) + abs(bottom - y)
        if length < 25:
            continue
        for ratio in (0.5, 0.33, 0.67, 0.15, 0.85):
            cx, cy = round(x + (right - x) * ratio), round(y + (bottom - y) * ratio)
            if y == bottom:
                yield cx, cy
            else:
                for offset in (width // 2 + 9, -width // 2 - 9):
                    yield cx + offset, cy
                yield cx, cy


def draw_links(links, nodes, boxes, width, top, bottom, measure, sides):
    ports = graph_ports(nodes, boxes, links, sides)
    grid = routing_grid(boxes, ports, width, top, bottom)
    obstacles = [(x - 8, y - 8, r + 8, b + 8) for x, y, r, b in boxes.values()]
    wires = {}
    for index in sorted(range(len(links)), key=lambda i: (len(links[i]), i)):
        a, start = ports[index, 0]
        b, end = ports[index, 1]
        wires[index] = simplify([a, *route(start, end, grid, obstacles,
                                            [segment for wire in wires.values() for segment in segments(wire)]), b])

    drawing, captions, overflow = [], [], []
    occupied = list(obstacles)
    for index, (_, _, caption, accent, *style) in enumerate(links):
        wire = wires[index]
        points = " ".join(f"{x},{y}" for x, y in wire)
        color = ACCENTS[accent]
        dash = ' stroke-dasharray="8 6"' if style else ""
        drawing.append(f'<polyline points="{points}" fill="none" stroke="{COLOR["background"]}" '
                       'stroke-width="8" stroke-linejoin="round"/>')
        drawing.append(f'<polyline points="{points}" fill="none" stroke="{COLOR[color]}" '
                       f'stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"{dash}/>')
        for x, y in (wire[0], wire[-1]):
            drawing.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="{COLOR[color]}"/>')
        other_wires = [bounds(a, b, 4) for i, w in wires.items() if i != index for a, b in segments(w)]
        fallback = f"L{index + 1}"
        for text in (caption, fallback):
            chip_width = measure(text, 16, 600) + 16
            for x, y in chip_positions(wire, chip_width):
                box = (x - chip_width / 2, y - 12, x + chip_width / 2, y + 12)
                if (box[0] >= MARGIN and box[2] <= width - MARGIN and box[1] >= top - 45
                        and box[3] <= bottom + 48 and not any(collides(box, b) for b in occupied + other_wires)):
                    captions += [rect(box[0], box[1], chip_width, 24, "background", 5, "outline"),
                                 label(x, y + 5, text, 16, color, 600, "middle")]
                    occupied.append(box)
                    break
            else:
                continue
            if text == fallback:
                overflow.append((index, fallback))
            break
        else:
            raise ValueError(f"No visible position for link label {caption!r}: {wire}")
    return drawing + captions, overflow


def design_table(section, width, y, measure):
    """Show saved interface and policy details that would crowd the topology."""
    headers, rows = section["columns"], section["rows"]
    if not headers or not rows or any(len(row) != len(headers) for row in rows):
        raise ValueError(f"Invalid design table: {section['title']}")
    available = width - 2 * MARGIN
    minimums, preferred = [], []
    for index, (header, *values) in enumerate(zip(headers, *rows, strict=True)):
        weight = 600 if index == 0 else 400
        minimums.append(max(
            [measure(word, 15, 600) for word in header.split()]
            + [measure(word, 16, weight) for value in values for word in value.split()]
        ) + 34)
        preferred.append(max(measure(header, 15, 600),
                             *(measure(value, 16, weight) for value in values)) + 34)
    remaining = available - sum(minimums)
    if remaining < 0:
        raise ValueError(f"Design table columns cannot fit: {section['title']}")
    expansion = [target - minimum for target, minimum in zip(preferred, minimums, strict=True)]
    need = sum(expansion)
    if remaining >= need:
        column_widths = [target + (remaining - need) / len(headers) for target in preferred]
    else:
        column_widths = [minimum + remaining * extra / need
                         for minimum, extra in zip(minimums, expansion, strict=True)]
    elements = [label(MARGIN, y, section["title"], 22, "white", 600)]
    y += 17
    for index, row in enumerate([headers, *rows]):
        size = 15 if index == 0 else 16
        cells = []
        x = MARGIN + 16
        for column, (value, column_width) in enumerate(zip(row, column_widths, strict=True)):
            weight = 600 if index == 0 or column == 0 else 400
            lines = wrap(value, column_width - 32, size, weight, measure)
            cells.append((x, weight, lines))
            x += column_width
        height = 13 + 24 * max(len(lines) for _, _, lines in cells)
        fill = "header" if index == 0 else ("card" if index % 2 else "alternate")
        elements.append(rect(MARGIN, y, available, height, fill, 4 if index == 0 else 0))
        for x, weight, lines in cells:
            elements.extend(label(round(x, 2), y + 23 + 24 * line, text, size,
                                  "muted" if index == 0 else "white", weight)
                            for line, text in enumerate(lines))
        y += height + 2
    return elements, y


def evidence_panel(data, width, y, measure):
    available = width - MARGIN * 2
    split = MARGIN + round(available * 0.28)
    results_color = "EIGRP" if ["green", "Recorded results"] in data["legend"] else "muted"
    elements = [
        label(MARGIN, y, "Operational verification", 24, "white", 600),
        label(width - MARGIN, y, "RECORDED PRACTICE RESULTS", 13, results_color, 600, "end"),
        rect(MARGIN, y + 18, available, 34, "header", 4),
        label(MARGIN + 16, y + 41, "Check", 15, "muted", 600),
        label(split + 16, y + 41, "Recorded result or evidence status", 15, "muted", 600),
    ]
    y += 55
    for index, (check, result) in enumerate(data["evidence"]):
        left = wrap(check, split - MARGIN - 32, 16, 600, measure)
        right = wrap(result, width - MARGIN - split - 32, 16, 400, measure)
        height = 13 + 24 * max(len(left), len(right))
        elements.append(rect(MARGIN, y, available, height, "card" if index % 2 == 0 else "alternate"))
        for lines, x, weight in ((left, MARGIN + 16, 600), (right, split + 16, 400)):
            elements.extend(label(x, y + 23 + index * 24, line, 16, "white", weight)
                            for index, line in enumerate(lines))
        y += height + 2

    if note := data.get("note"):
        note_color = "focus" if ["amber", "Evidence boundary"] in data["legend"] else "muted"
        for line in wrap(note, available - 24, 16, 400, measure):
            elements.append(label(MARGIN + 12, y + 24, line, 16, note_color))
            y += 23
        y += 6

    for section in data.get("sections", []):
        table, y = design_table(section, width, y + 43, measure)
        elements.extend(table)

    y += 25
    elements.append(label(MARGIN, y, "Source documents", 15, "muted", 600))
    source_x = MARGIN + 140
    source_baseline = y
    location = (ROOT / data["svg"]).parent
    for source in data["sources"]:
        relative = Path(os.path.relpath(ROOT / source, location)).as_posix()
        if source_x + measure(relative, 15, 400) > width - MARGIN:
            source_baseline += 22
            source_x = MARGIN + 140
        href = quote(relative, safe="/.")
        elements.append(f'<a href="{href}">{label(source_x, source_baseline, relative, 15, "OSPF")}</a>')
        source_x += measure(relative, 15, 400) + 26
    return elements, source_baseline + 30


def diagram(data, measure):
    nodes = {node["id"]: node for node in data["nodes"]}
    positions = [tuple(node["at"]) for node in nodes.values()]
    if not positions or len(nodes) != len(data["nodes"]) or len(set(positions)) != len(positions):
        raise ValueError("Every card needs a unique device name and grid position")
    for a, b, caption, accent, *style in data["links"]:
        if a == b or a not in nodes or b not in nodes or accent not in ACCENTS or style not in ([], ["logical"]):
            raise ValueError(f"Invalid link {a}–{b}: {caption}")
    sides = {int(number): pair for number, pair in data.get("link_ports", {}).items()}
    if any(number < 1 or number > len(data["links"]) or len(pair) != 2
           or any(side not in ("N", "E", "S", "W") for side in pair)
           for number, pair in sides.items()):
        raise ValueError("Port sides must identify a link and two card edges")
    if not data["evidence"] or not data["sources"] or any(not (ROOT / p).is_file() for p in data["sources"]):
        raise ValueError("Recorded evidence and repository source files are required")

    cols, rows = (max(items) + 1 for items in zip(*positions))
    layout = data.get("layout", {})
    card_width = layout.get("card_width", CARD_WIDTH)
    arrangement = layout.get("column_pitch", 600 if cols == 2 else COLUMN_PITCH)
    row_gap = layout.get("row_gap", ROW_GAP)
    if card_width < CARD_WIDTH or arrangement < card_width + 96 or row_gap < 74:
        raise ValueError("Keep cards at least 224 px wide with room for links and labels")
    span = card_width + (cols - 1) * arrangement
    width = max(WIDTH, span + 2 * (MARGIN + 20))
    row_start = 190
    boxes, contents = {}, {}
    summary = wrap(data["description"], width - 2 * MARGIN, 18, 400, measure)
    row_start += (len(summary) - 1) * 23
    center = (width - span) // 2

    for row in range(rows):
        tier = [node for node in nodes.values() if node["at"][1] == row]
        if not tier:
            row_start += row_gap // 2
            continue
        contents.update((node["id"], card_content(node, measure, card_width)) for node in tier)
        height = max(contents[node["id"]][2] for node in tier)
        for node in tier:
            x = center + arrangement * node["at"][0]
            boxes[node["id"]] = x, row_start, x + card_width, row_start + height
        row_start += height + row_gap

    top = min(b[1] for b in boxes.values())
    bottom = max(b[3] for b in boxes.values())
    links, overflow = draw_links(data["links"], nodes, boxes, width, top, bottom, measure, sides)
    cards = []
    for name, (x, y, right, lower) in boxes.items():
        color, content, _ = contents[name]
        cards.extend([f'<g transform="translate({x} {y})">',
                      rect(0, 0, right - x, lower - y, "card", 12, "outline"),
                      rect(1, 13, 4, lower - y - 26, color, 2), *content, "</g>"])
    split = data["svg"].split("/")
    brand = data.get("brand", "ENCOR  /  IMPLEMENTATION CASE" if split[0] == "encor-implementation-portfolio"
                     else "ENCOR  /  " + split[0].replace("-", " "))
    legend = []
    lx = MARGIN
    for accent, caption in data["legend"]:
        color = ACCENTS[accent]
        legend.extend((rect(lx, top - 48, 4, 15, color, 2), label(lx + 11, top - 35, caption, 15, color, 600)))
        lx += measure(caption, 15, 600) + 32
    if any(len(link) == 5 for link in data["links"]):
        legend.extend((f'<path d="M{lx} {top - 41}h21" stroke="{COLOR["muted"]}" stroke-width="2" '
                       'stroke-dasharray="6 4"/>', label(lx + 27, top - 35, "Logical connection", 15, "muted")))
    detail = []
    y = bottom + 72
    if overflow:
        detail.append(label(MARGIN, y, "Link labels", 18, "white", 600))
        for index, tag in sorted(overflow):
            a, b, caption, accent, *_ = data["links"][index]
            y += 26
            detail.append(label(MARGIN, y, tag, 16, ACCENTS[accent], 700))
            detail.append(label(MARGIN + 44, y, f"{a}  ↔  {b}  ·  {caption}", 16))
        y += 37
    panel, height = evidence_panel(data, width, y, measure)
    elements = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" role="img" aria-labelledby="diagram-title diagram-desc">',
        f'<title id="diagram-title">{escape(data["title"])}</title>',
        f'<desc id="diagram-desc">{escape(data["description"])} The verification panel summarizes recorded evidence.</desc>',
        rect(0, 0, width, height, "background"),
        f'<g font-family="{FONT}">',
        label(MARGIN, 40, brand, 14, "OSPF", 700),
        label(width - MARGIN, 40, data.get("kind", "TOPOLOGY ILLUSTRATION"), 14, "muted", 600, "end"),
        label(MARGIN, 83, data["title"], 31, "white", 700),
        *(label(MARGIN, 116 + i * 23, line, 18) for i, line in enumerate(summary)),
        *legend, *links, *cards, *detail, *panel, "</g>", "</svg>",
    ]
    return "\n".join(elements) + "\n", width, height


def main():
    from playwright.sync_api import sync_playwright

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("figures", nargs="*", help="Repository-relative SVG paths (default: all)")
    browser_options = parser.add_mutually_exclusive_group()
    browser_options.add_argument("--browser", help="Path to Chrome or Chromium")
    browser_options.add_argument("--cdp-endpoint", help="Use an existing managed Chromium session")
    parser.add_argument("--data", type=Path, action="append", help=argparse.SUPPRESS)
    output = parser.add_mutually_exclusive_group()
    output.add_argument("--preview", type=Path, help="Save 840 px README previews without changing the artwork")
    output.add_argument("--check", action="store_true", help="Require existing SVG and 2× PNG to match")
    options = parser.parse_args()
    data = [item for path in options.data or [Path(__file__).with_name("encor-topology-data.json")]
            for item in json.loads(path.read_text(encoding="utf-8"))]
    figures = {item["svg"]: item for item in data}
    if set(options.figures) - figures.keys() or len(figures) != len(data):
        parser.error("Unknown figure requested or duplicate figure metadata")
    if options.preview:
        options.preview.mkdir(parents=True, exist_ok=True)

    failed = []
    with sync_playwright() as playwright:
        scale = 1 if options.preview else 2
        if options.cdp_endpoint:
            browser = playwright.chromium.connect_over_cdp(options.cdp_endpoint)
            context, = browser.contexts
            page, = context.pages
            cdp = context.new_cdp_session(page)
        else:
            browser = playwright.chromium.launch(executable_path=options.browser, args=["--mute-audio"])
            page = browser.new_page(device_scale_factor=scale)
        body = '<body style="margin:0;line-height:0;background:#101e30">'
        page.set_content(body + "</body>")

        @cache
        def measure(text, size, weight):
            return page.evaluate(
                """([text, font]) => {
                    const canvas = document.createElement('canvas').getContext('2d');
                    canvas.font = font;
                    return Math.ceil(canvas.measureText(text).width);
                }""",
                [text, f"{weight} {size}px {FONT}"],
            )

        for name in options.figures or sorted(figures):
            try:
                item = figures[name]
                svg, width, height = diagram(item, measure)
                page.set_viewport_size({"width": width, "height": height})
                if options.cdp_endpoint:
                    cdp.send("Emulation.setDeviceMetricsOverride", {
                        "width": width, "height": height, "deviceScaleFactor": scale, "mobile": False,
                    })
                page.set_content(body + svg + "</body>")
                if problems := page.evaluate(CHECK_TEXT):
                    raise ValueError("; ".join(problems))
                if options.preview:
                    page.add_style_tag(content="svg { width: 840px; height: auto; display: block; }")
                if options.cdp_endpoint and not options.preview:
                    capture = cdp.send("Page.captureScreenshot", {
                        "format": "png", "fromSurface": True, "captureBeyondViewport": True,
                        "clip": {"x": 0, "y": 0, "width": width, "height": height, "scale": 1},
                    })
                    png = b64decode(capture["data"])
                else:
                    png = page.locator("svg").screenshot(animations="disabled")
                png_size = struct.unpack(">II", png[16:24])
                if options.preview and png_size[0] != 840:
                    raise ValueError(f"Expected an 840 px preview, got {png_size}")
                if not options.preview and png_size != (width * 2, height * 2):
                    raise ValueError(f"Expected a 2× export, got {png_size}")
                svg_path = ROOT / name
                png_path = ROOT / item.get("png", str(Path(name).with_suffix(".png").as_posix()))
                if options.check:
                    if svg_path.read_text(encoding="utf-8") != svg or png_path.read_bytes() != png:
                        raise ValueError("Generated files differ from the saved exports")
                elif options.preview:
                    stem = "-".join(name.removesuffix(".svg").split("/")[-3:])
                    (options.preview / (stem + ".png")).write_bytes(png)
                else:
                    svg_path.write_text(svg, encoding="utf-8", newline="\n")
                    png_path.write_bytes(png)
                print(f"{name}: {png_size[0]} x {png_size[1]} PNG, SVG text bounds passed", flush=True)
            except ValueError as error:
                failed.append(f"{name}: {error}")
        if not options.cdp_endpoint:
            browser.close()
    if failed:
        parser.exit(1, "\n".join(failed) + "\n")


if __name__ == "__main__":
    main()
