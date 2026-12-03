"""Plot the three-year pressure comparison from the study's saved annual series."""

import csv
from pathlib import Path
from statistics import mean, median

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.ticker import PercentFormatter


STUDY = Path(__file__).resolve().parents[1]
DATA = STUDY / "data" / "patagonia"
OUTPUT = STUDY / "figures" / "patagonia_pre_event"
INK, MUTED, GRID = "#182d37", "#536873", "#dae1e4"
TE_COLOR, CATCH_COLOR = "#007466", "#744b2c"


def read_table(name):
    with (DATA / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def score(value, reference):
    return 100 * mean((value > other) + 0.5 * (value == other) for other in reference)


def percentage(value):
    return f"{value:.1f}".removesuffix(".0") + "%"


def main():
    annual = {int(row["year"]): row for row in read_table("pressure.csv")}
    events = {int(row["start"]): row["stock_id"] for row in read_table("bands.csv")}
    labels = {
        "ARGHAKENARG": ("Northern Argentine hake", "Hake", (0, -17)),
        "SBWHITARGS": ("Southern blue whiting", "Blue whiting", (-20, 16)),
        "PAR": ("Falklands rock cod", "Rock cod", (21, 10)),
    }
    windows = {}
    for year in sorted(annual):
        prior_years = range(year - 3, year)
        if all(y in annual for y in prior_years):
            prior = [annual[y] for y in prior_years]
            windows[year] = (
                mean(float(r["ppr_te_npp_pct"]) for r in prior),
                mean(float(r["common_catch_t"]) / float(r["npp_tc"]) for r in prior),
            )
    reference = [pair for year, pair in windows.items() if year not in events]
    te_ref, catch_ref = zip(*reference)
    event_years = sorted(events)
    scores = [(score(windows[y][0], te_ref), score(windows[y][1], catch_ref)) for y in event_years]
    mean_scores = tuple(mean(values) for values in zip(*scores))

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
        "xtick.color": MUTED, "ytick.color": MUTED, "axes.labelcolor": MUTED,
        "svg.fonttype": "none", "axes.unicode_minus": False,
    })
    fig = plt.figure(figsize=(12.8, 6.55), facecolor="white")
    fig.text(.075, .920, "Patagonian Shelf pressure before stock declines",
             fontsize=23, weight="bold")
    fig.text(.075, .867, "Regional pressure in the three years preceding each of three selected stock episodes",
             fontsize=12, color=MUTED)

    left = fig.add_axes([.075, .292, .418, .405])
    right = fig.add_axes([.722, .292, .232, .405])
    fig.text(.075, .764, "A   Regional TE-based PPR/NPP", fontsize=14, weight="bold")
    fig.text(.536, .764, "B   Rank against 16 comparison windows", fontsize=14, weight="bold")

    for ax in (left, right):
        ax.spines[["top", "left", "right"]].set_visible(False)
        ax.spines["bottom"].set_color(GRID)
        ax.tick_params(length=0, pad=6)
        ax.set_axisbelow(True)

    left.grid(axis="y", color=GRID, linewidth=.65)
    years = list(windows)
    pressure = [windows[y][0] for y in years]
    left.plot(years, pressure, color="#84969e", lw=1.45, marker="o",
              markerfacecolor="white", markeredgewidth=1.2, markersize=4.4)
    left.axhline(median(te_ref), color=MUTED, linestyle=(0, (3, 3)), lw=1)
    left.text(2019.22, median(te_ref) + .09, "Comparison median",
              ha="right", va="bottom", fontsize=8.8, color=MUTED, backgroundcolor="white")
    for year in event_years:
        _, short_name, offset = labels[events[year]]
        value = windows[year][0]
        left.scatter(year, value, s=69, c=TE_COLOR, edgecolor="white", linewidth=1, zorder=4)
        left.annotate(short_name, (year, value), xytext=offset, textcoords="offset points",
                      ha="center", color=TE_COLOR, fontsize=9.4, weight="bold")
    left.set_xlim(2000.5, 2019.5)
    left.set_ylim(5.95, 11.49)
    left.set_xticks([2001, 2004, 2007, 2010, 2013, 2016, 2019])
    left.set_yticks(range(6, 12))
    left.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    left.set_xlabel("Reference year (pressure averaged over the prior three years)", labelpad=12, fontsize=9.6)

    legend_handles = [
        Line2D([], [], ls="", marker="s", ms=6.6, mfc="white", mec=CATCH_COLOR,
               mew=1.6, label="Catch/NPP"),
        Line2D([], [], ls="", marker="o", ms=7.5, color=TE_COLOR, label="TE-based PPR/NPP"),
    ]
    fig.legend(handles=legend_handles, loc="upper right", bbox_to_anchor=(.96, .744),
               ncol=2, frameon=False, handletextpad=.35, columnspacing=1.2, fontsize=9.2)
    right.set_xlim(-3, 103)
    right.set_ylim(-.58, 3.5)
    right.set_xticks([0, 25, 50, 75, 100])
    right.xaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    right.grid(axis="x", color=GRID, lw=.65)
    right.axvline(50, color="#83949d", ls=(0, (3, 3)), lw=1)
    right.set_yticks([])
    right.set_xlabel("Comparison windows with lower pressure", labelpad=12, fontsize=9.6)
    right.axhline(.52, color=GRID, lw=.9, xmin=0, xmax=1)
    row_labels = [f"{labels[events[y]][0]}  ·  {y}" for y in event_years] + ["Three-episode mean"]
    for y, label, (te, catch) in zip([3, 2, 1, 0], row_labels, [*scores, mean_scores]):
        weight = "bold" if y == 0 else "normal"
        right.text(-.035, y, label, transform=right.get_yaxis_transform(),
                   ha="right", va="center", fontsize=9.6, weight=weight)
        right.plot([catch, te], [y, y], color="#a5b4b8", linewidth=2.5, zorder=2)
        right.scatter(catch, y, s=52, marker="s", facecolor="white", edgecolor=CATCH_COLOR, lw=1.6, zorder=3)
        right.scatter(te, y, s=64, color=TE_COLOR, edgecolor="white", lw=.7, zorder=4)
        for x, color, align, pad in [(catch, CATCH_COLOR, "right", -7), (te, TE_COLOR, "left", 7)]:
            right.annotate(percentage(x), (x, y), xytext=(pad, 0), textcoords="offset points",
                           color=color, fontsize=9.5, va="center", ha=align, weight=weight)

    fig.add_artist(Line2D([.075, .954], [.185, .185], transform=fig.transFigure, lw=.8, color=GRID))
    fig.text(.075, .138, "Hake and blue whiting dates mark low spawning biomass. The rock cod date marks the survey peak before its decline.",
             fontsize=10)
    fig.text(.075, .096, "Comparison windows precede the 16 other reference years in 2001–2019 and can overlap. Both measures use the same catch taxa.",
             fontsize=9.2, color=MUTED)
    fig.text(.075, .061, "The provisional TE estimate applies a 2020 Falkland Shelf food web covering approximately 17% of the region.",
             fontsize=9.2, color=MUTED)
    fig.savefig(OUTPUT.with_suffix(".png"), dpi=210)
    fig.savefig(OUTPUT.with_suffix(".svg"))
    plt.close(fig)


if __name__ == "__main__":
    main()
