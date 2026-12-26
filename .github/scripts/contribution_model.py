"""Build GitHub's rotatable STL preview from the same bars as the profile SVG."""

import math
import struct
import xml.etree.ElementTree as ET
from pathlib import Path


def column(x, y, height):
    # The SVG uses 18-unit tiles on a 20-unit grid, ordered Sunday to Saturday.
    corners = [(x, y), (x + 18, y), (x + 18, y + 18), (x, y + 18)]
    bottom = [(a, b, 0) for a, b in corners]
    top = [(a, b, height) for a, b in corners]
    yield (0, 0, 1), top
    yield (0, 0, -1), bottom[::-1]
    for i, normal in enumerate([(0, -1, 0), (1, 0, 0), (0, 1, 0), (-1, 0, 0)]):
        j = (i + 1) % 4
        yield normal, (bottom[i], bottom[j], top[j], top[i])


def build_model(svg):
    # The left face holds each day's final height, including days with no activity.
    heights = [
        float(rect.attrib["height"])
        for rect in ET.parse(svg).iter("{http://www.w3.org/2000/svg}rect")
        if rect.get("class", "").startswith("cont-left-")
    ]
    if not 364 <= len(heights) <= 378 or any(
        not math.isfinite(h) or h <= 0 for h in heights
    ):
        raise ValueError("Expected a year of daily columns in the contribution SVG")

    # Binary STL stores a header, triangle count, and two triangles per square face.
    model = bytearray(struct.pack("<80sI", b"GitHub contribution calendar", len(heights) * 12))
    for day, height in enumerate(heights):
        week, weekday = divmod(day, 7)
        for normal, (a, b, c, d) in column(20 * week, -20 * weekday, height):
            model.extend(struct.pack("<12fH", *normal, *a, *b, *c, 0))
            model.extend(struct.pack("<12fH", *normal, *a, *c, *d, 0))
    return model


if __name__ == "__main__":
    folder = Path("profile-3d-contrib")
    model = build_model(folder / "profile-night-view.svg")
    (folder / "contributions.stl").write_bytes(model)
