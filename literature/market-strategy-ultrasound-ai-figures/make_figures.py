"""Figures and models of the market and strategy study, version 2 (2026-12-01).

Reads inputs.json (public data and stated assumptions only; no project data), writes the SVG
figures and model_outputs.json beside it, and prints the tables used in the notes.

Run:  python make_figures.py [--png-dir DIR]
      (--png-dir also writes PNG previews to DIR, outside the notes repo, for checking the layout)

Colours follow docs/writing.md (colour-blind-safe, viridis family). The pairs used together are
checked below for separation under simulated colour-vision deficiency (a Python port of the
check in the chart guidance: OKLab distance x 100, target >= 8 with deficiency, >= 15 without).
"""

import argparse
import json
import math
import random
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

HERE = Path(__file__).resolve().parent
INK = "#191919"
INK2 = "#5c5c5c"
GRID = "#e4e4e4"
GREY = "#b4b4b4"
GREY2 = "#c4c4c4"  # lighter grey for a fourth category beside green
BLUE = "#31688e"  # viridis, about 0.33
GREEN = "#35b779"  # viridis, about 0.70
PURPLE = "#440154"  # viridis, 0.0

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 9,
    "axes.edgecolor": INK2,
    "axes.labelcolor": INK,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "text.color": INK,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
    "svg.hashsalt": "market-strategy-v2",  # stable ids, so that unchanged figures give unchanged files
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
})


# ---------- colour check ----------------------------------------------------------------------

def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _rgb(hexcode):
    h = hexcode.lstrip("#")
    return [_lin(int(h[i:i + 2], 16)) for i in (0, 2, 4)]


def _oklab(rgb):
    r, g, b = rgb
    l_ = 0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b
    m_ = 0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b
    s_ = 0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b
    l_, m_, s_ = (max(v, 0.0) ** (1 / 3) for v in (l_, m_, s_))
    return (0.2104542553 * l_ + 0.7936177850 * m_ - 0.0040720468 * s_,
            1.9779984951 * l_ - 2.4285922050 * m_ + 0.4505937099 * s_,
            0.0259040371 * l_ + 0.7827717662 * m_ - 0.8086757660 * s_)


# Machado, Oliveira and Fernandes (2009) matrices, severity 1.0, applied in linear RGB.
_CVD = {
    "protan": [[0.152286, 1.052583, -0.204868], [0.114503, 0.786281, 0.099216], [-0.003882, -0.048116, 1.051998]],
    "deutan": [[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]],
    "tritan": [[1.255528, -0.076749, -0.178779], [-0.078411, 0.930809, 0.147602], [0.004733, 0.691367, 0.303900]],
}


def _delta(a, b, kind=None):
    ra, rb = _rgb(a), _rgb(b)
    if kind:
        m = _CVD[kind]
        ra = [min(max(sum(m[i][j] * ra[j] for j in range(3)), 0.0), 1.0) for i in range(3)]
        rb = [min(max(sum(m[i][j] * rb[j] for j in range(3)), 0.0), 1.0) for i in range(3)]
    la, lb = _oklab(ra), _oklab(rb)
    return 100 * math.sqrt(sum((x - y) ** 2 for x, y in zip(la, lb)))


def check_pairs(pairs):
    rows = []
    for a, b in pairs:
        normal = _delta(a, b)
        worst = min(_delta(a, b, k) for k in _CVD)
        rows.append((a, b, round(normal, 1), round(worst, 1)))
        assert normal >= 15 and worst >= 8, f"colour pair {a} {b} too close: {normal:.1f} / {worst:.1f}"
    return rows


# ---------- helpers ---------------------------------------------------------------------------

def titles(fig, title, sub=None):
    """Title at the left edge of the figure, with an optional second line in normal weight."""
    h = fig.get_size_inches()[1]
    fig.text(0.012, 1 - 0.09 / h, title, ha="left", va="top", fontsize=10.5, fontweight="bold", color=INK)
    if sub:
        fig.text(0.012, 1 - 0.33 / h, sub, ha="left", va="top", fontsize=8.6, color=INK2, parse_math=False)


def top_rect(fig, sub=True):
    """Fraction of the figure height left for the plot under the title lines."""
    h = fig.get_size_inches()[1]
    return 1 - (0.56 if sub else 0.36) / h


def save(fig, name, png_dir):
    fig.savefig(HERE / f"{name}.svg", format="svg", metadata={"Date": None})
    if png_dir:
        fig.savefig(Path(png_dir) / f"{name}.png", dpi=110)
    plt.close(fig)


def money(v):
    if v >= 1e6:
        return f"${v / 1e6:.1f}M"
    return f"${v / 1e3:.0f}k"


def quiet_axes(ax, grid_axis):
    getattr(ax, f"{grid_axis}axis").grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)


# ---------- figures ---------------------------------------------------------------------------

def fig_by_year(c, png_dir):
    years, sysv, swv = c["years"], c["systems"], c["software"]
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    x = range(len(years))
    ax.bar(x, sysv, width=0.62, color=BLUE, label="Ultrasound systems with AI functions")
    ax.bar(x, swv, width=0.62, bottom=sysv, color=GREEN, label="Ultrasound AI software", edgecolor="white", linewidth=1.2)
    for i, (a, b) in enumerate(zip(sysv, swv)):
        ax.text(i, a + b + 1.0, str(a + b), ha="center", va="bottom", fontsize=9, color=INK)
    ax.set_xticks(list(x), years)
    ax.set_ylabel("Clearances per year (count)")
    ax.set_xlabel("Decision year (* 2026 covers decisions to 29 June only)")
    ax.set_ylim(0, 60)
    quiet_axes(ax, "y")
    ax.legend(frameon=False, loc="upper left")
    titles(fig, "Ultrasound AI on the US regulator's list of AI-enabled devices",
           "Entries per decision year, n = 213 for 2018 to June 2026 (217 with earlier years)")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig)))
    save(fig, "fig1-ultrasound-ai-clearances-by-year", png_dir)


def fig_body_area(c, png_dir):
    rows = c["software_by_area"]
    names = [r[0] for r in rows][::-1]
    vals = [r[1] for r in rows][::-1]
    fig, ax = plt.subplots(figsize=(7.4, 3.9))
    colors = [GREY if v else PURPLE for v in vals]
    ax.barh(names, vals, height=0.6, color=colors)
    for i, v in enumerate(vals):
        if v:
            ax.text(v + 0.6, i, str(v), va="center", fontsize=9, color=INK)
        else:
            ax.plot([0.35], [i], marker="o", markersize=6, color=PURPLE)
            ax.text(1.4, i, "0  (no dedicated software on the list)", va="center", fontsize=9, color=INK, fontweight="bold")
    ax.set_xlabel("Clearances (count)")
    ax.xaxis.grid(True, color=GRID, linewidth=0.8)
    ax.set_axisbelow(True)
    ax.spines["bottom"].set_visible(False)
    ax.tick_params(axis="x", length=0)
    ax.tick_params(axis="y", length=0)
    ax.set_xlim(0, 52)
    titles(fig, "Body area of ultrasound AI software cleared in the United States",
           "Software on the regulator's list to June 2026, n = 76. One platform entry also scores abdominal views.")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig)))
    save(fig, "fig2-ultrasound-ai-software-by-body-area", png_dir)


def fig_review_days(c, png_dir):
    rows = c["review_days"][::-1]
    fig, ax = plt.subplots(figsize=(7.4, 3.7))
    for i, (name, n, p25, med, p75, p90) in enumerate(rows):
        ax.plot([p25, p75], [i, i], color=BLUE, linewidth=6, solid_capstyle="round")
        ax.plot([p75, p90], [i, i], color=GREY, linewidth=2, solid_capstyle="round")
        ax.plot([med], [i], marker="o", markersize=9, color="white", markeredgecolor=PURPLE, markeredgewidth=2)
        ax.text(p90 + 6, i, f"median {med} d (n = {n})", va="center", fontsize=8.5, color=INK)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_xlim(60, 380)
    ax.set_xlabel("Days from receipt to decision")
    quiet_axes(ax, "x")
    titles(fig, "How long a US clearance took, decisions of 2024 to 2026",
           "Thick bar: 25th to 75th percentile. Thin line: to the 90th percentile. Ring: median.")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig)))
    save(fig, "fig3-us-review-days", png_dir)


def _band(v, cuts):
    """Score 1..len(cuts)+1 from ascending cut points."""
    return 1 + sum(v >= c for c in cuts)


def country_model(cn):
    out = []
    for name, pop, spend, oop, diab, asr, masld, ai_pay, access, channel, data in cn["rows"]:
        pay = _band(spend, [150, 500, 2000, 5000])
        scale = _band(pop, [10, 50, 120, 400])
        s_masld = 3.0 if masld is None else 1 + _band(masld, [26, 31, 35])
        s_asr = 2.5 if asr is None else 1 + _band(asr, [8, 12, 20])
        s_diab = 1 + _band(diab, [8, 12, 18])
        need = round((s_masld + s_asr + s_diab) / 3, 2)
        f = {"pay": pay, "scale": scale, "need": need, "ai_payment": ai_pay, "access": access,
             "channel": channel, "data": data, "low_cost": 6 - pay}
        earn = sum(w * f[k] for k, w in cn["weights_earn"].items())
        learn = sum(w * f[k] for k, w in cn["weights_learn"].items())
        out.append({"name": name, **f, "earn": round(earn, 2), "learn": round(learn, 2),
                    "pop": pop, "spend": spend, "oop": oop, "diab": diab, "asr": asr, "masld": masld})
    return out


def rank_stability(rows, weights, draws=4000, seed=7):
    """Share of random weightings (each weight scaled by a factor in 0.5 to 1.5) with the country in the top 5."""
    rnd = random.Random(seed)
    top = {r["name"]: 0 for r in rows}
    for _ in range(draws):
        w = {k: v * rnd.uniform(0.5, 1.5) for k, v in weights.items()}
        tot = sum(w.values())
        sc = sorted(rows, key=lambda r: -sum(w[k] / tot * r[k] for k in w))
        for r in sc[:5]:
            top[r["name"]] += 1
    return {k: round(v / draws, 2) for k, v in top.items()}


def fig_countries(rows, png_dir):
    fig, ax = plt.subplots(figsize=(7.4, 6.0))
    # label offsets in points (dx, dy, horizontal alignment)
    off = {"Japan": (7, 5, "left"), "United States": (9, 5, "left"), "Singapore": (6, 5, "left"),
           "Australia": (-6, 7, "right"), "South Korea": (7, 6, "left"), "United Kingdom": (-7, -12, "right"),
           "United Arab Emirates": (7, -11, "left"), "Germany": (7, -11, "left"),
           "Thailand": (8, -3, "left"), "Mexico": (-6, 8, "right"), "Vietnam": (0, -17, "center"),
           "Brazil": (-9, -12, "right"), "Saudi Arabia": (7, 3, "left"), "China": (-16, -3, "right"),
           "Turkey": (8, -11, "left"), "Malaysia": (7, 5, "left"), "Philippines": (7, -11, "left"),
           "Indonesia": (-10, 8, "right"), "India": (-17, -3, "right"), "Egypt": (-11, -3, "right")}
    for r in rows:
        size = 30 + 14 * math.sqrt(r["pop"])
        ax.scatter(r["learn"], r["earn"], s=size, color=BLUE, alpha=0.85, edgecolor="white", linewidth=1.5, zorder=3)
        dx, dy, ha = off[r["name"]]
        ax.annotate(r["name"], (r["learn"], r["earn"]), xytext=(dx, dy), textcoords="offset points",
                    ha=ha, fontsize=8.5, color=INK, zorder=4)
    mx = sum(r["learn"] for r in rows) / len(rows)
    my = sum(r["earn"] for r in rows) / len(rows)
    ax.axvline(mx, color=GRID, linewidth=1.2, zorder=1)
    ax.axhline(my, color=GRID, linewidth=1.2, zorder=1)
    ax.set_xlabel("Learn score (need, size, lawful data access, low study cost), 1 to 5")
    ax.set_ylabel("Earn score (ability to pay, payment for AI, access, channel fit), 1 to 5")
    ax.set_xlim(1.95, 4.15)
    ax.set_ylim(2.05, 3.98)
    kw = dict(fontsize=8.5, color=INK2, style="italic", textcoords="offset points")
    ax.annotate("better to earn", (1.95, 3.98), xytext=(8, -8), ha="left", va="top", **kw)
    ax.annotate("better to learn", (4.15, 2.05), xytext=(-8, 8), ha="right", va="bottom", **kw)
    ax.annotate("both", (4.15, 3.98), xytext=(-8, -8), ha="right", va="top", **kw)
    titles(fig, "Where to earn and where to learn: 20 countries scored",
           "Circle area follows population. Lines mark the average of the 20. Mexico and Vietnam share one position.")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig)))
    save(fig, "fig4-countries-earn-and-learn", png_dir)


def revenue_model(rv):
    res = {}
    for ch, d in rv["channels"].items():
        res[ch] = {}
        for case in ("low", "base", "high"):
            env = dict(d[case])
            res[ch][case] = eval(d["formula"], {"__builtins__": {}}, env)  # formulas are in inputs.json, written by the author
    total = {case: sum(res[ch][case] for ch in res) for case in ("low", "base", "high")}
    # one-at-a-time swing of the base total when one input moves to its low or high value
    swings = []
    for ch, d in rv["channels"].items():
        for k in d["base"]:
            vals = []
            for case in ("low", "high"):
                env = dict(d["base"])
                env[k] = d[case][k]
                vals.append(total["base"] - res[ch]["base"] + eval(d["formula"], {"__builtins__": {}}, env))
            swings.append((ch, k, vals[0], vals[1]))
    swings.sort(key=lambda s: -(s[3] - s[2]))
    return res, total, swings


def fig_revenue(res, total, png_dir):
    names = list(res)[::-1]
    short = {n: n.split(" (")[0] for n in names}
    fig, ax = plt.subplots(figsize=(7.4, 3.3))
    for i, ch in enumerate(names):
        lo, ba, hi = res[ch]["low"], res[ch]["base"], res[ch]["high"]
        ax.plot([lo, hi], [i, i], color=BLUE, linewidth=6, solid_capstyle="round")
        ax.plot([ba], [i], marker="o", markersize=9, color="white", markeredgecolor=PURPLE, markeredgewidth=2)
        ax.text(hi * 1.3, i, f"base {money(ba)}", va="center", fontsize=8.5, color=INK)
    ax.set_xscale("log")
    ax.set_xlim(8e3, 6e7)
    ax.set_xticks([1e4, 1e5, 1e6, 1e7], ["$10k", "$100k", "$1M", "$10M"])
    ax.minorticks_off()
    ax.set_yticks(range(len(names)), [short[n] for n in names])
    ax.set_ylim(-0.6, len(names) - 0.4)
    ax.set_xlabel("Revenue per year in year 3 after the first contract (US$, log scale)")
    quiet_axes(ax, "x")
    titles(fig, "Revenue ranges by sales channel in year 3: every input is an assumption",
           f"Bar: low to high case. Ring: base case. Sum of base cases {money(total['base'])}, of low cases {money(total['low'])}.")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig)))
    save(fig, "fig5-revenue-ranges-by-channel", png_dir)


def fig_timeline(tl, png_dir):
    rows = tl["rows"][::-1]
    kinds = {"found": (GREY2, "Foundations"), "sell": (GREEN, "Products and sales"),
             "data": (PURPLE, "Data collection"), "reg": (BLUE, "Quality system and approvals")}
    fig, ax = plt.subplots(figsize=(7.4, 4.9))
    for i, (name, a, b, kind) in enumerate(rows):
        ax.plot([a + 0.25, b - 0.25], [i, i], color=kinds[kind][0], linewidth=8, solid_capstyle="round")
    for m, lab in ((9, "gate 1"), (18, "gate 2"), (36, "gate 3")):
        ax.axvline(m, color=INK2, linewidth=0.9, zorder=0)
        ax.text(m - 0.4, len(rows) - 0.35, lab, ha="right", va="bottom", fontsize=8, color=INK2)
    ax.set_yticks(range(len(rows)), [r[0] for r in rows])
    ax.set_xlim(0, 37)
    ax.set_ylim(-0.7, len(rows) + 0.3)
    ax.set_xticks(range(0, 37, 6))
    ax.set_xlabel("Months from start")
    quiet_axes(ax, "x")
    handles = [plt.Line2D([0], [0], color=c, linewidth=6, solid_capstyle="round", label=lab) for c, lab in kinds.values()]
    fig.legend(handles=handles, frameon=False, loc="lower center", ncol=4, fontsize=8.5, handlelength=1.6,
               columnspacing=1.4, bbox_to_anchor=(0.5, 0.005))
    titles(fig, "Plan for the medium investment level: work streams and decision gates",
           "Bars are planned durations (assumptions). Gates at months 9, 18 and 36 are the plan's decision points.")
    fig.tight_layout(rect=(0, 0.06, 1, top_rect(fig)))
    save(fig, "fig6-plan-timeline", png_dir)


def fig_approval_flow(png_dir):
    fig, ax = plt.subplots(figsize=(7.4, 4.3))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 56)
    ax.axis("off")
    pale, plain = "#eef3f7", "#f4f4f4"

    def box(x, y, w, h, title, lines, face):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.2,rounding_size=1.2", linewidth=1.1,
                                    edgecolor=INK2, facecolor=face))
        ax.text(x + w / 2, y + h - 2.4, title, ha="center", va="top", fontsize=8.3, fontweight="bold", color=INK)
        ax.text(x + w / 2, y + h - 7.6, "\n".join(lines), ha="center", va="top", fontsize=7.6, color=INK, linespacing=1.35)

    def arrow(x0, y0, x1, y1):
        ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=12, linewidth=1.3, color=INK2))

    box(0.5, 31, 21.5, 23, "1. In a maker's file", ["the device maker registers", "the function as part of", "its own machine, where", "it sells"], plain)
    box(26.5, 31, 21.5, 23, "2. Singapore", ["own registration,", "full route; official fees", "about S$4,500 to", "S$6,800"], pale)
    box(52.5, 31, 21.5, 23, "3. By reliance", ["Malaysia, Thailand and", "Australia accept the", "Singapore registration", "as evidence"], pale)
    box(78, 31, 21.5, 23, "4. United States", ["own 510(k) clearance;", "review about 4 months", "(median 119 days)"], pale)
    box(0.5, 2, 30, 21, "5. After the US clearance", ["Brazil, Vietnam (quick route),", "United Kingdom (planned from 2027)", "accept it as evidence"], pale)
    box(35, 2, 30, 21, "6. European Union", ["own certificate; about 20 months", "on average; AI Act duties for", "device AI from August 2028"], pale)
    box(69.5, 2, 30, 21, "Not opened by a 510(k)", ["Saudi Arabia's reliance route", "excludes clearances based on", "a predicate device"], plain)
    arrow(22.6, 42.5, 26.0, 42.5)
    arrow(48.6, 42.5, 52.0, 42.5)
    arrow(74.6, 42.5, 77.5, 42.5)
    arrow(82, 30.4, 26, 23.8)
    arrow(31.1, 12.5, 34.5, 12.5)
    titles(fig, "Order of approvals proposed in the study, and what each one opens")
    fig.tight_layout(rect=(0, 0, 1, top_rect(fig, sub=False)))
    save(fig, "fig7-approval-sequence", png_dir)


# ---------- main ------------------------------------------------------------------------------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--png-dir", default=None)
    args = ap.parse_args()
    inp = json.loads((HERE / "inputs.json").read_text())

    pairs = check_pairs([(BLUE, GREEN), (BLUE, GREY), (PURPLE, GREY), (BLUE, PURPLE), (GREEN, PURPLE),
                         (GREY2, GREEN), (GREY2, BLUE), (GREY2, PURPLE)])
    print("colour pairs (normal, worst with colour-vision deficiency):", pairs)

    fig_by_year(inp["census"], args.png_dir)
    fig_body_area(inp["census"], args.png_dir)
    fig_review_days(inp["census"], args.png_dir)

    rows = country_model(inp["countries"])
    earn_top = rank_stability(rows, inp["countries"]["weights_earn"])
    learn_top = rank_stability(rows, inp["countries"]["weights_learn"])
    fig_countries(rows, args.png_dir)

    res, total, swings = revenue_model(inp["revenue_year3"])
    fig_revenue(res, total, args.png_dir)
    fig_timeline(inp["plan_timeline"], args.png_dir)
    fig_approval_flow(args.png_dir)

    out = {"countries": rows, "earn_top5_share": earn_top, "learn_top5_share": learn_top,
           "revenue": res, "revenue_total": total,
           "revenue_swings": [{"channel": s[0], "input": s[1], "total_if_low": s[2], "total_if_high": s[3]} for s in swings]}
    (HERE / "model_outputs.json").write_text(json.dumps(out, indent=1))

    print("\n| Country | Need | Pay | Size | Who pays for AI | Access | Channel | Data | Earn | Learn | Top-5 earn | Top-5 learn |")
    print("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
    for r in sorted(rows, key=lambda r: -r["earn"]):
        print(f"| {r['name']} | {r['need']:.1f} | {r['pay']} | {r['scale']} | {r['ai_payment']} | {r['access']} | {r['channel']} | {r['data']} | "
              f"{r['earn']:.2f} | {r['learn']:.2f} | {earn_top[r['name']]:.0%} | {learn_top[r['name']]:.0%} |")
    print("\nrevenue by channel:")
    for ch in res:
        print(f"  {ch}: low {money(res[ch]['low'])}, base {money(res[ch]['base'])}, high {money(res[ch]['high'])}")
    print("  total:", {k: money(v) for k, v in total.items()})
    print("largest swings of the base total:")
    for s in swings[:6]:
        print(f"  {s[0]} / {s[1]}: {money(s[2])} to {money(s[3])}")


if __name__ == "__main__":
    main()
