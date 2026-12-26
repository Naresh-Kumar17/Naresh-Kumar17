"""Draw both profile maps with Python 3.10+ and the route finder's roads.csv.

Usage: python .github/scripts/profile_maps.py ../Karachi-Smart-Route-Finder/data/karachi_osm/roads.csv
Source: https://github.com/Naresh-Kumar17/Karachi-Smart-Route-Finder/blob/main/data/OSM_ATTRIBUTION.md
Street data © OpenStreetMap contributors, ODbL 1.0, https://www.openstreetmap.org/copyright
"""

import csv
import heapq
import math
import sys
from collections import defaultdict
from pathlib import Path

START, END = "Tower", "Mazar-e-Quaid"
# 45.8154 m of Business Recorder Road. The adjacent segment has the same name.
CLOSURE = ("Junction 7825019017", "Junction 7825019022")
INK, PAPER, RED = "#1d211e", "#f6f2e6", "#d33716"
OUTPUT = Path(__file__).resolve().parents[2] / "assets"


def load_roads(path):
    roads = []
    graph = defaultdict(list)
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(line for line in f if not line.startswith("#"))
        for i, row in enumerate(reader):
            a, b = row["from"], row["to"]
            distance = float(row["distance_km"])
            graph[a].append((b, distance, i, True))
            if row["oneway"] == "no":
                graph[b].append((a, distance, i, False))
            roads.append((row["road_name"], row["type"], row["geometry"]))
    return roads, graph


def shortest(graph, closed=None):
    """Dijkstra on the directed network. Each step records the edge and its direction."""
    queue = [(0, START)]
    costs, prev = {START: 0}, {}
    while queue:
        km, u = heapq.heappop(queue)
        if km != costs[u]:
            continue
        if u == END:
            steps = []
            while u != START:
                u, edge = prev[u]
                steps.append(edge)
            return km, steps[::-1]
        for v, length, edge, forward in graph[u]:
            candidate = km + length
            if edge != closed and candidate < costs.get(v, math.inf):
                costs[v] = candidate
                prev[v] = u, (edge, forward)
                heapq.heappush(queue, (candidate, v))
    raise ValueError(f"No route from {START} to {END}")


def points(shape):
    # Local equirectangular projection at 100 units/km, north up.
    for pair in shape.split(";"):
        lat, lon = map(float, pair.split(":"))
        yield round(840 + (lon - 67.0183) * 10090), round(224 + (24.8641 - lat) * 11120)


def map_lines(roads):
    # Round at print resolution. Merge coincident segments and omit off-sheet streets.
    layers = defaultdict(dict)
    for _, kind, geometry in roads:
        line = list(points(geometry))
        x, y = line[0]
        if not (455 <= x <= 1225 and -25 <= y <= 445):
            continue
        for a, b in zip(line, line[1:]):
            if a != b:
                layers[kind][min(a, b), max(a, b)] = None

    result = []
    for kind, color, weight in (("street", "#aaa99d", 0.95), ("main", "#55564d", 1.9),
                                ("expressway", INK, 2.5)):
        segments = []
        for (x, y), (u, v) in layers[kind]:
            segments.append(f"M{x} {y}l{u-x} {v-y}")
        for j in range(0, len(segments), 500):
            coords = "".join(segments[j:j+500])
            result.append(f'    <path stroke="{color}" stroke-width="{weight}" d="{coords}"/>')
    return "\n".join(result)


def route_line(roads, steps):
    line = []
    for key, forward in steps:
        part = list(points(roads[key][2]))
        if not forward:
            part.reverse()
        if line and part[0] != line[-1]:
            raise ValueError(f"Disconnected route at {key}")
        for p in part:
            if not line or line[-1] != p:
                line.append(p)
    return "M" + " ".join(f"{x} {y}" for x, y in line)


def render(base, km, line, *, old_km=None, original=None, closure=None):
    if original:
        x, y = closure
        caption = f"""
    <text class="kicker wide" x="40" y="55">BUSINESS RECORDER RD.</text>
    <text class="kicker small" x="40" y="55">DETOUR</text>
    <path d="M40 77H440"/>
    <text class="serif" x="32" y="210" font-size="110" fill="{RED}">+{round((km-old_km)*1000)} m</text>
    <text x="40" y="266" font-size="34">One segment closed</text>
    <path d="M40 301H440"/>
    <path d="M40 338h69" stroke-width="5" stroke-dasharray="10 7"/>
    <text x="129" y="346" font-size="25"><tspan class="wide">Original · </tspan><tspan class="distance">{old_km:.2f} km</tspan></text>
    <path d="M40 382h69" stroke="{RED}" stroke-width="8"/>
    <text x="129" y="390" font-size="25"><tspan class="wide">Detour · </tspan><tspan class="distance">{km:.2f} km</tspan></text>"""
        overlay = f"""    <path d="{original}" stroke="{PAPER}" stroke-width="11"/>
    <path d="{original}" stroke="{INK}" stroke-width="5" stroke-dasharray="10 8"/>
    <g transform="translate({x} {y})">
      <circle r="18" fill="{PAPER}"/>
      <path d="M-9-9 9 9M9-9-9 9" stroke="{RED}" stroke-width="6"/>
    </g>"""
    else:
        caption = f"""
    <text class="kicker" x="40" y="53">DATA SCIENCE</text>
    <text class="kicker wide" x="440" y="53" text-anchor="end">KARACHI</text>
    <path d="M40 75H440"/>
    <g class="serif" font-size="134" letter-spacing="-6">
      <text x="30" y="193">Naresh</text>
      <text x="40" y="310" font-style="italic">Kumar</text>
    </g>
    <path d="M40 340H440"/>
    <path d="M44 378H116" stroke="{RED}" stroke-width="7"/>
    <circle cx="44" cy="378" r="7" fill="{RED}"/>
    <circle cx="116" cy="378" r="7" fill="{RED}"/>
    <text class="wide" x="140" y="386" font-size="24">Shortest route</text>
    <text class="distance" x="440" y="386" font-size="24" font-weight="bold" text-anchor="end">{km:.2f} km</text>"""
        overlay = ""
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1200 420" width="1200" height="420">
  <title>Naresh Kumar · Karachi · {START} to {END} · {km:.2f} km</title>
  <desc>Street data © OpenStreetMap contributors. https://www.openstreetmap.org/copyright</desc>
  <style>
    text {{ font-family: Arial, Helvetica, sans-serif; stroke: none }}
    .serif, .serif text {{ font-family: Georgia, 'Times New Roman', serif }}
    .kicker {{ font: bold 21px 'Courier New', monospace; letter-spacing: 2px }}
    .small {{ display:none }}
    @media (max-width: 540px) {{
      .wide {{ display:none }}
      .small {{ display:inline }}
      .kicker, .distance {{ font-size:38px }}
      .places text {{ font-size:41px; stroke:{PAPER}; stroke-width:14; paint-order:stroke }}
      .places rect {{ display:none }}
      .traveller {{ r:14 }}
    }}
    @media (prefers-reduced-motion: reduce) {{ .traveller {{ display:none }} }}
  </style>
  <defs><clipPath id="sheet"><rect x="480" width="720" height="420"/></clipPath></defs>
  <rect width="1200" height="420" fill="{PAPER}"/>
  <g fill="{INK}" stroke="{INK}" stroke-width="2">{caption}
    <path d="M480 0V420"/>
  </g>
  <g fill="none" stroke-linejoin="round" stroke-linecap="round" clip-path="url(#sheet)">
{base}
{overlay}
    <path stroke="{PAPER}" stroke-width="15" d="{line}"/>
    <path stroke="{RED}" stroke-width="8" d="{line}"/>
    <circle class="traveller" r="9" fill="{INK}" stroke="{PAPER}" stroke-width="3">
      <animateMotion dur="12s" repeatCount="indefinite" path="{line}"/>
    </circle>
  </g>
  <g fill="{PAPER}" stroke="{INK}" stroke-width="5">
    <circle cx="635" cy="379" r="11"/>
    <circle cx="1045" cy="70" r="11"/>
  </g>
  <g class="places" fill="{INK}" font-size="30" font-weight="bold" text-anchor="end">
    <rect x="502" y="355" width="107" height="43" fill="{PAPER}"/>
    <text x="599" y="387">Tower</text>
    <rect x="783" y="29" width="232" height="43" fill="{PAPER}"/>
    <text x="1005" y="61">Mazar-e-Quaid</text>
  </g>
  <g class="wide" transform="translate(1110 372)" fill="{INK}">
    <rect x="-65" y="-25" width="130" height="61" fill="{PAPER}"/>
    <text text-anchor="middle" y="1" font-size="22">1 km</text>
    <path d="M-50 10v10H50V10M0 10V20" stroke="{INK}" stroke-width="3" fill="none"/>
  </g>
</svg>
"""


def main():
    roads, graph = load_roads(sys.argv[1])
    km, steps = shortest(graph)
    a, b = CLOSURE
    closed, = [k for v, _, k, _ in graph[a] if v == b]
    alt_km, alt_steps = shortest(graph, closed)
    if not km < alt_km or closed not in {k for k, _ in steps}:
        raise ValueError("Check the road snapshot. The closure no longer affects the route.")
    print(f"{km:.6f} km to {alt_km:.6f} km (+{1000 * (alt_km - km):.2f} m)")
    base = map_lines(roads)
    original = route_line(roads, steps)
    detour = render(base, alt_km, route_line(roads, alt_steps), old_km=km, original=original,
                    closure=next(points(roads[closed][2])))
    for filename, svg in (("karachi.svg", render(base, km, original)), ("detour.svg", detour)):
        (OUTPUT / filename).write_text(svg, encoding="utf-8", newline="\n")
        print(filename, len(svg), "characters")


if __name__ == "__main__":
    main()
