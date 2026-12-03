"""Read the rendered SVG coordinates back against the data and export the plotted series."""
import csv
import json
import math
import re
import xml.etree.ElementTree as ET
from pathlib import Path

STUDY = Path(__file__).resolve().parents[1]
NS = {"s": "http://www.w3.org/2000/svg"}
VERTEX = re.compile(r"([ML])\s+([-\d.]+)\s+([-\d.]+)")
METHODS = {"ge": "#007e77", "te": "#67479d", "chain": "#b25a17", "sppr95": "#316e9d"}


def table(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def points(path):
    return [(op, float(x), float(y)) for op, x, y in VERTEX.findall(path.get("d"))]


def verify_region(key):
    folder = STUDY / "data" / key
    tree = ET.parse(STUDY / "figures" / f"{key}.svg")
    upper, lower = [tree.find(f".//s:g[@id='axes_{n}']", NS) for n in (1, 3)]
    pressure = table(folder / "pressure.csv")
    source = json.loads((folder / "pressure_sources.json").read_text(encoding="utf-8"))
    cpue = table(folder / "cpue.csv")
    bands = table(folder / "bands.csv")
    support = [r for r in table(folder / "taxon_support.csv") if r["common_support"] == "1"]
    labels = {t.text: float(t.get("x")) for t in lower.findall(".//s:text", NS) if t.text}
    dx = (labels["2020"] - labels["1998"]) / 22
    x_at = lambda year: labels["1998"] + (year - 1998) * dx

    def series_from_svg(axis, color, expected):
        paths = axis.findall("s:g/s:path", NS)
        line, = [p for p in paths if f"stroke: {color};" in p.get("style", "")]
        obs = points(line)
        assert len(obs) == len(expected)
        yticks = [g for g in axis.findall(".//s:g", NS) if g.get("id", "").startswith("ytick_")]
        levels = []
        for tick in yticks:
            label = tick.find(".//s:text", NS).text.rstrip("%").replace(",", "")
            grid = tick.find(".//s:path", NS)
            levels.append((float(label), points(grid)[0][2]))
        (v0, y0), (v1, y1) = levels[:2]
        prev = None
        for (op, x, y), (year, value) in zip(obs, expected):
            assert op == ("L" if prev == year - 1 else "M"), (key, color, year, op)
            assert abs(x - x_at(year)) < 1e-4 and abs(y - (y0 + (value - v0) * (y1 - y0) / (v1 - v0))) < .0001
            prev = year

    def check_bands(axis):
        rectangles = [points(p) for p in axis.findall("s:g/s:path", NS) if "opacity: 0.36" in p.get("style", "")]
        actual = sorted((min(v[1] for v in poly), max(v[1] for v in poly)) for poly in rectangles)
        expected = sorted((x_at(int(b["start"]) - .5), x_at(int(b["end"]) + .5)) for b in bands)
        assert len(actual) == len(expected) and all(abs(a-e)<1e-4 for p,q in zip(actual,expected) for a,e in zip(p,q))
    check_bands(upper)
    check_bands(lower)

    plotted = []
    def add(series, measurement, units, observations, src):
        data = dict(observations)
        for y in range(1998, 2021):
            plotted.append(dict(unit_id=source["unit"], year=y, panel=measurement, series=series,
                                units=units, value=data.get(y), source=f"data/{key}/{src}"))

    for k, color in METHODS.items():
        obs = []
        for row in pressure:
            year = int(row["year"])
            val = float(row[f"ppr_{k}_npp_pct"])
            tc = math.fsum(float(t[str(year)]) * float(t[f"weighted_sppr_{k}"]) for t in support) / 9
            assert math.isclose(tc, float(row[f"ppr_{k}_tc"]), rel_tol=1e-12)
            assert math.isclose(100 * tc / float(row["npp_tc"]), val, rel_tol=1e-12)
            obs.append((year, val))
        series_from_svg(upper, color, obs)
        add(source["methods"][k]["method"], "PPR/NPP", "%", obs, "pressure.csv")
    series_names = list(dict.fromkeys(r["series"] for r in cpue))
    colors = ["#192e39", "#446e8a"] if key == "north" else ["#192e39"]
    for series, color in zip(series_names, colors, strict=True):
        rows = [r for r in cpue if r["series"] == series and r["value"] and 1998 <= int(r["year"]) <= 2020]
        obs = [(int(r["year"]), float(r["value"])) for r in rows]
        series_from_svg(lower, color, obs)
        add(series, "CPUE", rows[0]["unit"], obs, "cpue.csv")
        if key == "california":
            assert all(math.isclose(float(r["value"]), float(r["landed_sardine_t"]) / float(r["reported_sets_all"])) for r in rows)
        elif key == "north":
            top_pixel, top_tick = (80, 70) if "2r" in series else (96, 140)
            assert all(float(r["value"]) == round((647 - float(r["y_pixel"])) * top_tick / (647 - top_pixel)) for r in rows)
        else:
            # Least-squares mapping of the assessment's five y-axis ticks (pixel to kg/hour).
            pixels, ticks = [181, 341, 500, 660, 820], [400, 300, 200, 100, 0]
            mean_y = sum(pixels) / len(pixels)
            slope = sum((p-mean_y) * (v-200) for p,v in zip(pixels, ticks)) / sum((p-mean_y)**2 for p in pixels)
            assert all(float(r["value"]) == round(200 + (float(r["marker_y_px"]) - mean_y) * slope) for r in rows)
    print(key, len(pressure) * 4, "pressure values,", sum(r["panel"] == "CPUE" and r["value"] is not None for r in plotted),
          "CPUE observations,", len(bands), "biomass bands verified in each panel")
    return plotted


if __name__ == "__main__":
    rows = [r for region in ("north", "california", "patagonia") for r in verify_region(region)]
    with (STUDY / "plotted_data.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0])
        writer.writeheader()
        writer.writerows(rows)

