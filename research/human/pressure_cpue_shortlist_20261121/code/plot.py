"""Render the three pressure / CPUE figures from the adjacent audit tables."""
from __future__ import annotations

import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FuncFormatter, MaxNLocator

STUDY = Path(__file__).resolve().parents[1]
PAPER = "#fbfaf7"
INK = "#192e39"
MUTED = "#4c616a"
RULE = "#dce1df"
METHODS = [
    ("ge", "Proposed GE", "#007e77", "-"),
    ("te", "Proposed TE", "#67479d", (0, (6, 2.1))),
    ("chain", "Simple trophic chain", "#b25a17", "-"),
    ("sppr95", "SPPR 1995 (TE = 0.1)", "#316e9d", (0, (5.5, 1.8, 1.2, 1.8))),
]
# Each hue follows one stock across both panels. Rails keep simultaneous biomass windows distinct.
EVENT_COLORS = [("#ebd5ac", "#85572d"), ("#c9dbe2", "#496578"), ("#d8cfe3", "#685775")]
CPUE_COLORS = ["#192e39", "#446e8a"]
REGIONS = {
    "north": {
        "name": "North Sea", "unit": "LME 022",
        "model": "1991 North Sea food web · approximately 87% of LME area",
        "status": "GE and TE annual rows are ok · direct diagnostics WARN",
        "cpue": "Industrial sandeel fishery · two assessment areas, shown separately",
        "ylab": "t per 200-GT standard fishing day",
        "scope": "ICES 2025 assessments date the bands. Catch rates come from ICES HAWG 2020. Area 4 has no published points in 2006–11.",
        "detail": "Area 2r bands mark SSB below 10% of its prior peak. Area 4 marks SSB below the ICES biomass limit.",
        "band_info": {(2006, 2007): ("2r · 06–07", 0), (2009, 2010): ("2r · 09–10", 0),
                      (2016, 2017): ("2r · 16–17", 0), (2008, 2009): ("4 · 08–09", 1)},
    },
    "california": {
        "name": "California Current", "unit": "LME 003",
        "model": "2000–14 coastal food web · approximately 8–13% of LME area",
        "status": "GE and TE provisional · signed WARN retained · current diagnostics OK",
        "cpue": "Northern sardine · Washington non-treaty directed purse-seine fleet",
        "ylab": "Tonnes landed per attempted set",
        "scope": "Catch and set counts come from Washington and Pacific Council fleet reports. The dotted line marks the 2015 U.S. directed sardine closure.",
        "detail": "Mackerel uses fishing-year labels. Its band stops at the last fitted year. The sardine band also ends while biomass is low.",
        "band_info": {(2001, 2014): ("Chub mackerel · 2001–14", 0), (2009, 2015): ("Anchovy · 2009–15", 1),
                      (2014, 2019): ("Sardine · 2014–19", 2)},
    },
    "patagonia": {
        "name": "Patagonian Shelf", "unit": "LME 014",
        "model": "2020 Falkland Shelf food web · approximately 17% of LME area",
        "status": "GE and TE provisional · size/stage allocations and discard residual (WARN)",
        "cpue": "Falklands rock cod · standardized commercial finfish trawl catch rate",
        "ylab": "kg per fishing hour",
        "scope": "Falklands Fisheries Department trawl and survey series cover rock cod. The hake and blue whiting bands refer to separate stocks.",
        "detail": "Rock cod shading spans the 2011 survey peak to the 2020 trough. Comparable survey biomass is missing for 2012–14.",
        "band_info": {(2003, 2015): ("Northern Argentine hake · 2003–15", 0), (2007, 2013): ("S. blue whiting · 2007–13", 1),
                      (2011, 2020): ("Rock cod decline · 2011–20", 2)},
    },
}
XMIN, XMAX = 1997.5, 2020.5
YEARS = list(range(1998, 2021))


def read_csv(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def number(value):
    return float(value) if value not in (None, "") else np.nan


def rail_and_shading(ax, rail, bands, config):
    for b in bands:
        first, last = int(b["start"]), int(b["end"])
        label, lane = config["band_info"][first, last]
        fill, text_color = EVENT_COLORS[lane]
        ax.axvspan(first - .5, last + .5, color=fill, alpha=.36, lw=0, zorder=-3)
        rail.axvspan(first - .5, last + .5, color=fill, alpha=.36, lw=0, zorder=-3)
        # Each band receives a directly labelled edge so nested windows remain readable.
        nlanes = max(v[1] for v in config["band_info"].values()) + 1
        y = 1 - (lane + .5) / nlanes
        rail.plot([first - .45, last + .45], [y, y], color=text_color, alpha=.72, lw=1.15, solid_capstyle="butt")
        rail.text((first + last) / 2, y, label, color=text_color, fontsize=8.6,
                  fontweight="semibold", ha="center", va="center",
                  bbox=dict(facecolor=fill, edgecolor="none", pad=1.3))
    rail.set(xlim=(XMIN, XMAX), ylim=(0, 1))
    rail.set_axis_off()


def layout_axis(ax, show_years):
    ax.set_facecolor(PAPER)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#bfc9ca")
    ax.tick_params(length=0, pad=6, colors=MUTED, labelsize=10)
    ax.set_xlim(XMIN, XMAX)
    ax.set_xticks([1998, 2001, 2004, 2007, 2010, 2013, 2016, 2019, 2020])
    ax.tick_params(labelbottom=show_years)
    ax.set_axisbelow(True)
    ax.yaxis.grid(True, color=RULE, lw=.8)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=5, min_n_ticks=3, steps=[1, 2, 2.5, 4, 5, 10]))
    ax.set_ylim(bottom=0)


def plot(key):
    cfg = REGIONS[key]
    regional = STUDY / "data" / key
    pressure = read_csv(regional / "pressure.csv")
    bands = read_csv(regional / "bands.csv")
    cpue = read_csv(regional / "cpue.csv")
    assert set((int(b["start"]), int(b["end"])) for b in bands) == set(cfg["band_info"])
    assert len({b["unit"] for b in cpue if b["value"]}) == 1
    fig = plt.figure(figsize=(14.5, 8.65), facecolor=PAPER)
    left, right = .096, .97
    w = right - left
    top = fig.add_axes((left, .498, w, .219))
    top_rail = fig.add_axes((left, .717, w, .055))
    bottom = fig.add_axes((left, .163, w, .180))
    bottom_rail = fig.add_axes((left, .343, w, .055))
    fig.text(.075, .932, cfg["name"], fontsize=32, color=INK, fontweight="bold")
    fig.text(.076, .891, f"Fishing pressure and catch rates  |  {cfg['unit']}  ·  {cfg['model']}",
             fontsize=13, color=MUTED)
    source_years = [int(r["year"]) for r in pressure]
    handles = []
    for short, name, color, style in METHODS:
        values = [number(r[f"ppr_{short}_npp_pct"]) for r in pressure]
        handle, = top.plot(source_years, values, lw=2.65, color=color, linestyle=style, label=name)
        handles.append(handle)
    fig.legend(handles=handles, bbox_to_anchor=(.075, .872), loc="upper left", ncol=4,
               frameon=False, fontsize=11.5, labelcolor=INK, columnspacing=2, handlelength=3.2,
               borderaxespad=0)
    fig.text(left, .79, "PPR/NPP", fontsize=18, fontweight="bold", color=INK)
    fig.text(right, .794, cfg["status"], ha="right", fontsize=10.2, color=MUTED)
    top.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:g}%"))
    fig.text(left, .451, "Catch per unit effort (CPUE)", fontsize=18, fontweight="bold", color=INK)
    fig.text(left, .416, cfg["cpue"], fontsize=11.3, color=MUTED)
    for i, series in enumerate(dict.fromkeys(r["series"] for r in cpue)):
        rows = {int(r["year"]): number(r["value"]) for r in cpue if r["series"] == series}
        vals = [rows.get(y, np.nan) for y in YEARS]
        label = series
        if key == "north":
            label = "Area 2r" if "2" in series else "Area 4"
        bottom.plot(YEARS, vals, color=CPUE_COLORS[i], ms=4 if i == 0 else 4.5,
                    lw=2.25, linestyle="-" if i == 0 else (0, (3, 2)),
                    marker="o" if i == 0 else "s", label=label)
    if len({r["series"] for r in cpue}) > 1:
        bottom.legend(bbox_to_anchor=(1, 1.53), loc="upper right", ncol=2, edgecolor="none",
                      facecolor=PAPER, fontsize=10, labelcolor=INK, borderaxespad=0, handlelength=2.5)
    bottom.set_ylabel(cfg["ylab"], fontsize=10.5, color=INK, labelpad=8)
    bottom.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:,.0f}" if abs(v)>=100 else f"{v:g}"))
    for ax, rail, years_on in ((top, top_rail, False), (bottom, bottom_rail, True)):
        layout_axis(ax, years_on)
        rail_and_shading(ax, rail, bands, cfg)
        if key == "california":
            ax.axvline(2015, linestyle=(0, (1.3, 2.7)), color="#713a2d", lw=1.4, zorder=0)
    bottom.set_xlabel("Year", labelpad=4, fontsize=11, color=INK)
    fig.text(left, .070, cfg["scope"], fontsize=10, color=INK)
    fig.text(left, .045, cfg["detail"], fontsize=9.5, color=MUTED)
    c = [float(r["common_catch_pct"]) for r in pressure]
    common = f"{min(c):.1f}–{max(c):.1f}% of regional catch"
    fig.text(left, .020, f"All four methods cover {common} and use the same regional NPP. Annual PPR/NPP is available for 1998–2019.",
             fontsize=9.1, color=MUTED)
    figure_dir = STUDY / "figures"
    figure_dir.mkdir(exist_ok=True)
    fig.savefig(figure_dir / f"{key}.png", dpi=180, facecolor=PAPER)
    fig.savefig(figure_dir / f"{key}.svg", facecolor=PAPER)
    plt.close(fig)


if __name__ == "__main__":
    plt.rcParams.update({"font.family": "DejaVu Sans", "svg.fonttype": "none",
                         "axes.unicode_minus": True, "lines.dash_capstyle": "butt"})
    for region in REGIONS:
        plot(region)

