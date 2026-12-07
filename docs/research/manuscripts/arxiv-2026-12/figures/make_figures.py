#!/usr/bin/env python3
"""
make_figures.py — regenerate Figures 1–3 of the routing-benchmark preprint.

Every plotted value is transcribed from a published table or from the
per-block counts already reported in the manuscript and its supplementary
materials.  Nothing here is a new analysis: the point estimates are the
manuscript's rates, and the intervals on Figure 2 are Wilson 95% confidence
intervals computed from the same published numerator/denominator pairs.

Output: fig1.pdf, fig2.pdf, fig3.pdf in this directory (vector, colour-free,
no surrounding border).

Requires matplotlib.  Run:

    python3 make_figures.py

Sources of every number (manuscript.md unless noted):
  Fig 2  E20 A 75/100, B 246/400, C 356/400         (Table S4; §3.2)
         E20b first 15/100, last 45/100               (Table S5; §3.4)
         R0-wording fixture B 56/85, fixture C 73/84,
                    product B 56/84, product C 84/84   (Table 4; §3.3)
  Fig 3  E20 C−B from C 83/87/84/90 − B 61/58/63/55 per 100   (§24; S6)
         E20b last−first from last 13/8/12/9 − first 2/3/6/4 per 25 (§24; S6)
         E20c filler−control from 32/31/27/30 − 18/19/27/30 per 50 (§24.1)
         E20c rival−control from 38/37/35/33 − 18/19/27/30 per 50 (§24.1)
"""

import math
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, Rectangle

HERE = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update(
    {
        "font.family": "serif",
        "font.size": 9,
        "axes.edgecolor": "black",
        "axes.linewidth": 0.8,
        "hatch.linewidth": 0.7,
        "pdf.fonttype": 42,  # embed as TrueType, arXiv-safe
        "savefig.edgecolor": "none",
        "savefig.facecolor": "white",
    }
)


def wilson(k, n, z=1.959963984540054):
    """Wilson score 95% interval for a binomial proportion."""
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1 + z * z / n
    centre = (p + z * z / (2 * n)) / denom
    half = (z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


# ---------------------------------------------------------------------------
# Figure 1 — design and estimand schematic (three panels)
# ---------------------------------------------------------------------------
def figure1():
    fig, axes = plt.subplots(1, 3, figsize=(11.0, 3.9))
    for ax in axes:
        ax.set_xlim(0, 1)
        ax.set_ylim(0, 1)
        ax.axis("off")

    # (a) the rendered menu line and the fields an author controls
    ax = axes[0]
    ax.set_title("(a) The rendered menu line", fontsize=9)
    y = 0.86
    ax.text(0.02, y, "shipping rendering", fontsize=8, style="italic", va="top")
    ax.add_patch(Rectangle((0.02, 0.66), 0.96, 0.12, fill=False, lw=0.8))
    ax.text(0.05, 0.72, '* "Name" mode (slug) - <whenToUse>', fontsize=8, va="center", family="monospace")
    ax.text(0.02, 0.56, "experimental rendering", fontsize=8, style="italic", va="top")
    ax.add_patch(Rectangle((0.02, 0.36), 0.96, 0.12, fill=False, lw=0.8))
    ax.text(0.05, 0.42, "- slug — Name — <whenToUse>", fontsize=8, va="center", family="monospace")

    ax.text(0.02, 0.20, "Three author-controlled fields:", fontsize=8, va="center")
    ax.text(
        0.02,
        0.06,
        "name · slug · whenToUse\n"
        "one clause of whenToUse is the arm:\n"
        "  B: \"…answer must cite evidence, not recall.\"\n"
        "  C: \"…answer must not merely describe the code.\"",
        fontsize=7.2,
        va="bottom",
        family="monospace",
    )

    # (b) allocation sequences
    ax = axes[1]
    ax.set_title("(b) Interleaved allocation", fontsize=9)
    ax.text(0.02, 0.90, "E20 — nine-call cycle (×100)", fontsize=8, va="top")
    seq = ["A", "B", "C", "B", "C", "B", "C", "B", "C"]
    for i, lab in enumerate(seq):
        x = 0.04 + i * 0.10
        ax.add_patch(Rectangle((x, 0.72), 0.085, 0.11, fill=False, lw=0.8))
        ax.text(x + 0.0425, 0.775, lab, ha="center", va="center", fontsize=7.5)
    ax.text(0.94, 0.775, "…", fontsize=9, va="center")
    ax.text(0.02, 0.60, "interleaved at the call; max concurrency one", fontsize=7, va="center", style="italic")

    ax.text(0.02, 0.46, "R0 — four-call rotation", fontsize=8, va="top")
    r0 = ["f", "p", "F", "P"]
    for i, lab in enumerate(r0):
        x = 0.04 + i * 0.13
        ax.add_patch(Rectangle((x, 0.28), 0.11, 0.11, fill=False, lw=0.8))
        ax.text(x + 0.055, 0.335, lab, ha="center", va="center", fontsize=7.5)
    ax.text(0.70, 0.335, "rotate every 4 calls", fontsize=7, va="center", style="italic")
    ax.text(
        0.02,
        0.14,
        "f/F: first entry, fixture/product form\np/P: last entry, fixture/product form",
        fontsize=6.8,
        va="top",
        family="monospace",
    )

    # (c) estimands and unit of analysis
    ax = axes[2]
    ax.set_title("(c) Estimands and unit", fontsize=9)
    ax.text(0.02, 0.92, "Unit of randomisation and analysis:", fontsize=7.6, va="top")
    ax.text(0.02, 0.83, "one API call (request–response pair)", fontsize=7.6, va="top", family="monospace")
    ax.add_patch(Rectangle((0.03, 0.55), 0.94, 0.22, fill=False, lw=0.8))
    ax.text(0.06, 0.72, r"$\tau = \Pr(Y=1 \mid M_C) - \Pr(Y=1 \mid M_B)$", fontsize=9, va="center")
    ax.text(
        0.06,
        0.60,
        "Y = 1 if the reply selects the target (selection\nconstruct); M_B, M_C length-matched variants",
        fontsize=7,
        va="center",
    )
    ax.text(0.02, 0.42, "Primary statistic:", fontsize=7.6, va="top")
    ax.text(
        0.02,
        0.14,
        "paired sign test within rotation cycle —\n"
        "each arm against its adjacent-in-time partner,\n"
        "so drift common to the run cancels.",
        fontsize=7.2,
        va="top",
    )

    fig.subplots_adjust(left=0.01, right=0.99, top=0.90, bottom=0.02, wspace=0.12)
    out = os.path.join(HERE, "fig1.pdf")
    fig.savefig(out, format="pdf")
    plt.close(fig)
    print("wrote", out)


# ---------------------------------------------------------------------------
# Figure 2 — commitment rate by arm and layout, Wilson 95% intervals
# ---------------------------------------------------------------------------
def figure2():
    # (label, k, n, layout)  layout: "exp" (experimental/fixture) or "ship" (shipping/product)
    data = [
        ("E20 A", 75, 100, "exp"),
        ("E20 B", 246, 400, "exp"),
        ("E20 C", 356, 400, "exp"),
        ("E20b first", 15, 100, "exp"),
        ("E20b last", 45, 100, "exp"),
        ("R0 fix B", 56, 85, "exp"),
        ("R0 fix C", 73, 84, "exp"),
        ("R0 prod B", 56, 84, "ship"),
        ("R0 prod C", 84, 84, "ship"),
    ]
    labels = [d[0] for d in data]
    rates = [d[1] / d[2] for d in data]
    cis = [wilson(d[1], d[2]) for d in data]
    # asymmetric error bars (lower, upper deviations); clamp float dust to zero
    yerr = [
        [max(0.0, rates[i] - cis[i][0]) for i in range(len(data))],
        [max(0.0, cis[i][1] - rates[i]) for i in range(len(data))],
    ]

    fig, ax = plt.subplots(figsize=(7.4, 3.6))
    x = list(range(len(data)))
    bars = ax.bar(x, rates, width=0.62, color="white", edgecolor="black", linewidth=0.8, zorder=2)
    for i, (lab, k, n, layout) in enumerate(data):
        if layout == "ship":
            bars[i].set_hatch("////")
            bars[i].set_facecolor("0.85")
    ax.errorbar(x, rates, yerr=yerr, fmt="none", ecolor="black", elinewidth=0.9, capsize=3, capthick=0.9, zorder=3)

    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=30, ha="right", fontsize=8)
    ax.set_ylabel("Commitment rate (declared target / calls)", fontsize=8)
    ax.set_ylim(0, 1.08)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(axis="y", linewidth=0.4, color="0.8", zorder=0)

    # texture legend (no colour)
    from matplotlib.patches import Patch

    handles = [
        Patch(facecolor="white", edgecolor="black", label="experimental / fixture layout"),
        Patch(facecolor="0.85", edgecolor="black", hatch="////", label="shipping / product layout"),
    ]
    ax.legend(handles=handles, frameon=False, fontsize=7.5, loc="upper left")

    fig.tight_layout()
    out = os.path.join(HERE, "fig2.pdf")
    fig.savefig(out, format="pdf")
    plt.close(fig)
    print("wrote", out)


# ---------------------------------------------------------------------------
# Figure 3 — per-block contrasts across the four quarters
# ---------------------------------------------------------------------------
def figure3():
    # each series: label, marker, values in points
    series = [
        ("E20 C − B", "o", [22, 29, 21, 35]),
        ("E20b last − first", "s", [44, 20, 24, 20]),
        ("E20c filler − control", "^", [28, 24, 0, 0]),
        ("E20c rival − control", "D", [40, 36, 16, 6]),
    ]
    fig, ax = plt.subplots(figsize=(6.6, 3.8))
    x = [1, 2, 3, 4]
    for label, marker, vals in series:
        ax.plot(x, vals, marker=marker, markersize=5, linewidth=1.1, color="black",
                markerfacecolor="white" if marker != "D" else "0.4", markeredgecolor="black", label=label)

    ax.axhline(0, color="black", linewidth=0.8)
    for y in (10, 20, -10, -20):
        ax.axhline(y, color="0.6", linewidth=0.5, linestyle=(0, (4, 3)))

    ax.set_xticks(x)
    ax.set_xticklabels(["Q1", "Q2", "Q3", "Q4"])
    ax.set_xlabel("Quarter (block of the run)", fontsize=8)
    ax.set_ylabel("Contrast, percentage points", fontsize=8)
    ax.set_xlim(0.6, 4.4)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(4.45, 10, "±10", fontsize=6.5, va="center", color="0.35")
    ax.text(4.45, 20, "±20", fontsize=6.5, va="center", color="0.35")
    ax.legend(frameon=False, fontsize=7.5, loc="lower left")

    fig.tight_layout()
    out = os.path.join(HERE, "fig3.pdf")
    fig.savefig(out, format="pdf")
    plt.close(fig)
    print("wrote", out)


if __name__ == "__main__":
    figure1()
    figure2()
    figure3()
