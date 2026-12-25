#!/usr/bin/env python3
"""Build the static site (site/index.html, its figures, the rendered docs and the data copies) from data/*.csv.

The page has two halves that are deliberately kept apart:

- what people believe (the tracker proper: statements, surveys, markets, communities);
- what the world is doing (data/world_measures.csv), shown under the draft definition
  of "entering the singularity" in docs/singularity-entry-definition-draft-2026-10-07.md.

The definition was adopted on 2026-10-08 (amendment A19) with four legs, and its frozen
values live in docs/singularity-entry-thresholds.json. `score()` turns the readings into
the four gauges, the progress number (the smallest gauge) and the status. Leg B has no
ledger yet and is shown as not yet measurable.

Also renders the pages on how the site works (pages/*.md) to site/method/ with pandoc
(the working documents in docs/ stay in the repository and are no longer published), and copies the CSV data to site/data/, so the public page never links into the
private repository.

    .venv/bin/python scripts/site.py
"""

import csv
import html
import json
import math
import re
import shutil
import subprocess
import tomllib
from datetime import date, datetime, timedelta

from zoneinfo import ZoneInfo


def pacific_today():
    """Today in Pacific time, John's clock. A cloud workspace keeps universal time, so an evening
    run would otherwise be stamped a day ahead (John's ruling, 2026-10-18)."""
    return datetime.now(ZoneInfo("America/Los_Angeles")).date()
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.dates as mdates
import matplotlib.pyplot as plt

import chart_style as cs

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
SITE = ROOT / "site"
DOCS = ROOT / "docs"
DRAFT = "docs/singularity-entry-definition-draft-2026-10-07.md"
DEFINITION = "docs/singularity-entry-definition.md"
SITE_URL = "https://agizeitgeist.com"
THRESHOLDS = DOCS / "singularity-entry-thresholds.json"
AGI_LINE = DOCS / "agi-line-thresholds.json"
REPO = "https://github.com/jfredson/agi-zeitgeist"

# Same reference palette as charts.py (dataviz skill, categorical slots), fixed order.
BLUE, ORANGE, GREEN, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
INK, MUTED, GRID = "#1f2933", "#6b7785", "#e3e8ee"

plt.rcParams.update({
    "font.size": 10, "axes.edgecolor": GRID, "axes.labelcolor": INK, "xtick.color": MUTED,
    "ytick.color": MUTED, "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8,
    "axes.spines.top": False, "axes.spines.right": False, "figure.dpi": 160,
})


# A piece written jointly with others counts as a panel member's own words only when they are its lead
# (first-named) author (amendment A37, John 2026-11-20). Rows from a piece they did not lead carry the
# notes tag not_lead_author, and claims the field not_lead_author = true: they stay in the files and the
# downloads and are listed on the amendments page, but no figure, count or chart reads them.
def read(name, all_rows=False):
    with (DATA / name).open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if name == "statements.csv" and not all_rows:
        rows = [r for r in rows if "not_lead_author" not in {p.strip().split(":")[0].strip() for p in (r.get("notes") or "").split(";")}]
    return rows


def parse_date(s):
    parts = [int(p) for p in s.split("-")] + [1, 1]
    return date(parts[0], parts[1], parts[2])


def year_frac(d):
    return d.year + (d.timetuple().tm_yday - 1) / 365.25


def git_commit():
    try:
        return subprocess.check_output(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT, text=True).strip()
    except Exception:
        return "uncommitted"


# ----------------------------------------------------------------------------- leg A
def trailing_windows(frontier, value, to_days):
    """For each frontier point, a line fitted over the twelve months before it (three points or more).
    `value` is the number fitted against time; `to_days` turns the slope per year into days per doubling."""
    out = []
    for p in frontier:
        win = [q for q in frontier if 0 <= (p["date"] - q["date"]).days <= 365]
        if len(win) < 3:
            continue
        xs = [year_frac(q["date"]) for q in win]
        ys = [value(q) for q in win]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        sxx = sum((x - mx) ** 2 for x in xs)
        slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx if sxx else 0
        if slope > 0:
            out.append(dict(date=p["date"], days=to_days(slope), n=len(win), over16=any(q.get("over16") for q in win)))
    return out


def leg_a(world):
    """The pace part. METR's time-horizon readings and their trailing twelve-month doubling times, scored for
    windows ending on or before the join date; after it, Epoch AI's Capabilities Index put on METR's scale by the
    line frozen on 2026-12-20 (amendment A52). Returns METR's readings, the scored series, and the rest for the
    chart and tables: the index's systems, both full series, and METR's pooled-task figures (a check, never scored)."""
    la = json.loads(THRESHOLDS.read_text())["leg_a"]
    join = parse_date(la["join_window_end"])
    ppd, at1 = la["index_points_per_doubling"], la["index_at_one_minute"]
    rows = [r for r in world if r["aggregate_id"].startswith("metr-th11-") and r["unit"] == "minutes"]
    pts = []
    for r in rows:
        lo, hi = [float(x) for x in r["notes"].split("95% interval ")[1].split(" minutes")[0].split(" to ")]
        pts.append(dict(id=r["aggregate_id"], date=parse_date(r["date"]), value=float(r["value"]), lo=lo, hi=hi,
                        frontier="not the frontier" not in r["notes"],
                        over16=float(r["value"]) > 960,
                        name=r["measure"].split(", ", 1)[1].split(" (METR")[0], url=r["source_url"]))
    pts.sort(key=lambda p: p["date"])
    frontier = [p for p in pts if p["frontier"]]
    # Trailing 12-month doubling time on the frontier (definition section 2, leg A), at least three frontier
    # points in the window. Days per doubling.
    metr_series = [dict(w, source="METR") for w in trailing_windows(frontier, lambda q: math.log(q["value"]), lambda s: math.log(2) / s * 365.25)]

    # The index: each system's latest row (a revision row where there is one), then the best on the day it came out.
    latest = {}
    for r in world:
        if r["aggregate_id"].startswith("epoch-eci-"):
            model = r["notes"].split("System in the file: ", 1)[1].split(". ", 1)[0]
            filed = re.search(r"Epoch's file of (\d{4}-\d{2}-\d{2})", r["notes"]).group(1)
            if model not in latest or filed > latest[model]["filed"]:
                latest[model] = dict(id=r["aggregate_id"], name=model, date=parse_date(r["date"]), value=float(r["value"]),
                                     filed=filed, url=r["source_url"], minutes=2 ** ((float(r["value"]) - at1) / ppd))
    eci, best = [], float("-inf")
    for q in sorted(latest.values(), key=lambda q: (q["date"], -q["value"])):
        if q["value"] > best:
            best = q["value"]
            eci.append(q)
    eci_series = [dict(w, source="Epoch index") for w in trailing_windows(eci, lambda q: q["value"], lambda s: 365.25 * ppd / s)]

    series = ([w for w in metr_series if w["date"] <= join and not w["over16"]]
              + [w for w in eci_series if w["date"] > join])
    for w in metr_series + eci_series:
        w["scored"] = w in series

    check = [dict(id=r["aggregate_id"], date=parse_date(r["date"]), value=float(r["value"]), url=r["source_url"],
                  frontier="not the frontier" not in r["notes"], name=r["measure"].split(" pooled, ", 1)[1].split(" (METR")[0],
                  lo=float(r["notes"].split("95% interval ")[1].split(" to ")[0]),
                  hi=float(r["notes"].split("95% interval ")[1].split(" to ")[1].split(" minutes")[0]))
             for r in world if r["aggregate_id"].startswith("metr-th2-pooled-") and r["unit"] == "minutes"]
    check.sort(key=lambda c: c["date"])
    fit_row = next((r for r in world if r["aggregate_id"] == "metr-th2-pooled-doubling"), None)
    check_fit = None
    if fit_row:
        m = re.search(r"fitted over METR's frontier systems from (\S+) to (\S+?)\.", fit_row["notes"])
        lo, hi = re.search(r"95% interval ([\d.]+) to ([\d.]+)\)", fit_row["notes"]).groups()
        check_fit = dict(days=float(fit_row["value"]), lo=float(lo) * 30.44, hi=float(hi) * 30.44,
                         frm=parse_date(m.group(1)), to=parse_date(m.group(2)), url=fit_row["source_url"])
    extra = dict(eci=eci, metr_series=metr_series, eci_series=eci_series, check=check, check_fit=check_fit, join=join, ppd=ppd,
                 conversion_systems=la["conversion_systems"])

    t_star = la["doubling_time_threshold_days"]
    fig, (ax, ax2) = cs.figure(10, 8.8, nrows=2, gridspec_kw={"height_ratios": [3, 2.3], "hspace": 0.45})
    fig.subplots_adjust(left=0.1, right=0.97, top=0.89, bottom=0.07)
    blue, orange, green = cs.PALETTE[0], cs.PALETTE[1], cs.PALETTE[2]
    for p in pts:
        ax.plot([p["date"], p["date"]], [p["lo"], p["hi"]], color=blue, alpha=0.3, linewidth=1.5)
        ax.plot(p["date"], p["value"], "o", ms=6, color=blue if p["frontier"] else cs.SURFACE,
                markeredgecolor=blue, markeredgewidth=1.5)
    ax.plot([q["date"] for q in eci], [q["minutes"] for q in eci], color=orange, linewidth=1.5, alpha=0.6)
    ax.plot([q["date"] for q in eci], [q["minutes"] for q in eci], "s", ms=5, color=orange)
    for c in check:
        ax.plot(c["date"], c["value"], "D", ms=5, color=cs.SURFACE, markeredgecolor=green, markeredgewidth=1.3)
    ax.axhline(960, color=cs.INK_2, linestyle=":", linewidth=1)
    ax.text(pts[0]["date"], 960 * 1.25, "16 hours: METR's first set of tasks cannot measure reliably beyond this", color=cs.INK_2, fontsize=8)
    ax.set_yscale("log")
    ax.set_yticks([0.1, 1, 10, 60, 480, 2400, 9600])
    ax.set_yticklabels(["6 seconds", "1 minute", "10 minutes", "1 hour", "8 hours", "40 hours", "160 hours"])
    ax.minorticks_off()
    ax.grid(axis="x", visible=False)
    ax.grid(axis="y", color=cs.GRID, lw=0.8)
    ax.set_title("The longest programming job the best AI system gets right half the time", loc="left", fontsize=10, color=cs.INK)
    ax.plot([], [], "o", color=blue, label="METR's measurement, best system at the time (hollow: not the best)")
    ax.plot([], [], "s", color=orange, label="Epoch's index, best system at the time, put on METR's scale")
    ax.plot([], [], "D", color=cs.SURFACE, markeredgecolor=green, label="METR's harder pooled tasks (a check, not scored)")
    ax.legend(loc="lower right", frameon=False, fontsize=8.5, labelcolor=cs.INK)
    ax.annotate(eci[-1]["name"], (eci[-1]["date"], eci[-1]["minutes"]), textcoords="offset points", xytext=(-8, 4), ha="right", fontsize=8, color=cs.INK)
    ax.xaxis.set_major_locator(mdates.YearLocator())
    ax.xaxis.set_major_formatter(mdates.DateFormatter("%Y"))

    x0 = date(2023, 7, 1)
    shown_m = [w for w in metr_series if w["date"] >= x0]
    shown_e = [w for w in eci_series if w["date"] >= x0]
    ax2.plot([w["date"] for w in shown_m], [w["days"] for w in shown_m], color=blue, linewidth=1.3, alpha=0.5)
    ax2.plot([w["date"] for w in shown_e], [w["days"] for w in shown_e], color=orange, linewidth=1.3, alpha=0.5)
    for w in shown_m:
        ax2.plot(w["date"], w["days"], "o", ms=6, color=blue if w["scored"] else cs.SURFACE, markeredgecolor=blue, markeredgewidth=1.4, zorder=3)
    for w in shown_e:
        ax2.plot(w["date"], w["days"], "s", ms=5.5, color=orange if w["scored"] else cs.SURFACE, markeredgecolor=orange, markeredgewidth=1.4, zorder=3)
    if check_fit:
        ax2.plot([check_fit["frm"], check_fit["to"]], [check_fit["days"]] * 2, color=green, linewidth=2, alpha=0.8)
        ax2.text(check_fit["frm"], 72, f"METR's harder pooled tasks: {check_fit['days']:.0f} days over the whole stretch (a check, not scored)",
                 fontsize=8, color=green, va="top")
    ax2.axvline(join, color=cs.INK_2, lw=0.8)
    ax2.text(join, 252, "  after this, the index is scored", fontsize=8, color=cs.INK_2, va="top")
    ax2.axhline(t_star, color=cs.INK, linestyle="--", linewidth=1.2)
    ax2.text(x0, t_star + 6, f"it would count here: doubling every {t_star:.0f} days, and still getting quicker", fontsize=8.5, color=cs.INK)
    off = [w for w in shown_e + shown_m if w["days"] > 260]
    ax2.set_ylim(0, 260)
    ax2.set_xlim(x0, max(w["date"] for w in shown_e) + timedelta(days=30))
    if off:
        ax2.text(x0, 238, "  early 2024: two windows of the index sit above the chart", fontsize=7.5, color=cs.INK_2, va="top")
    ax2.set_ylabel("days to double", fontsize=9, color=cs.INK_2)
    ax2.grid(axis="x", visible=False)
    ax2.grid(axis="y", color=cs.GRID, lw=0.8)
    ax2.set_title("How many days the job length took to double, over the year before each point (filled: scored)", loc="left", fontsize=10, color=cs.INK)
    ax2.xaxis.set_major_locator(mdates.MonthLocator(bymonth=[1, 7]))
    ax2.xaxis.set_major_formatter(mdates.DateFormatter("%b %Y"))
    months = round(series[-1]["days"] / 30.44 * 2) / 2
    cs.titles(fig, f"AI's job length doubles about every {months:g} months, not yet every month", None,
              "Sources: METR; Epoch AI (CC BY 4.0), put on METR's scale by a line fixed on December 20th, 2026. agizeitgeist.com/data")
    fig.savefig(SITE / "leg-a-time-horizon.png", facecolor=cs.SURFACE)
    plt.close(fig)
    with (SITE / "leg-a-doubling-time.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["window_end", "source", "days_per_doubling", "frontier_points_in_window", "window_includes_reading_over_16h", "scored"])
        for s in sorted(metr_series + eci_series, key=lambda s: (s["date"], s["source"])):
            w.writerow([s["date"].isoformat(), s["source"], f"{s['days']:.1f}", s["n"], "yes" if s["over16"] else "no", "yes" if s["scored"] else "no"])
    return pts, series, extra


# ----------------------------------------------------------------------------- leg B
def leg_b(aggregates):
    """Stand-in for the forecast horizon: how fast the consensus arrival date is being pulled in."""
    ai = sorted([r for r in aggregates if r["aggregate_id"].startswith("aiimpacts-") and r["aggregate_id"].endswith("-hlmi50")],
                key=lambda r: r["date"])
    pts = []
    for r in ai:
        d = parse_date(r["date"])
        pts.append(dict(id=r["aggregate_id"], date=d, t=year_frac(d), m=float(r["value"]), url=r["source_url"],
                        n=(f"{int(r['n']):,} researchers asked" if r.get("n") else "")))
    for p in pts:
        p["remaining"] = p["m"] - p["t"]
    steps = []
    for a, b in zip(pts, pts[1:]):
        dt = b["t"] - a["t"]
        dd = b["remaining"] - a["remaining"]
        steps.append(dict(frm=a, to=b, years=dt, change=dd, pull_in=-dd / dt - 1))  # draft: v = -dD/dt - 1

    mb = [r for r in aggregates if r["aggregate_id"] == "mullerbostrom-2013-hlmi50"]
    mani = sorted([r for r in aggregates if r["aggregate_id"].startswith("manifold-agi2030-")], key=lambda r: r["date"])

    with (SITE / "leg-b-pull-in.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["from_survey", "to_survey", "calendar_years_between", "change_in_years_remaining", "excess_pull_in_per_year"])
        for s in steps:
            w.writerow([s["frm"]["id"], s["to"]["id"], f"{s['years']:.2f}", f"{s['change']:.1f}", f"{s['pull_in']:.1f}"])
    return pts, steps, mani


# ----------------------------------------------------------------------------- leg C
def leg_c(world):
    rows = sorted([r for r in world if r["unit"] == "percent"], key=lambda r: r["date"])
    pts = []
    for r in rows:
        bound = "upper bound" if "upper bound" in r["notes"] else "lower bound" if "lower bound" in r["notes"] else ""
        pts.append(dict(id=r["aggregate_id"], date=parse_date(r["date"]), value=float(r["value"]), measure=r["measure"],
                        url=r["source_url"], bound=bound, who=r["speaker_id"]))
    # Only the scored figure is drawn: Anthropic's share of its AI research its AI leads. Google's
    # code share and Anthropic's "collaborates" share measure other things and stay in the table.
    leads = [p for p in pts if p["id"].endswith("-rd-leads")]
    line = json.loads(THRESHOLDS.read_text())["leg_c"]["share_threshold"] * 100
    fig, ax = cs.figure(10, 3.8)
    fig.subplots_adjust(left=0.16, right=0.95, top=0.72, bottom=0.2)
    green = cs.PALETTE[2]
    for i, p in enumerate(leads):
        y = len(leads) - 1 - i
        ax.barh(y, p["value"], color=green, height=0.5)
        shown = "under 1%" if p["bound"] == "upper bound" else f"{int(p['value'])}%"
        ax.text(p["value"] + 1.2, y, shown, va="center", fontsize=11, fontweight="bold", color=green)
        ax.text(-2, y, p["date"].strftime("%B %Y"), ha="right", va="center", fontsize=10, color=cs.INK)
    ax.axvline(line, color=cs.INK, linestyle="--", linewidth=1.2)
    ax.text(line + 1, len(leads) - 0.45, f"it would count at {line:.0f}%", fontsize=9, color=cs.INK)
    ax.set_xlim(0, 100)
    ax.set_ylim(-0.6, len(leads) - 0.3)
    ax.set_yticks([])
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_xticklabels(["0%", "25%", "50%", "75%", "100%"])
    ax.grid(axis="x", color=cs.GRID, lw=0.8)
    ax.set_axisbelow(True)
    cs.titles(fig, "Anthropic says its AI went from leading under 1% of its research to 26% in six months",
              "Share of Anthropic's AI research work led by its own AI, by the company's own count.",
              "Source: Anthropic's own statements, judged by its AI itself; nobody outside the company can check them. agizeitgeist.com/data")
    fig.savefig(SITE / "leg-c-self-reports.png", facecolor=cs.SURFACE)
    plt.close(fig)
    return pts


# ----------------------------------------------------------------------------- leg D
def leg_d(world):
    """World output growth and its doubling time, one reading a year (World Bank)."""
    rows = sorted([r for r in world if r["unit"] == "percent_growth"], key=lambda r: r["date"])
    pts = []
    for r in rows:
        g = float(r["value"])
        pts.append(dict(id=r["aggregate_id"], year=int(r["date"]), growth=g, url=r["source_url"],
                        doubling=(math.log(2) / math.log(1 + g / 100)) if g > 0 else None))
    fig, ax = cs.figure(10, 4.6)
    fig.subplots_adjust(left=0.07, right=0.97, top=0.8, bottom=0.12)
    ax.bar([p["year"] for p in pts], [p["growth"] for p in pts], color=cs.PALETTE[2], width=0.8)
    ax.axhline(30, color=cs.INK, linestyle="--", linewidth=1.2)
    ax.text(pts[0]["year"], 31, "it would count here: 30% in a year", fontsize=9, color=cs.INK)
    ax.axhline(0, color=cs.INK_2, linewidth=0.8)
    ax.set_ylim(-5, 35)
    ax.set_yticks([0, 10, 20, 30])
    ax.set_yticklabels(["0%", "10%", "20%", "30%"])
    ax.grid(axis="x", visible=False)
    ax.grid(axis="y", color=cs.GRID, lw=0.8)
    ax.set_axisbelow(True)
    cs.titles(fig, "The world's economy grows about 3% a year; it would count at 30%",
              f"Growth of everything the world produces, after prices, each year from {pts[0]['year']} to {pts[-1]['year']}.",
              "Source: the World Bank. agizeitgeist.com/data")
    fig.savefig(SITE / "leg-d-world-growth.png", facecolor=cs.SURFACE)
    plt.close(fig)
    with (SITE / "leg-d-world-growth.csv").open("w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["year", "growth_percent", "doubling_time_years"])
        for q in pts:
            w.writerow([q["year"], f"{q['growth']:.2f}", f"{q['doubling']:.1f}" if q["doubling"] else ""])
    return pts


def leg_d_context(world):
    """Counts of machines doing paid physical work: shown beside leg D, never scored (amendment A33)."""
    kinds = {"outside": "counted by someone other than the maker", "customer": "the customer's own figure",
             "maker": "the maker's own figure"}
    rows = sorted([r for r in world if r["unit"] == "robots"], key=lambda r: r["date"], reverse=True)
    return [dict(id=r["aggregate_id"], date=r["date"], measure=r["measure"], value=float(r["value"]), url=r["source_url"],
                 kind=kinds[r["notes"].split(".", 1)[0].removeprefix("kind: ")]) for r in rows]


# ----------------------------------------------------------------------------- scoring
def clip(x):
    return max(0.0, min(1.0, x))


def score(th, a_series, c_pts, d_pts):
    """The four gauges, the progress number and the status, from the frozen thresholds."""
    out = {"adopted": th["adopted"], "reference_year": th["reference_year"], "persistence": th["persistence_quarters"]}

    # Leg A: last trailing window without a reading past 16 hours; falling over the last two windows.
    la = th["leg_a"]
    clean = [s for s in a_series if not s["over16"]]
    if clean:
        cur = clean[-1]
        t_star, t_ref = la["doubling_time_threshold_days"], la["reference_doubling_time_days"]
        g = clip((t_ref - cur["days"]) / (t_ref - t_star))
        falling = len(clean) >= 3 and clean[-1]["days"] < clean[-2]["days"] < clean[-3]["days"]
        out["A"] = dict(gauge=g, reading=cur["days"], date=cur["date"], t_star=t_star, t_ref=t_ref,
                        at_threshold=(cur["days"] <= t_star and falling), falling=falling, measurable=True)
    else:
        out["A"] = dict(gauge=None, measurable=False)

    # Leg B: no ledger yet.
    out["B"] = dict(gauge=None, measurable=False, note=th["leg_b"]["status"], threshold=th["leg_b"]["horizon_threshold_years"])

    # Leg C: latest Anthropic "leads" share.
    leads = sorted([p for p in c_pts if p["id"].endswith("-rd-leads")], key=lambda p: p["date"])
    lc = th["leg_c"]
    if leads:
        f = leads[-1]["value"] / 100
        out["C"] = dict(gauge=clip(f / lc["share_threshold"]), reading=f, date=leads[-1]["date"], row=leads[-1],
                        threshold=lc["share_threshold"], at_threshold=f >= lc["share_threshold"], measurable=True)
    else:
        out["C"] = dict(gauge=None, measurable=False)

    # Leg D: latest annual world growth against the 30% line; reference is the 1961-to-2019 mean.
    ld = th["leg_d"]
    ref_years = [p for p in d_pts if p["year"] <= th["reference_year"]]
    g_ref = sum(p["growth"] for p in ref_years) / len(ref_years)
    t_ref = math.log(2) / math.log(1 + g_ref / 100)
    g_star = ld["growth_threshold_percent_per_year"]
    t_star = math.log(2) / math.log(1 + g_star / 100)
    cur = d_pts[-1]
    t_cur = cur["doubling"] if cur["doubling"] else float("inf")
    out["D"] = dict(gauge=clip((t_ref - t_cur) / (t_ref - t_star)), reading=cur["growth"], year=cur["year"],
                    doubling=cur["doubling"], g_ref=g_ref, t_ref=t_ref, g_star=g_star, t_star=t_star,
                    at_threshold=cur["growth"] >= g_star, measurable=True)

    measured = {k: v["gauge"] for k, v in out.items() if k in "ABCD" and v.get("measurable")}
    unmeasured = [k for k in "ABCD" if not out[k].get("measurable")]
    out["progress"] = min(measured.values())
    out["progress_is_upper_bound"] = bool(unmeasured)
    out["bottleneck"] = min(measured, key=measured.get)
    out["unmeasured"] = unmeasured
    # The headline (ruled 2026-10-17, docs/headline-proposal-2026-10-17.md): how many of the four
    # parts are past one half, with each part's share as the words. It reports the gauges; it
    # does not combine them, so section 4's P(t) above stays the one progress number.
    names = {"A": "pace", "B": "forecasts", "C": "AI doing the research", "D": "economy"}
    out["parts_past_half"] = sum(1 for g in measured.values() if g > 0.5)
    shares = ", ".join(f"{names[k]} {round(measured[k] * 100)}%" if k in measured else f"{names[k]} unmeasured" for k in "ABCD")
    out["shares_text"] = shares
    # Revised the same evening (amendment A25): the headline is the average share of the way
    # across the measured parts, with the slowest part named. It is a reading aid printed
    # beside P(t), never the status, and never the test's own progress number.
    out["average_share"] = sum(measured.values()) / len(measured)
    out["headline"] = f'{round(out["average_share"] * 100)}%'
    slow = out["bottleneck"]
    out["headline_label"] = (f'of the way, averaged over the {len(measured)} parts that can be measured'
                             f'{" (" + ", ".join(names[k] for k in unmeasured) + " unmeasured)" if unmeasured else ""}; '
                             f'all four must cross, and the slowest, the {names[slow]}, is at {round(measured[slow] * 100)}%')
    if unmeasured:
        out["status"] = "not entered"
    elif all(out[k]["at_threshold"] for k in "ABCD"):
        out["status"] = "mark crossed, under persistence test"
    elif all(out[k]["gauge"] > 0.5 for k in "ABCD"):
        out["status"] = "approaching"
    else:
        out["status"] = "not entered"
    return out


def years_to_line(a_series, c_pts, d_pts, sc, a_all=None):
    """Years to each leg's line if its recent trend continued (amendment A25): per-leg
    sentences with their range for the panels, and the crossing years for the headline's
    on-current-trends sentence. The method is written in docs/amendments.md under A25."""
    out = {}
    cross = {}  # leg -> (earliest year, latest year) or None when the trend does not reach the line
    clean = [w for w in a_series if not w["over16"]]
    if len(clean) >= 4:
        t_star = sc["A"]["t_star"]
        xs = [(w["date"] - clean[0]["date"]).days / 365.25 for w in clean]
        ys = [math.log(w["days"]) for w in clean]
        n = len(xs); mx = sum(xs) / n; my = sum(ys) / n
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        cur = clean[-1]["days"]
        fast = math.log(cur / t_star, 2)  # years if the doubling time halved every year
        y0 = clean[-1]["date"].year + clean[-1]["date"].timetuple().tm_yday / 365.25
        # The latest year, said from the windows rather than written in (it read "has not fallen at all" until the
        # switch of 2026-12-20, amendment A52, which made it untrue).
        # Compared within one source, so METR's figure is never set against the index's (review of 2026-12-20).
        same = [w for w in (a_all or clean) if w.get("source") == clean[-1].get("source") and not w["over16"]]
        year_ago = [w for w in same if (clean[-1]["date"] - w["date"]).days >= 365]
        if year_ago and year_ago[-1]["days"] > cur * 1.02:
            latest_year = f"over the latest year it went from {year_ago[-1]['days']:.0f} days to {cur:.0f}"
        elif year_ago:
            latest_year = f"over the latest year it has not fallen ({year_ago[-1]['days']:.0f} days then, {cur:.0f} now)"
        else:
            latest_year = "the latest year has too few windows to compare"
        if b < 0:
            slow = (math.log(t_star) - math.log(cur)) / b
            cross["A"] = (round(y0 + fast), round(y0 + slow))
            out["A"] = (f"Extending the trend gives a range, not a date: over all the twelve-month windows since {clean[0]['date'].year} the "
                        f"doubling time has fallen about {abs(100 * (math.exp(b) - 1)):.0f} percent a year, which would reach {t_star:.0f} days in "
                        f"about {slow:.0f} years; if it halved every year or two, as it did between 2024 and 2025, {fast:.0f} to {2 * fast:.0f} years; "
                        f"and {latest_year}.")
        else:
            cross["A"] = (round(y0 + fast), None)
            out["A"] = (f"Extending the trend gives no date: the doubling time has not fallen over the windows since {clean[0]['date'].year}. "
                        f"If it halved every year or two, as it did between 2024 and 2025, the line would be {fast:.0f} to {2 * fast:.0f} years away.")
    leads = sorted([p for p in c_pts if p["id"].endswith("-rd-leads")], key=lambda p: p["date"])
    if len(leads) >= 2 and leads[-1]["value"] > leads[-2]["value"] > 0:
        f0, f1 = leads[-2]["value"] / 100, leads[-1]["value"] / 100
        dt = (leads[-1]["date"] - leads[-2]["date"]).days / 365.25
        thr = sc["C"]["threshold"]
        if f1 < thr:
            lin = (thr - f1) / ((f1 - f0) / dt)
            exp_ = math.log(thr / f1) / (math.log(f1 / f0) / dt)
            yc = leads[-1]["date"].year + leads[-1]["date"].timetuple().tm_yday / 365.25
            cross["C"] = (round(yc + max(exp_, 1 / 12)), round(yc + lin))
            out["C"] = (f"At the pace of its first {dt * 12:.0f} months ({leads[-2]['value']:.0f}% to {leads[-1]['value']:.0f}%), the share would reach half in "
                        f"about {lin * 12:.0f} months if it rose steadily, and in about {max(exp_ * 12, 1):.0f} {'month' if max(exp_ * 12, 1) < 1.5 else 'months'} if it kept multiplying; two readings are a thin "
                        f"basis for either.")
    recent = [q for q in d_pts if int(q["year"]) >= 2010]
    if len(recent) >= 5:
        xs = [int(q["year"]) for q in recent]; gs = [q["growth"] for q in recent]
        n = len(xs); mx = sum(xs) / n; mg = sum(gs) / n
        b = sum((x - mx) * (g - mg) for x, g in zip(xs, gs)) / sum((x - mx) ** 2 for x in xs)
        if b <= 0 or (sc["D"]["g_star"] - gs[-1]) / b > 100:
            cross["D"] = None
            out["D"] = (f"Extending the trend gives no date: since 2010 growth has been flat to falling ({b:+.2f} points a year), "
                        f"and the line is {sc['D']['g_star'] / max(q['growth'] for q in d_pts):.0f} times the best year on record.")
        else:
            cross["D"] = (int(xs[-1] + (sc["D"]["g_star"] - gs[-1]) / b),) * 2
            out["D"] = f"At the trend since 2010 ({b:+.2f} points a year) the line would be about {(sc['D']['g_star'] - gs[-1]) / b:.0f} years away."
    if sc["C"].get("measurable") and sc["C"]["at_threshold"]:
        cross["C"] = ("crossed", "crossed")
    out["_cross"] = cross
    out["_sentence"] = crossing_sentence(cross, sc)
    return out


def crossing_sentence(cross, sc):
    """One sentence: on current trends, when each part crosses its line, and whether the test is met."""
    names = {"A": "the pace", "B": "forecasts", "C": "the AI-research share", "D": "the economy"}
    def span(v):
        if v is None:
            return "does not cross its line"
        lo, hi = v
        if lo == "crossed":
            return "has crossed"
        if hi is None:
            return f"does not cross on the fitted trend, though it would by {lo} if its 2024-to-2025 halving resumed"
        return f"crosses in {lo}" if lo == hi else f"crosses between {lo} and {hi}"
    parts, misses = [], []
    for k in "ACD":
        if not sc[k].get("measurable") or k not in cross:
            continue
        v = cross[k]
        if v is None or (v[1] is None):
            misses.append(k)
    order = misses + [k for k in "ACD" if k in cross and k not in misses]
    parts = [f"{names[k]} {span(cross[k])}" for k in order]
    unmeasured = [names[k] for k in "ABCD" if not sc[k].get("measurable")]
    head = ("On current trends the test is not met: " if misses else "On current trends every measured part crosses: ")
    tail = "; ".join(parts)
    if misses:
        tail = tail.replace("; ", ", so the test is not met on current trends; ", 1) if len(parts) > 1 else tail
        head = "On current trends "
    if unmeasured:
        tail += f"; {' and '.join(unmeasured)} unmeasured"
    if not misses:
        latest = max(v[1] for k, v in cross.items() if v and v[1] not in (None, "crossed"))
        head = f"On current trends every measured part has crossed by {latest}: "
    return head + tail + "."


def load_thresholds():
    return json.loads(THRESHOLDS.read_text())


# ----------------------------------------------------------------------------- shell
# Writing rule (John, 2026-10-08; design standard section 1a): the public pages use none of the
# project's internal language and build every idea from scratch, assuming only what a five-year-old
# knows plus what the page has already said. The working documents are published as written, each
# with a preface saying what it is; the plain account lives on the home page.
# The page shell follows the Sentient Horizons design standard (sentient-horizons/design/README.md):
# the icon set (favicon.svg is the source; the PNGs, the .ico and site.webmanifest are rendered from it by the
# family's icons script, sentient-horizons/site/scripts/icons.mjs, pointed at site/), the skeleton site/shell.css
# (copied unchanged from the standard, version in its header) and this
# site's skin site/skin.css ("Gazette", ruled by John 2026-10-17: newsprint, ink, one red for the mark
# and for links, a blue-grey for the gauge bars; light by default), the top bar with two tiers and the
# theme toggle, the skin's backdrop (a broadsheet's column rules) on the home page only, and the five-line
# footer ending "A Sentient Horizons project." (linking to the family's Projects page, John 2026-10-17) with the attribution line "© year John Andrew Fredrickson. provenance. licence."
# (No "with Claude" in the line: John, 2026-10-08. Who did the sorting is said in the method section instead.)
# Bump when the icon set changes, so browsers that keep their own copy of the icon (Safari above
# all) fetch the new one (2026-10-23, family-wide on John's word). The same tag is in site/site.webmanifest.
ICON_VERSION = "2"
SITE_NAME = "AGI Zeitgeist"
SITE_TITLE = "AGI Zeitgeist Tracker"
# The question the headline number answers (John, 2026-10-18); "Are we in the singularity?" sits
# directly above its own answer, the verdict.
HEADLINE_QUESTION = "How far along the way are we?"
TAGLINE = ("A dated record of what people expect from artificial general intelligence, with every quote linked to its source, "
           "and a test of whether the singularity has begun.")
# Labels ruled by John, 2026-10-08.
# Short handles (tracker pattern rule 4.7, ruled for this site by John on 2026-10-18): one word per page, so the
# bar holds one row on laptop and tablet widths; the full names stay as the sections' own headings.
# Simplified on 2026-10-21 (tracker pattern rule 4.21, ruled by John that day): five pages a reader would come
# for, then Family beside the theme switch. Definitions and Changelog left the bar for the footer, where they
# were already linked. Later the same day John started the About page for this site too, as on the other
# trackers: who is asking and why, the method moved from the home page, and the story so far drawn from the
# changelog (about_page below). The home page keeps a one-line pointer where the method was.
NAV_PRIMARY = [("/#belief", "Zeitgeist"), ("/#singularity", "Singularity"), ("/claims/", "Claims"), ("/news/", "News"), ("/about/", "About")]  # "Claims": amendment A27; News: tracker pattern rule 4.10
# "Family" ends the lighter tier on every tracker and links to the family's Projects page (John, 2026-10-17; tracker pattern rule 4.9).
NAV_SECONDARY = [("https://sentient-horizons.com/projects/", "Family")]
FOOTER_LINKS = [("/data/", "Download the data"), ("/about/#method", "Method and data"), ("/disagree/", "Feedback"),
                ("/method/", "How it works"), ("https://github.com/jfredson/agi-zeitgeist/blob/main/docs/amendments.md", "Changelog")]

THEME_SCRIPT = """<script>
(function(){try{var s=localStorage.getItem('theme');var t=s==='light'||s==='dark'?s:(window.matchMedia('(prefers-color-scheme: dark)').matches?'dark':'light');document.documentElement.dataset.theme=t;}catch(e){}})();
</script>"""

SHELL_SCRIPT = """<script>
(function(){var h=document.querySelector('.site-header');var b=h&&h.querySelector('.nav-toggle');var m=document.getElementById('site-nav');
if(b&&m){var so=function(o){h.classList.toggle('nav-open',o);b.setAttribute('aria-expanded',o?'true':'false');};
b.addEventListener('click',function(){so(!h.classList.contains('nav-open'));});m.addEventListener('click',function(e){if(e.target.closest('a'))so(false);});
window.addEventListener('resize',function(){if(window.innerWidth>820)so(false);});}
var t=document.querySelector('.theme-toggle');var meta=document.getElementById('theme-color-meta');var C={dark:'#111214',light:'#f2f1ec'};
function sync(x){document.documentElement.dataset.theme=x;if(meta)meta.setAttribute('content',C[x]||C.light);}
sync(document.documentElement.dataset.theme==='dark'?'dark':'light');
if(t)t.addEventListener('click',function(){var n=document.documentElement.dataset.theme==='light'?'dark':'light';try{localStorage.setItem('theme',n);}catch(e){}sync(n);});})();
</script>"""

ICON_MENU = ('<svg class="ico-open" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"></path></svg>'
             '<svg class="ico-close" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18"></path></svg>')
ICON_THEME = ('<svg class="icon-sun" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><circle cx="12" cy="12" r="4"></circle><path d="M12 2v2M12 20v2M4.93 4.93l1.41 1.41M17.66 17.66l1.41 1.41M2 12h2M20 12h2M4.93 19.07l1.41-1.41M17.66 6.34l1.41-1.41"></path></svg>'
              '<svg class="icon-moon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>')

# Styles of this site only, on top of the shared file. Tokens only; no new colours.
SITE_CSS = """
.brand { white-space: nowrap; }
.about-toc { padding-left: 1.1em; line-height: 1.7; }
.story { list-style: none; padding: 0; margin: 14px 0 0; max-width: 70ch; }
.story li { padding: 10px 0; border-top: 1px solid var(--line); }
.story-date { display: block; font-family: var(--sans); font-size: 14px; color: var(--text-soft); }
.about-part { scroll-margin-top: 80px; }
.with-rail { display: grid; grid-template-columns: minmax(0, 1fr) 280px; gap: 40px; align-items: start; }
.rail { position: sticky; top: 86px; border: 1px solid var(--line); border-radius: var(--radius); padding: 16px 16px 14px; background: var(--panel); font-family: var(--sans); }
.rail h4 { margin: 0 0 8px; padding-bottom: 8px; border-bottom: 1px solid var(--line); font-size: 12px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
.rail h4 + h4, .rail .rail-sec { margin-top: 18px; }
.rail .rstatus { font-size: 13px; color: var(--text-soft); margin: 0 0 10px; line-height: 1.45; }
.rail .rstatus b { color: var(--text); }
.rail .mini { display: grid; grid-template-columns: 1.1em 1fr; gap: 6px 8px; align-items: center; font-size: 12px; color: var(--muted); }
.rail .mini .bar { margin: 0; height: 12px; }
.rail .mini .bar span { display: none; }
.rail .mini .bar.none { background: repeating-linear-gradient(90deg, var(--line) 0 6px, transparent 6px 10px); }
.rail .mini .k { color: var(--text-soft); font-weight: 600; }
.rail .mini .v { grid-column: 2; margin: -4px 0 4px; font-size: 11px; }
.rail .toc { display: flex; flex-direction: column; }
.rail .toc a { padding: 5px 0; line-height: 1.35; color: var(--text-soft); text-decoration: none; font-size: 13.5px; }
.rail .toc a:hover { color: var(--accent); }
.rail .toc a.d3 { font-size: 12.5px; color: var(--muted); padding-left: 12px; }
.rail .use { font-size: 12.5px; color: var(--muted); margin: 0; line-height: 1.5; }
.rail .use a { text-decoration: none; }
@media (max-width: 900px) { .with-rail { grid-template-columns: 1fr; } .rail { position: static; } }
.hero { padding: 56px 0 8px; max-width: 760px; }
/* the landing hero: the answer on the left, the four conditions beneath it, the experts' dates on the right.
   Type roles follow The Belt Equation's hero: sans for the answer and claims, mono with tabular figures for
   numbers, serif only for the explanatory line. */
.land { display: grid; grid-template-columns: minmax(0, 1fr) 400px; gap: 48px; align-items: start; padding: 48px 0 24px; }
.land .eyebrow { margin-bottom: 18px; }
.land .eyebrow-verdict { margin: 30px 0 10px; }
.land .answer { font-family: var(--sans); font-size: clamp(72px, 10.5vw, 128px); line-height: 0.92; font-weight: 600; letter-spacing: -0.04em; color: var(--text); margin: 0 0 22px; }
.land h1 { font-family: var(--sans); font-size: clamp(22px, 2.5vw, 31px); line-height: 1.2; font-weight: 500; letter-spacing: -0.015em; margin: 0 0 12px; max-width: 640px; }
.land .lede { font-style: normal; font-size: 17px; line-height: 1.5; color: var(--muted); margin: 0 0 24px; max-width: 600px; }
.land .kicker { margin: 0 0 12px; }
.land .shares { font-family: var(--sans); font-size: 17px; line-height: 1.5; color: var(--text); margin: 0 0 22px; }
.land h1 .verdict { font-weight: 700; }
.conds { display: grid; gap: 14px; margin: 0 0 22px; max-width: 640px; }
.cond { display: grid; grid-template-columns: 28px 1fr; gap: 2px 14px; align-items: center; font-family: var(--sans); }
.cond .k { font-family: var(--mono); font-size: 13px; font-weight: 500; color: var(--muted); grid-row: span 3; align-self: start; padding-top: 2px; }
.cond .n { font-size: 15px; font-weight: 600; letter-spacing: -0.01em; color: var(--text); }
.cond .bar { margin: 5px 0 0; height: 7px; border-radius: 3px; }
.cond .bar span { display: none; }
.cond .bar.none { background: repeating-linear-gradient(90deg, var(--line) 0 6px, transparent 6px 10px); }
.cond .d { grid-column: 2; font-size: 13px; color: var(--muted); line-height: 1.45; margin-top: 2px; }
.fresh { font-family: var(--sans); font-size: 12.5px; color: var(--muted); margin: 0 0 18px; line-height: 1.5; }
.card { background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 22px 24px; font-family: var(--sans); }
/* ---- latest news on the right of the first screen (2026-11-14; sentient-horizons/design/proposals/home-latest-news-2026-11-14.md) ---- */
.land-side { display: flex; flex-direction: column; gap: 16px; min-width: 0; }
.side-news { background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 20px 24px; display: flex; flex-direction: column; gap: 12px; }
.side-news-head { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; font-family: var(--sans); }
.side-news-head h2 { margin: 0; font-family: var(--sans); font-size: 11px; font-weight: 400; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); }
.side-news-head a { font-size: 13px; }
.side-news-list { list-style: none; margin: 0; padding: 0; }
.side-news-list li { border-top: 1px solid var(--line); padding: 11px 0; }
.side-news-list li:last-child { padding-bottom: 2px; }
.side-news-meta { margin: 0 0 3px; font-family: var(--mono); font-size: 11.5px; color: var(--muted); display: flex; flex-wrap: wrap; gap: 2px 10px; align-items: baseline; }
.side-news-meta .kind { font-family: var(--sans); font-size: 10.5px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); }
.side-news-title { display: block; font-family: var(--serif); font-size: 16px; line-height: 1.32; font-weight: 600; color: var(--text); text-decoration: none; }
.side-news-title:hover { color: var(--accent); }
.side-news-foot { margin: 0; border-top: 1px solid var(--line); padding-top: 12px; font-family: var(--sans); font-size: 13.5px; color: var(--muted); }
/* ---- "Recent news" beside a news post (John, 2026-11-14), the same list as The Belt Equation's. It wears the
   home page's .side-news panel above. Beside the post on a wide screen, staying in view while scrolling; under
   900 pixels it drops below the post, above the footer. ---- */
.post-layout { display: grid; grid-template-columns: minmax(0, 1fr) 240px; gap: 32px; align-items: start; }
.post-layout .post { min-width: 0; }
.recent-news { position: sticky; top: 86px; padding: 16px 18px; gap: 8px; }
.recent-news .side-news-title { font-size: 15px; }
@media (max-width: 900px) {
  .post-layout { grid-template-columns: minmax(0, 1fr); gap: 36px; }
  .recent-news { position: static; max-width: 760px; }
}
.card .ch-big { font-family: var(--sans); font-size: 30px; font-weight: 600; letter-spacing: -0.02em; line-height: 1; color: var(--text); margin: 0 0 6px; }
.card .ch { font-size: 11px; letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); margin: 0 0 16px; }
.card .big { font-family: var(--mono); font-variant-numeric: tabular-nums; font-size: 54px; font-weight: 500; line-height: 1; letter-spacing: -0.03em; color: var(--text); margin: 0 0 8px; }
.card .what { font-size: 13.5px; color: var(--muted); line-height: 1.5; margin: 0 0 16px; }
.card .what b { color: var(--text); font-weight: 600; }
.card .ladder { border-top: 1px solid var(--line); margin: 4px 0 14px; }
.card .ladder > div { display: grid; grid-template-columns: 60px 1fr; gap: 12px; padding: 12px 0; border-bottom: 1px solid var(--line); align-items: start; }
.card .ladder > div > b { font-family: var(--mono); font-variant-numeric: tabular-nums; font-size: 24px; font-weight: 500; letter-spacing: -0.02em; color: var(--text); line-height: 1.1; }
.card .ladder span { font-size: 12.5px; color: var(--muted); line-height: 1.45; }
.card .ladder span b { color: var(--text-soft); font-weight: 600; }
.card .line-note { border-top: 1px solid var(--line); padding-top: 14px; margin: 0 0 4px; }
.card .line-note .ch { margin: 0 0 8px; }
.card .foot { font-size: 12.5px; color: var(--muted); line-height: 1.5; margin: 0; }
.card .foot a { text-decoration: none; }
@media (max-width: 960px) { .land { grid-template-columns: 1fr; gap: 28px; } }
.hero h1 { margin-bottom: 10px; }
.hero .lede { font-style: normal; color: var(--text-soft); font-size: 18px; line-height: 1.5; margin: 0 0 14px; }
.intro { max-width: 760px; }
.prose { max-width: 760px; }
.prose p { max-width: 70ch; }
.section { padding: 10px 0 0; }
.section > h2 { font-size: 26px; font-weight: 600; line-height: 1.25; margin: 44px 0 10px; padding-top: 18px; border-top: 1px solid var(--line); }
.section h3 { font-size: 20px; margin: 30px 0 8px; }
.status { background: var(--callout-bg); border-left: 3px solid var(--accent); border-radius: 0 8px 8px 0; padding: 15px 17px; margin: 20px 0 6px; max-width: 760px; color: var(--text-soft); }
.status strong { display: block; color: var(--text); font-size: 18px; margin-bottom: 4px; }
.status b { color: var(--text); }
figure.fig { margin: 18px 0; background: var(--figure-bg); border: 1px solid var(--line); border-radius: var(--radius); padding: 8px; }
figure.fig img { width: 100%; height: auto; display: block; border-radius: 4px; }
figure.fig figcaption { font-family: var(--sans); font-size: 13px; line-height: 1.5; color: var(--muted); padding: 10px 6px 2px; }
table.data { font-size: 13px; }
table.data th, table.data td { white-space: nowrap; }
table.data td:nth-child(2) { white-space: normal; min-width: 14ch; }
details { margin: 8px 0 18px; font-family: var(--sans); font-size: 14px; }
summary { cursor: pointer; color: var(--accent); }
details p { color: var(--text-soft); }
.legs { display: grid; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); gap: 12px; margin: 18px 0 8px; }
.leg { background: var(--panel); border: 1px solid var(--line); border-radius: var(--radius); padding: 14px 16px; }
.leg b { display: block; color: var(--text); margin-bottom: 4px; }
.leg .g { font-family: var(--sans); font-size: 13px; line-height: 1.45; color: var(--muted); }
.leg .num { font-size: 26px; font-weight: 600; line-height: 1.1; color: var(--text); margin: 6px 0 4px; }
.bar { position: relative; height: 20px; background: var(--line); border-radius: 4px; margin: 10px 0 2px; overflow: hidden; font-family: var(--sans); }
.bar i { position: absolute; left: 0; top: 0; bottom: 0; background: var(--accent-3); }
.bar span { position: absolute; left: 8px; top: 0; line-height: 20px; font-size: 12px; font-weight: 600; color: var(--text); }
.bar.none span { color: var(--muted); font-weight: 400; }
.cite { font-family: var(--sans); font-size: 13.5px; color: var(--muted); }
.document > h1 { display: none; }
.document h2 { margin-top: 2em; }
.document img { max-width: 100%; height: auto; background: var(--figure-bg); border-radius: 4px; }
.document pre { font-family: var(--mono); font-size: 13px; background: var(--chip-bg); border: 1px solid var(--line); border-radius: 6px; padding: 10px 12px; overflow-x: auto; }
.document pre code { border: 0; background: none; padding: 0; }
.footer-meta a { color: inherit; }
/* ---- the Gazette's register (ruled 2026-10-17; the tokens and the backdrop are in site/skin.css) ----
   The mark: each gauge's line is a red tick at the bar's right edge, grey where the part cannot be scored. */
.cond .bar { overflow: visible; }
.cond .bar::after { content: ""; position: absolute; right: 0; top: -4px; bottom: -4px; width: 2px; background: var(--accent); border-radius: 1px; }
.cond .bar.none::after { background: var(--muted); }
/* The serif leads the headline, the monospace the datelines. */
.land .answer, .land h1 { font-family: var(--serif); }
.land .answer { font-weight: 700; letter-spacing: -0.02em; }
.land h1 { font-weight: 400; }
.card .ch-big { font-family: var(--serif); }
.eyebrow, .kicker, .fresh, .card .ch { font-family: var(--mono); text-transform: none; letter-spacing: 0.02em; }
/* The When? box: a boxed item between double rules, no panel fill. */
.card { border-radius: 0; border-top: 3px double var(--line-strong); border-bottom: 3px double var(--line-strong); border-left: 0; border-right: 0; background: transparent; padding: 18px 4px 14px; }
figure.fig { border-radius: 0; }
.footer-follow { margin: 4px 0 0; font-size: 12.5px; } .footer-follow a { color: var(--muted); }
.news-follow { font-family: var(--sans); font-size: 13.5px; color: var(--muted); max-width: 760px; margin-top: 22px; border-top: 1px solid var(--line); padding-top: 10px; }
/* The email signup: under the headline number on the home page, and at the end of a news post. */
.follow { border: 1px solid var(--line); border-radius: var(--radius); background: var(--panel); padding: 18px 22px 20px; }
.follow h2.follow-label { font-family: var(--sans); font-size: 12px; font-weight: 400; letter-spacing: 0.12em; text-transform: uppercase; text-align: left; color: var(--muted); margin: 0 0 8px; }
.follow p { margin: 0 0 12px; font-size: 15px; line-height: 1.5; color: var(--text-soft); }
.follow form { display: flex; flex-wrap: wrap; gap: 8px; margin: 0; }
.follow input { flex: 1 1 11rem; min-width: 0; padding: 10px 12px; font-family: var(--sans); font-size: 16px; color: var(--text); background: var(--bg); border: 1px solid var(--line-strong); border-radius: 8px; }
.follow input::placeholder { color: var(--muted); }
.follow input:focus-visible { outline: 2px solid var(--accent); outline-offset: 1px; }
.follow .btn { font-size: 14px; padding: 10px 18px; }
.first-signup { margin: 6px 0 28px; max-width: 600px; }
.post .follow { margin: 30px 0 22px; }
@media (max-width: 720px) {
  .follow { padding: 16px 18px 18px; }
}
/* ---- news (tracker pattern, rules 4.10 to 4.13; John 2026-10-18) ---- */
.news-list { list-style: none; padding: 0; margin: 0; max-width: 760px; }
.news-item { border-top: 1px solid var(--line); padding: 18px 0; }
.news-item time { font-family: var(--mono); font-size: 12.5px; color: var(--muted); }
.news-item .kind { font-family: var(--sans); font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--accent); margin-left: 10px; }
.news-item h3 { margin: 4px 0 6px; font-size: 21px; line-height: 1.25; }
.news-item h3 a { text-decoration: none; color: var(--text); }
.news-item p { margin: 0; color: var(--text-soft); font-size: 15.5px; }
.news-foot { font-family: var(--sans); font-size: 13.5px; color: var(--muted); max-width: 760px; border-top: 3px double var(--line-strong); padding-top: 12px; margin-top: 8px; }
.opener { max-width: 760px; border: 1px solid var(--line-strong); border-left: 4px solid var(--accent); border-radius: var(--radius); padding: 18px 22px 14px; margin: 0 0 26px; background: var(--panel); }
.opener .k { font-family: var(--sans); font-size: 11px; letter-spacing: 0.1em; text-transform: uppercase; color: var(--accent); display: block; margin-bottom: 6px; }
.opener h3 { margin: 0 0 8px; font-size: 22px; line-height: 1.25; }
.opener h3 a { text-decoration: none; color: var(--text); }
.opener p { margin: 0; color: var(--text-soft); font-size: 15.5px; }
.opener .meta { margin-top: 8px; font-family: var(--mono); font-size: 12.5px; color: var(--muted); }
.post { max-width: 760px; }
.post h2 { font-size: 20px; margin: 30px 0 8px; }
.post p { font-size: 17px; line-height: 1.6; }
.post table { width: 100%; border-collapse: collapse; font-family: var(--sans); font-size: 14.5px; border-top: 3px double var(--line-strong); border-bottom: 3px double var(--line-strong); margin: 18px 0 22px; }
.post td, .post th { text-align: left; padding: 8px 10px 8px 0; vertical-align: top; border-bottom: 1px solid var(--line); }
.post th { font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); font-weight: 600; }
.post .stand-in { border: 1px dashed var(--line-strong); padding: 8px 12px; font-family: var(--sans); font-size: 13px; color: var(--muted); margin: 0 0 18px; }
.post-record { margin-top: 28px; border-top: 1px solid var(--line); padding-top: 12px; }
.post-record .rec { font-family: var(--sans); font-size: 14px; color: var(--text-soft); margin: 0 0 8px; }
.post-record .sources { font-family: var(--sans); font-size: 13.5px; color: var(--muted); margin: 0; }
.section.news { padding-top: 0; }
.in-the-news { border-left: 3px solid var(--accent); padding: 10px 14px; margin: 18px 0; background: var(--callout-bg); font-family: var(--sans); font-size: 14px; max-width: 760px; }
.in-the-news .k { font-size: 11px; letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); display: block; margin-bottom: 4px; }

"""


# ----------------------------------------------------------------------------- news
# The news section (tracker pattern, rules 4.10 to 4.16; ruled by John 2026-10-18, the pattern built
# first on Outrunning Ageing): one post per event of note in docs/news/YYYY-MM-DD-slug.md, rendered
# through the same shell as the documents to site/news/<slug>/, with the list at site/news/ (the
# opening post pinned at the top) and an RSS feed at site/news/feed.xml. A post's card,
# site/news/<slug>-card.png, is drawn by scripts/news_cards.py when the post is written and
# committed; scripts/check_news.py refuses a post that cannot be trusted. The records here are rows
# and amendments, not pages, so a post names the amendment it explains and the page links the changelog.
NEWS_KINDS = {"start-here": "start here", "rung-reached": "a line crossed", "estimate-revised": "a measure revised",
              "flagged-item-ruled": "a flagged item ruled", "claim": "a claim added or settled",
              "headline-moved": "the headline moved", "method-changed": "the method changed",
              "weekly-review": "the week in review"}


def news_frontmatter(text):
    """The post's frontmatter: scalars, [a, b] lists, and lists of label/url tables."""
    if not text.startswith("---\n"):
        return {}, text
    end = text.find("\n---", 4)
    head, body = text[4:end], text[end + 4:]
    data, key = {}, None
    for raw in head.split("\n"):
        if not raw.strip():
            continue
        if raw.lstrip().startswith("- ") and key is not None:
            item = raw.lstrip()[2:].strip()
            k, v = item.split(":", 1)
            data.setdefault(key, []).append({k.strip(): v.strip().strip('"')})
            continue
        if raw.startswith("  ") and ":" in raw and key is not None and isinstance(data.get(key), list) and data[key] and isinstance(data[key][-1], dict):
            k, v = raw.strip().split(":", 1)
            data[key][-1][k.strip()] = v.strip().strip('"')
            continue
        m = re.match(r"^([A-Za-z_]+):\s*(.*)$", raw)
        if not m:
            continue
        key, val = m.group(1), m.group(2).strip()
        if val == "":
            data[key] = []
        elif val.startswith("[") and val.endswith("]"):
            data[key] = [x.strip().strip('"') for x in val[1:-1].split(",") if x.strip()]
        else:
            data[key] = val.strip('"')
    return data, body.lstrip("\n")


def render_news(built, commit):
    out_root = SITE / "news"
    out_root.mkdir(exist_ok=True)
    posts = []
    for src in sorted((DOCS / "news").glob("*.md")):
        fm, body = news_frontmatter(src.read_text(encoding="utf-8"))
        html = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5"], input=body, capture_output=True, text=True, check=True).stdout  # the body only
        slug = src.stem
        posts.append({"slug": slug, "fm": fm, "html": html, "words": len(body.split())})
    posts.sort(key=lambda p: (p["fm"].get("date", ""), p["slug"]), reverse=True)
    opener = next((p for p in posts if p["fm"].get("kind") == "start-here"), None)
    dated = [p for p in posts if p["fm"].get("kind") != "start-here"]
    for p in posts:
        fm = p["fm"]
        kind = NEWS_KINDS.get(fm.get("kind"), fm.get("kind", ""))
        records = fm.get("records") or []
        record_line = ""
        if fm.get("kind") != "start-here":
            # Plain names for what each record is (John, 2026-10-20: no bare amendment numbers under a post); the links stay.
            parts = [f'<a href="{esc(record_url(r))}">{esc((RECORD_NAMES.get(r, "why this changed")[:1].upper() + RECORD_NAMES.get(r, "why this changed")[1:]) if i == 0 else RECORD_NAMES.get(r, "why this changed"))}</a>' if re.match(r"^A\d+$", r)
                     else f'<a href="/#singularity">{"Part" if i == 0 else "part"} {esc(r)} of the singularity test</a>' if r in "ABCD" else esc(r) for i, r in enumerate(records)]
            srcs = fm.get("sources") or []
            srcs = fm.get("sources") or []
            src_html = " · ".join('<a href="%s" rel="noopener">%s</a>' % (esc(x.get("url", "")), esc(x.get("label", ""))) for x in srcs)
            record_line = ('<section class="post-record">' +
                           ('<p class="rec">%s · <a href="%s">every change, with its reason</a>.</p>' % (" · ".join(parts), AMENDMENTS_URL) if parts else "") +
                           ('<p class="sources">Sources: %s.</p>' % src_html if srcs else "") +
                           "</section>")
        card = f"/news/{p['slug']}-card.png" if (out_root / f"{p['slug']}-card.png").exists() else None
        follow = '<p class="news-follow">Follow the news: <a href="/news/feed.xml">the feed</a> · <a href="https://x.com/SentHorizons" rel="noopener">@SentHorizons on X</a> · <a href="https://www.reddit.com/r/SentientHorizons/" rel="noopener">r/SentientHorizons on Reddit</a>.</p>'
        article = f'<article class="post prose narrow">{p["html"]}{record_line}{signup()}{follow}</article>'
        recent = recent_news(dated, opener, p["slug"])
        body_html = f'<div class="post-layout">{article}{recent}</div>' if recent else article
        page = shell(f"{fm.get('title', p['slug'])} | {SITE_TITLE}", fm.get("summary", ""), body_html, built, commit,
                     canonical_path=f"/news/{p['slug']}/", eyebrow=f"News · {long_date(fm['date'])} · {kind}", h1=fm.get("title", p["slug"]),
                     lede=(None if fm.get("kind") == "start-here" else esc(fm.get("summary", ""))), active="/news/", image=card)
        (out_root / p["slug"]).mkdir(exist_ok=True)
        (out_root / p["slug"] / "index.html").write_text(page, encoding="utf-8")
    items = ""
    if opener:
        fm = opener["fm"]
        items += (f'<div class="opener"><span class="k">Start here</span><h3><a href="/news/{opener["slug"]}/">{esc(fm["title"])}</a></h3>'
                  f'<p>{esc(fm.get("summary", ""))}</p><p class="meta">{long_date(fm["date"])} · about {round(opener["words"] / 100) * 100:,} words · <a href="/news/{opener["slug"]}/">read it</a></p></div>')
    if dated:
        items += '<ul class="news-list">' + "".join(
            f'<li class="news-item"><time datetime="{p["fm"]["date"]}">{long_date(p["fm"]["date"])}</time><span class="kind">{esc(NEWS_KINDS.get(p["fm"].get("kind"), ""))}</span>'
            f'<h3><a href="/news/{p["slug"]}/">{esc(p["fm"]["title"])}</a></h3><p>{esc(p["fm"].get("summary", ""))}</p></li>' for p in dated) + "</ul>"
    else:
        items += '<p class="empty">No post yet. The first is written the day something of note moves.</p>'
    foot = ('<p class="news-foot">Every change to the method and the record, including the ones no post explains, is in <a href="' + AMENDMENTS_URL + '">the changelog</a>. '
            'The weekly readings are in <a href="https://github.com/jfredson/agi-zeitgeist/tree/main/data/readings" rel="noopener">the public record</a>. </p>' + '<p class="news-follow">Follow the news: <a href="/news/feed.xml">the feed</a> · <a href="https://x.com/SentHorizons" rel="noopener">@SentHorizons on X</a> · <a href="https://www.reddit.com/r/SentientHorizons/" rel="noopener">r/SentientHorizons on Reddit</a>.</p>')
    lede = ("A post is written only when a weekly reading or a ruling changes something a reader would want explained: a new measurement on one of the four parts, "
            "the headline moving, a claim added to the ledger or settled, the method changed. Each post says what happened, where the record is, what it changes on this site, and what it does not mean.")
    page = shell(f"News | {SITE_TITLE}", "What moved the test, and why: one post for each change a reader would want explained.",
                 f'<section class="section news">{items}{foot}</section>', built, commit, canonical_path="/news/", eyebrow="News", h1="What moved the test, and why", lede=lede, active="/news/")
    (out_root / "index.html").write_text(page, encoding="utf-8")
    # the feed: RSS, full text, the card as the picture
    from email.utils import format_datetime
    from datetime import datetime, timezone
    rss_items = ""
    for p in posts:
        fm = p["fm"]
        d = datetime.fromisoformat(fm["date"]).replace(hour=12, tzinfo=timezone.utc)
        card = out_root / f"{p['slug']}-card.png"
        enclosure = f'<enclosure url="{SITE_URL}/news/{p["slug"]}-card.png" length="{card.stat().st_size}" type="image/png"/>' if card.exists() else ""
        rss_items += (f"<item><title>{esc(fm['title'])}</title><link>{SITE_URL}/news/{p['slug']}/</link><guid>{SITE_URL}/news/{p['slug']}/</guid>"
                      f"<pubDate>{format_datetime(d)}</pubDate><description>{esc(fm.get('summary', ''))}</description>"
                      f"<content:encoded><![CDATA[{p['html']}]]></content:encoded>{enclosure}</item>")
    feed = (f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom">'
            f'<channel><title>{SITE_TITLE} · News</title><link>{SITE_URL}/news/</link><description>What moved the test, and why: one post for each change a reader would want explained.</description>'
            f'<language>en-gb</language><atom:link href="{SITE_URL}/news/feed.xml" rel="self" type="application/rss+xml"/>{rss_items}</channel></rss>')
    (out_root / "feed.xml").write_text(feed, encoding="utf-8")
    return len(posts)


RECENT_NEWS_COUNT = 5


def recent_news(dated, opener, current_slug, count=RECENT_NEWS_COUNT):
    """The "Recent news" list beside a news post (John, 2026-11-14), so a reader who lands on one post can
    find the others; the same list as The Belt Equation's. The newest dated posts, newest first, leaving out
    the post being read, each as its date written out and its title as a link. The start-here post is not
    in the list: it is offered underneath, as on the home page, except on the start-here post itself.
    Empty when there is no other post to show."""
    recent = [p for p in dated if p["slug"] != current_slug][:count]
    if not recent:
        return ""
    items = "".join(
        f'<li><p class="side-news-meta"><time datetime="{p["fm"]["date"]}">{long_date(p["fm"]["date"])}</time></p>'
        f'<a class="side-news-title" href="/news/{p["slug"]}/">{esc(p["fm"]["title"])}</a></li>' for p in recent)
    start = (f' · New here? <a href="/news/{opener["slug"]}/">Start with where the test stands</a>.'
             if opener and opener["slug"] != current_slug else "")
    return ('<nav class="side-news recent-news" aria-labelledby="recent-news-title"><div class="side-news-head">'
            '<h2 id="recent-news-title">Recent news</h2></div>'
            f'<ul class="side-news-list">{items}</ul><p class="side-news-foot"><a href="/news/">All news</a>{start}</p></nav>')


def long_date(iso):
    """Every date on the site is spelled as prose spells it, "December 7th, 2026" (John, 2026-12-13)."""
    return prose_date(iso)


def provenance(built, commit):
    """The plain-language provenance clause of the attribution line (design standard, section 8)."""
    n_statements = len(read("statements.csv"))  # tip rows count like any other (A32)
    n_world = len(read("world_measures.csv"))
    posts = DATA / "vanguard" / "full-run-posts.csv"
    n_posts = (sum(1 for _ in posts.open(encoding="utf-8")) - 1) if posts.exists() else 0
    return (f"Last built {long_date(built)} from {n_statements} expert statements, "
            f"{n_world} measurements of AI and the economy and {n_posts} community posts.")


# Every page the shell wraps, by its canonical address, in the order built; main() writes the sitemap
# from this list, so the sitemap says exactly what the build made and nothing else (2026-10-31).
PAGES: list[str] = []

# What search engines show for a page: its title (the link in the results) and its description (the
# line under it). Only these change; the heading and text on the page stay as written. Each title
# leads with the words a person would type, within the 60 or so characters Google shows, and the
# site name follows. Agreed by John 2026-11-27, from the drafts in
# timeassembler/docs/drafts/search-titles-2026-11-27.md. A page not listed keeps the title its
# builder gives it. A description of None keeps the builder's description.
SEARCH_TITLES: dict[str, tuple[str, str | None]] = {
    "/": ("When will AGI arrive? Predictions and a singularity test",
          "Every dated prediction of when artificial general intelligence (AGI) will arrive, from AI company "
          "leaders and researchers since 2005, each linked to its source, and a four-part test of whether the "
          "singularity has begun."),
    "/claims/": ("AGI predictions from AI company leaders, dated and sourced",
                 "What the heads of the AI companies say about when AGI will arrive, quote by quote with dates, "
                 "set beside the forecasts of academic researchers."),
    "/method/singularity-test/": ("Are we in the singularity? A measurable definition",
                                           "The four things that would all have to be true, and stay true for a year, "
                                           "for the AGI Zeitgeist to say we are entering the singularity, and how each is measured."),
    "/method/agi-line/": ("When does AI count as AGI? A line drawn in advance",
                          "What would have to be true before the AGI Zeitgeist says one public AI system has become "
                          "generally intelligent, how each part is measured, and where each part stands today."),
    "/data/": ("AGI forecasts dataset: download the data (CSV)",
               "Every table behind the AGI Zeitgeist as CSV files, free to reuse under CC BY 4.0: the dated "
               "statements about AGI and the measures behind the singularity test."),
    "/news/": ("AGI news: what moved the singularity test",
               "What moved the AGI Zeitgeist's test of whether the singularity has begun, and why: one post for "
               "each change a reader would want explained."),
    "/about/": ("About the AGI Zeitgeist: how AGI predictions are recorded", None),
    "/news/2026-10-19-the-claims-ledger-opens/": ("AGI predictions by AI's leaders: how their dates move", None),
    "/news/2026-10-21-tesla-starts-making-optimus-how-the-tracker-counts-robots/":
        ("Tesla's Optimus robot in production: how real work is counted", None),
    "/news/2026-11-13-cotra-ai-nearly-doubling-ai-progress/": ("Ajeya Cotra: AI is nearly doubling the pace of AI progress", None),
    "/news/2026-11-21-a-checked-proof-of-the-riemann-hypothesis-and-the-week-in-ai/":
        ("A checked proof of the Riemann Hypothesis, and the week in AI", None),
}

# Every page the shell wraps is in search. Until 2026-12-11 the working documents were published under
# /docs/ and kept out of search (John, 2026-11-27); they are no longer published, and the pages on how
# the site works (/method/) replace them.
def in_search(path):
    return True


def shell(title, description, body, built, commit, *, canonical_path="/", backdrop=False, eyebrow=None, h1=None, lede=None, active=None, image=None):
    if canonical_path not in PAGES:
        PAGES.append(canonical_path)
    if canonical_path in SEARCH_TITLES:
        search_title, search_description = SEARCH_TITLES[canonical_path]
        title = f"{search_title} | {SITE_TITLE}"
        description = search_description or description
    robots = "" if in_search(canonical_path) else '<meta name="robots" content="noindex">\n'
    nav1 = "".join(f'<a href="{esc(h)}" class="nav-primary{" active" if h == active else ""}">{esc(t)}</a>' for h, t in NAV_PRIMARY)
    nav2 = "".join(f'<a href="{esc(h)}" class="nav-secondary{" active" if h == active else ""}"{" rel=\"noopener\"" if h.startswith("http") else ""}>{esc(t)}</a>' for h, t in NAV_SECONDARY)
    links = "".join(f'<a href="{esc(h)}"{" rel=\"noopener\"" if h.startswith("http") else ""}>{esc(t)}</a>' for h, t in FOOTER_LINKS)
    hero = ""
    if h1:
        hero = (f'<section class="hero">{f"<p class=eyebrow>{esc(eyebrow)}</p>" if eyebrow else ""}<h1>{esc(h1)}</h1>'
                f'{f"<p class=lede>{lede}</p>" if lede else ""}</section>')
    bg = '<div class="space-bg" aria-hidden="true"></div>' if backdrop else ""
    year = built[:4]
    # The preview picture: a news post passes its own card; every other page carries the site's picture
    # (site/social-preview.png, made by scripts/social-image.mjs). One set of image tags per page.
    preview = image or "/social-preview.png"
    preview_alt = esc(title) if image else "AGI Zeitgeist Tracker: Are we in the singularity?"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{THEME_SCRIPT}
<meta id="theme-color-meta" name="theme-color" content="#f2f1ec">
<title>{esc(title)}</title>
<meta name="description" content="{esc(description)}">
{robots}<meta name="author" content="John Andrew Fredrickson">
<link rel="author" href="https://johnandrewfredrickson.com/">
<link rel="canonical" href="{SITE_URL}{esc(canonical_path)}">
<link rel="license" href="https://creativecommons.org/licenses/by/4.0/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="{SITE_TITLE}">
<meta property="og:url" content="{SITE_URL}{esc(canonical_path)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(description)}">
<meta property="og:image" content="{SITE_URL}{esc(preview)}">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{preview_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{SITE_URL}{esc(preview)}">
<link rel="alternate" type="application/rss+xml" title="AGI Zeitgeist Tracker · News" href="/news/feed.xml">
<link rel="icon" href="/favicon.svg?v={ICON_VERSION}" type="image/svg+xml">
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png?v={ICON_VERSION}">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png?v={ICON_VERSION}">
<link rel="icon" href="/favicon.ico?v={ICON_VERSION}" sizes="any">
<link rel="apple-touch-icon" href="/apple-touch-icon.png?v={ICON_VERSION}">
<link rel="manifest" href="/site.webmanifest?v={ICON_VERSION}">
<link rel="stylesheet" href="/shell.css">
<link rel="stylesheet" href="/skin.css">
<style>{SITE_CSS}</style>
</head>
<body>
{bg}
<header class="site-header"><div class="container nav">
<a class="brand" href="/">{SITE_NAME}</a>
<button type="button" class="nav-toggle" aria-label="Menu" aria-expanded="false" aria-controls="site-nav">{ICON_MENU}</button>
<nav class="navlinks" id="site-nav">{nav1}<span class="nav-divider" aria-hidden="true"></span>{nav2}<button type="button" class="theme-toggle" aria-label="Toggle light and dark theme" title="Toggle theme">{ICON_THEME}</button></nav>
</div></header>
<main class="container">
{hero}
{body}
</main>
<footer class="site-footer"><div class="container footer-grid"><div>
<span class="footer-brand">{SITE_TITLE}</span>
<p class="footer-tag">{TAGLINE}</p>
<p class="footer-links">{links}</p>
<p class="footer-meta">© {year} <a href="https://johnandrewfredrickson.com/" rel="author">John Andrew Fredrickson</a>. {provenance(built, commit)} Free to reuse with credit (<a href="https://creativecommons.org/licenses/by/4.0/" rel="license">CC BY 4.0</a>); code under the MIT license. Please credit as: <cite>AGI Zeitgeist Tracker</cite>, by <a href="https://johnandrewfredrickson.com/" rel="author">John Andrew Fredrickson</a>, a Sentient Horizons project, <a href="https://agizeitgeist.com/">agizeitgeist.com</a>.</p>
<p class="footer-parent"><a href="https://sentient-horizons.com/projects/" rel="noopener">A Sentient Horizons project.</a></p>
</div></div></footer>
{SHELL_SCRIPT}
</body>
</html>
"""


# ----------------------------------------------------------------------------- docs and data
# ----------------------------------------------------------------------------- method pages
# The pages on how the site works, written for a stranger (2026-12-11). Until then every Markdown file in docs/
# was published under /docs/ as a working document, with its history, file paths and change numbers; John read
# the claims-ledger method page that day and chose reader pages instead, with the working files kept in the
# repository only. Each page is one Markdown file in pages/ with a short frontmatter (title, description, slug),
# rendered with pandoc to /method/<slug>/; /method/ lists them. Old /docs/ addresses are forwarded by
# worker/index.js. The lists written from the data (statements from tips, searches added, pieces the person did
# not lead) are added to the end of the "kept up to date" page, where the old changelog page carried them.
PAGES_DIR = ROOT / "pages"
METHOD_ORDER = ["singularity-test", "agi-line", "statements", "leaders", "keeping-current"]
WORKING_FILES = f"{REPO}/tree/main/docs"
AMENDMENTS_URL = f"{REPO}/blob/main/docs/amendments.md"


def text_date(value):
    """A date as public prose spells it, at the precision the record holds: "October 21st, 2026",
    "October 2026" or "2026"."""
    value = str(value)
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", value):
        return prose_date(value)
    if re.fullmatch(r"\d{4}-\d{2}", value):
        return f"{date.fromisoformat(value + '-01'):%B %Y}"
    return value


# Record text written for the files (a claim's summary, its test, its verdict) spells dates year-month-day and
# sometimes notes when or how a call was made for the project's own use. Added 2026-12-19, when John asked for
# the site to carry what informs a reader rather than the project's working notes. On the page a full date reads
# as prose spells it, another claim's file name becomes "the earlier prediction of" its date, a pointer to the
# file's own notes is dropped, and a sentence saying only that a verdict was decided when the claim was entered
# is dropped. The files keep all of it. Quotations are never passed through here.
_ISO_IN_TEXT = re.compile(r"(?<![\w/.-])(\d{4}-\d{2}-\d{2})(?![\w/-]|\.\w)")
_CLAIM_ID_IN_TEXT = re.compile(r"(?<![\w/.-])(\d{4}-\d{2}-\d{2})-[a-z][a-z0-9-]*[a-z0-9](?![\w/-])")
_DECIDED_AT_ENTRY = re.compile(r"\s*Decided at entry\b[^.]*?(?:\([^)]*\))?[^.;]*(?:;\s*(?P<rest>[^.]*\.)|\.)")


def record_text(value):
    """Record text as a reader should see it: dates in prose, no working notes (see the comment above)."""
    text = str(value or "")

    def decided(m):
        rest = m.group("rest")
        return f" {rest[0].upper()}{rest[1:]}" if rest else ""
    text = _DECIDED_AT_ENTRY.sub(decided, text)
    text = text.replace(" (see notes)", "")
    text = _CLAIM_ID_IN_TEXT.sub(lambda m: f"the earlier prediction of {prose_date(m.group(1))}", text)
    return _ISO_IN_TEXT.sub(lambda m: prose_date(m.group(1)), text).strip()


def statement_order(sid):
    """Sort key that puts altman-2026-99 before altman-2026-100: numbers compared as numbers."""
    return re.sub(r"\d+", lambda m: m.group().zfill(4), sid or "")


def not_lead_author_list():
    """The statements and predictions kept out of every figure because they come from a piece written jointly
    with others that the person did not lead (amendment A37, John 2026-11-20). Written from the data."""
    rows = [r for r in read("statements.csv", all_rows=True) if "not_lead_author" in cs.note_tags(r)]
    claims = [c for c in load_claims(all_claims=True) if c.get("not_lead_author")]
    names = {r["speaker_id"]: r["name"] for r in read("speakers.csv")}
    head = ('<h2 id="not-the-lead-author">Kept, not counted: pieces the person did not lead</h2>'
            '<p>These statements and predictions come from pieces written jointly with others in which the person '
            'was a co-author but not the lead, first-named author. They stay in the downloadable tables, marked, '
            'but no figure, count or chart uses them.</p>')
    if not rows and not claims:
        return head + "<p>None at present.</p>"
    items = "".join(f'<li>{esc(names.get(r["speaker_id"], r["speaker_id"]))}, {esc(text_date(r["date"]))}: '
                    f'{esc(r["claim_summary"])} <a href="{esc(r["source_url"])}" rel="noopener">Source</a>.</li>'
                    for r in sorted(rows, key=lambda r: (r["date"], statement_order(r["statement_id"]))))
    items += "".join(f'<li>A prediction by {esc(names.get(c["speaker_id"], c["speaker_id"]))}, {esc(text_date(c["when"]))}: '
                     f'{esc(record_text(c["prediction"]))} <a href="{esc(c["source_url"])}" rel="noopener">Source</a>.</li>'
                     for c in sorted(claims, key=lambda c: str(c["when"])))
    return head + f"<ul>{items}</ul>"


def added_from_tips():
    """Every statement and prediction that came in by tip, and how many each person has. Since amendment A32
    (John, 2026-10-21) they count in every figure like any other row; this list is where a reader sees which
    they are. Written from the data at each build."""
    rows = [r for r in read("statements.csv") if cs.from_tip(r)]
    claims = [c for c in load_claims() if c.get("from_tip")]
    names = {r["speaker_id"]: r["name"] for r in read("speakers.csv")}
    head = ('<h2 id="added-from-a-tip">Added from a tip</h2>'
            '<p>Statements and predictions I came across and sent in myself, rather than ones the regular searches found. '
            'They count in every figure like any other. The list says which they are, so anyone can check whether my '
            'reading tilts the record.</p>')
    if not rows and not claims:
        return head + "<p>None at present.</p>" + searches_added()
    items = "".join(f'<li>{esc(names.get(r["speaker_id"], r["speaker_id"]))}, {esc(text_date(r["date"]))}: '
                    f'{esc(r["claim_summary"])} <a href="{esc(r["source_url"])}" rel="noopener">Source</a>.</li>'
                    for r in sorted(rows, key=lambda r: (r["date"], statement_order(r["statement_id"]))))
    items += "".join(f'<li>A prediction by {esc(names.get(c["speaker_id"], c["speaker_id"]))}, {esc(text_date(c["when"]))}: '
                     f'{esc(record_text(c["prediction"]))} <a href="/claims/#{esc(c["id"])}">On the claims page</a>.</li>'
                     for c in sorted(claims, key=lambda c: str(c["when"])))
    per = {}
    for r in rows:
        per[r["speaker_id"]] = per.get(r["speaker_id"], 0) + 1
    spread = "; ".join(f"{esc(names.get(k, k))} {v}" for k, v in sorted(per.items(), key=lambda kv: (-kv[1], kv[0])))
    return head + f"<ul>{items}</ul><p>Statements from tips, by person: {spread}.</p>" + searches_added()


def searches_added():
    """The searches added because the regular searches missed a tip (data/added_searches.csv; amendment A32
    item 4, John's ruling of 2026-10-21). The tip behind each is named by its person and date, not its id."""
    path = DATA / "added_searches.csv"
    rows = read("added_searches.csv") if path.exists() else []
    head = ('<h2 id="searches-added-from-tips">Searches added from tips</h2>'
            '<p>Each search added because the regular searches missed something I sent in. Every one is run for '
            'every person on the panel from the week after it was added. They are also in '
            '<a href="/data/added_searches.csv">a table</a>, and every time one is run is in '
            '<a href="/data/search_log.csv">the search log</a>.</p>')
    if not rows:
        return head + "<p>None yet.</p>"
    names = {r["speaker_id"]: r["name"] for r in read("speakers.csv")}
    said = {r["statement_id"]: (r["speaker_id"], r["date"]) for r in read("statements.csv", all_rows=True)}
    said.update({c["id"]: (c["speaker_id"], c["when"]) for c in load_claims(all_claims=True)})

    def tip(ids):
        found = [said[i.strip()] for i in ids.split(";") if i.strip() in said]
        return "; ".join(sorted({f"{names.get(s, s)}, {text_date(d)}" for s, d in found})) or "a tip"
    items = "".join(f'<li>{esc(prose_date(r["added_on"]))}: <code>{esc(r["query"])}</code>. {esc(r["what_it_reaches"])} '
                    f'Prompted by the tip of {esc(tip(r["prompted_by"]))}.</li>' for r in rows)
    return head + f"<ul>{items}</ul>"


def method_frontmatter(text):
    """The title, description and slug of a method page, and its Markdown body."""
    head, body = text[4:].split("\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in head.strip().splitlines())
    return meta, body


def render_method(built, commit):
    """Render the method pages in pages/ to site/method/<slug>/, and the list of them to site/method/."""
    out_root = SITE / "method"
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir()
    pages = {}
    for src in sorted(PAGES_DIR.glob("*.md")):
        meta, body = method_frontmatter(src.read_text(encoding="utf-8"))
        pages[meta["slug"]] = meta
        html_body = subprocess.run(["pandoc", "-f", "gfm", "-t", "html5"], input=body, capture_output=True, text=True, check=True).stdout
        if meta["slug"] == "keeping-current":
            html_body += added_from_tips() + not_lead_author_list()
        page = shell(f"{meta['title']} | {SITE_TITLE}", meta["description"], f'<div class="prose narrow document">{html_body}</div>',
                     built, commit, canonical_path=f"/method/{meta['slug']}/", eyebrow="How it works", h1=meta["title"])
        (out_root / meta["slug"]).mkdir()
        (out_root / meta["slug"] / "index.html").write_text(page, encoding="utf-8")
    order = [s for s in METHOD_ORDER if s in pages] + sorted(s for s in pages if s not in METHOD_ORDER)
    items = "".join(f'<li><a href="/method/{s}/">{esc(pages[s]["title"])}</a>: {esc(pages[s]["description"])}</li>' for s in order)
    body = (f'<div class="prose narrow"><p>How the AGI Zeitgeist finds, sorts and scores what it shows, with the rules as they stand today.</p>'
            f'<ul class="method-list">{items}</ul>'
            f'<p>The tables behind every figure can be <a href="/data/">downloaded</a>. The full working files, with the '
            f'history of every rule and every change, are in <a href="{WORKING_FILES}" rel="noopener">the project\'s public repository</a>.</p></div>')
    (out_root / "index.html").write_text(shell(f"How it works | {SITE_TITLE}", "The rules behind the AGI Zeitgeist: the singularity test, the line for AGI, how statements are found and sorted, how the industry leaders' predictions are recorded, and how the record is kept up to date.",
                                               body, built, commit, canonical_path="/method/", eyebrow="How it works", h1="How the record is kept"), encoding="utf-8")
    amendments_stub()
    return len(pages)


def amendments_stub():
    """The old changelog address, /docs/amendments. Three lists that page carried now end the "kept up to date"
    page, and a link to one of them (the part after "#", which never reaches the server) is sent on there by a
    one-line script; every other visit goes to the changelog itself, docs/amendments.md in the repository.
    Every other old /docs/ address is forwarded by worker/index.js."""
    moved = ["added-from-a-tip", "searches-added-from-tips", "not-the-lead-author"]
    out = SITE / "docs" / "amendments"
    if (SITE / "docs").exists():
        shutil.rmtree(SITE / "docs")
    out.mkdir(parents=True)
    script = ("<script>(function(){var h=location.hash.slice(1);var m=" + json.dumps(moved) + ";"
              f"location.replace(m.indexOf(h)>=0?'/method/keeping-current/#'+h:{json.dumps(AMENDMENTS_URL)}+(h?'#'+h:''));}})();</script>")
    (out / "index.html").write_text(f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="robots" content="noindex">
<title>Every change, with its reason | {SITE_TITLE}</title>
<link rel="canonical" href="{AMENDMENTS_URL}">
{script}
<noscript><meta http-equiv="refresh" content="0; url={AMENDMENTS_URL}"></noscript>
</head><body><p>Every change to how the record is kept is in <a href="{AMENDMENTS_URL}">the project's public repository</a>.
The lists of statements added from tips, searches added from tips and pieces the person did not lead are now on
<a href="/method/keeping-current/">how the record is kept up to date</a>.</p></body></html>
""", encoding="utf-8")


def issue_url(template, title):
    from urllib.parse import urlencode
    return f"{REPO}/issues/new?{urlencode({'template': template, 'title': title})}"


def disagree_page(built, commit):
    """A short disagree page with a repository link (tracker pattern decision 12; lessons review
    2026-10-17, lesson 24). Three kinds of disagreement, each opening a prefilled issue."""
    kinds = [
        ("A statement is miscoded, misdated or misquoted",
         "A row in the statements table that says something its source does not, carries the wrong date, or is coded wrongly: who it endorses AGI for, the year it names, which question it raises. Give the row's id or the person and the date, what is wrong, and the source where the words are.",
         issue_url("statement-miscoded.md", "Statement: "), "Report a statement"),
        ("A measure, a line or a reading should be different",
         "One of the four parts of the singularity test rests on a measure and a line fixed in advance, and on readings of that measure. If the measure is the wrong one, the line is in the wrong place, or a reading is wrong, say what you would change it to and point at the published source that supports it; a line moves on a source and a dated reason, never on a feeling.",
         issue_url("argue-a-measure.md", "Measure: "), "Argue a measure"),
        ("An error on a page",
         "A number, a date, a name or a claim on any page that is wrong. Say which page, what it says, and what it should say, with a source where there is one.",
         issue_url("error-on-a-page.md", "Error on a page: "), "Point out an error"),
    ]
    cards = "".join(f'<h3>{esc(h)}</h3><p>{esc(t)}</p><p><a class="btn ghost" href="{esc(u)}" rel="noopener">{esc(b)}</a></p>' for h, t, u, b in kinds)
    body = f"""<section class="section prose">
<p>Every row is published with its source, so you can check it. Three kinds of disagreement move this record: a statement that is wrongly recorded, a measure or a line in the singularity test that should be different, and an error on a page. Each leaves a trace that the change can cite.</p>
<h2>The three forms</h2>
{cards}
<p>Each form opens an issue in the public repository with the right questions already in it. Issues are used because they are durable and quotable, and folding one into the record is a change that can cite it. Or write a plain issue: the page or the row, what you would change, and why is exactly enough.</p>
<h2>What happens to it</h2>
<p>I rule on it. Some disagreements change the record; some are answered and left as they are. Either way the issue records the ruling and the reason.</p>
<p>A corrected statement gets a dated note in its row that cites the issue; the search that found it stays in the search log. A changed measure, line or rule is a dated amendment with its reason, never a quiet edit, because the test's lines were fixed before the numbers were looked at. A new reading is a row added with its source. The expert panel is fixed, so that it cannot drift toward the story; adding or removing a person is an amendment too.</p>
<p>The repository is at <a href="{REPO}" rel="noopener">github.com/jfredson/agi-zeitgeist</a>. Readers also talk it over at <a href="https://www.reddit.com/r/SentientHorizons/" rel="noopener">r/SentientHorizons on Reddit</a>: say which number or claim you think is wrong and link a source; a ruling still goes through an issue. The data is free to reuse with credit (CC BY 4.0) and the scripts are under the MIT license; <a href="/data/">how to cite</a> is on the data page.</p>
</section>"""
    out = SITE / "disagree"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(shell(f"Feedback | {SITE_TITLE}", "How to report a wrongly recorded statement, argue a measure or a line with a source, or point out an error, and what happens to each.",
                                          body, built, commit, canonical_path="/disagree/", eyebrow="Feedback", h1="Think something here is wrong?"), encoding="utf-8")


def copy_data():
    """Publish the CSV data beside the page so the dataset is downloadable under CC BY 4.0."""
    out = SITE / "data"
    if out.exists():
        shutil.rmtree(out)
    files = sorted(DATA.rglob("*.csv"))
    for src in files:
        dst = out / src.relative_to(DATA)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(src, dst)
    for lic in ("LICENSE-DATA", "LICENSE"):
        shutil.copy2(ROOT / lic, out / (lic + ".txt"))
    # the claims ledger's flat table is built here, not after, so that the index below lists it
    # (Drift Review sitting 4, 2026-12-11: it was downloadable but missing from this page).
    claims_csv(load_claims(all_claims=True))
    files = sorted(out.rglob("*.csv"))
    # an index page, since the asset host does not list folders: the main tables first, each said
    # in a line, then the working files from the forum trial runs and the double-checking.
    main = {"statements.csv": "every statement by the experts traced so far, with its date, its words and a link to where it was said",
            "speakers.csv": "who each person is, and why they are on the list",
            "aggregates.csv": "the surveys of researchers, the opinion polls, the betting odds and the Google search figures",
            "world_measures.csv": "how good AI actually got, what the AI companies reported about themselves, and how the world's economy grew",
            "events.csv": "dated events such as open letters and government actions",
            "search_log.csv": "every search that was run to find a statement, so that someone else can run it again",
            "claims.csv": "the claims ledger as one table: each dated prediction by a person on the list, in their words, with its test and its verdict",
            "ai_results.csv": "results in mathematics and science made mainly by AI, each with how far people outside its maker have checked it; shown on the claims page and never scored",
            "wide_list_candidates.csv": "the wider list of well-known people the experts were chosen from, and where each name came from"}
    size = lambda f: f"{f.stat().st_size // 1024 + 1} KB"  # noqa: E731
    li = lambda f, what="": (f'<li><a href="{esc(f.relative_to(out).as_posix())}">{esc(f.relative_to(out).as_posix())}</a> ({size(f)})'  # noqa: E731
                             + (f': {esc(what)}' if what else "") + "</li>")
    first = [f for f in files if f.relative_to(out).as_posix() in main]
    first.sort(key=lambda f: list(main).index(f.relative_to(out).as_posix()))
    rest = [f for f in files if f not in first]
    body = (f'<div class="prose narrow"><p>Every table behind the site, as it stood when the site was last built. Each row carries a link to where its number came from. '
            f'Free to reuse with credit (<a href="LICENSE-DATA.txt">the license</a>). Please credit as: <cite>AGI Zeitgeist Tracker</cite>, by <a href="https://johnandrewfredrickson.com/" rel="author">John Andrew Fredrickson</a>, a Sentient Horizons project, <a href=\"https://agizeitgeist.com/\">agizeitgeist.com</a>. How to cite a version is on <a href="/about/#cite">the About page</a>.</p>'
            f'<h2>The main tables</h2><ul>{"".join(li(f, main[f.relative_to(out).as_posix()]) for f in first)}</ul>'
            f'<h2>Working files</h2><p>The rest are working files: the forum posts and how each of three AI systems sorted them in each trial run, '
            f'and the samples used to double-check the sorting of statements, and in <code>epoch-eci/</code> the dated copies of Epoch AI\'s capabilities index that the pace part is scored from (Epoch AI, <a href="https://epoch.ai/benchmarks">Capabilities &amp; benchmarking</a>, under the <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0 license</a>). They are kept so that every step can be checked; the plain account of how each part of the site is made is on <a href="/method/">the How it works pages</a>.</p>'
            f'<ul>{"".join(li(f) for f in rest)}</ul></div>')
    (out / "index.html").write_text(shell(f"Download the data | {SITE_TITLE}", "Every CSV table behind the AGI Zeitgeist Tracker, under CC BY 4.0.", body,
                                          pacific_today().isoformat(), git_commit(), canonical_path="/data/", eyebrow="Data", h1="Download the data"), encoding="utf-8")
    return len(files)


# ----------------------------------------------------------------------------- claims ledger
# One file per dated claim by one of the industry's figureheads, on the panel or on the ledger-only
# list (data/claims/*.toml; docs/claims-ledger-method.md; amendments A27 and A30). The page shows the claims per person with their verdicts; it scores nothing
# the home page scores and feeds nothing into the headline.
CLAIM_FIELDS = ["id", "speaker_id", "when", "when_note", "occasion", "source_kind", "source_url", "source_locator",
                "checked_how", "quote", "reported_as", "statement_id", "prediction", "kind", "bar", "due", "due_early",
                "due_date", "due_basis", "is_goal", "has_probability", "restates", "repeated_on", "status", "verdict_on",
                "verdict_why", "verdict_source", "evidence_by", "direction", "evidence_as_of", "deciding_source", "held_until", "search_ids", "notes", "verify", "arrives", "arrives_term", "form",
                "not_lead_author"]
# The order John ruled: Altman and Musk (2026-10-17), then the thirteen he added on 2026-10-19 (A30),
# Kai-Fu Lee last.
LEDGER_ORDER = ["altman", "musk", "amodei", "huang", "hassabis", "suleyman", "sutskever", "legg", "lecun",
                "liangwenfeng", "mensch", "zuckerberg", "pichai", "nadella", "kaifulee"]
STATUS_WORDS = {"not_yet_due": "not yet due", "awaiting_evidence": "waiting for evidence", "hit": "came true", "missed": "did not", "withdrawn": "took it back",
                "unfalsifiable": "cannot be tested"}
DIRECTION_WORDS = {"later": "came later than said", "not_come": "has not come", "sooner": "came sooner than said", "on_time": "came on time"}
# One plain line on who each person is, for the page, as written HTML with the companies linked at their
# first mention (the link-what-you-name rule); anyone not named here gets the first clause of their speaker row.
WHO = {"altman": 'Head of <a href="https://openai.com/">OpenAI</a> since 2019; its co-chair from 2015.',
       "musk": 'Head of <a href="https://www.tesla.com/">Tesla</a> and <a href="https://www.spacex.com/">SpaceX</a>; co-founded OpenAI in 2015 and left its board in 2018; founded <a href="https://x.ai/">xAI</a> in 2023.',
       "amodei": 'Head of <a href="https://www.anthropic.com/">Anthropic</a>, which he co-founded in 2021.',
       "huang": 'Head of <a href="https://www.nvidia.com/">Nvidia</a>, which he co-founded in 1993 and which makes the chips the AI companies train on.',
       "hassabis": 'Head of <a href="https://deepmind.google/">Google DeepMind</a>, which he co-founded as DeepMind in 2010.',
       "suleyman": 'Co-founder of DeepMind in 2010; co-founder and head of <a href="https://inflection.ai/">Inflection AI</a> from 2022; head of <a href="https://microsoft.ai/">Microsoft AI</a> since 2024. His words from 2019 to early 2022, when he held none of these roles, are not counted.',
       "sutskever": 'Co-founder and chief scientist of OpenAI from 2015 to 2024; co-founder of <a href="https://ssi.inc/">Safe Superintelligence</a> in 2024 and its head since 2025.',
       "legg": 'Co-founder and chief scientist of DeepMind from 2010, now Chief AGI Scientist of Google DeepMind. His words from before DeepMind was founded are not counted.',
       "lecun": 'Chief AI scientist of <a href="https://about.meta.com/">Meta</a> from 2018 to 2025; since then chairman of the start-up <a href="https://amilabs.xyz/">AMI Labs</a>, which builds AI models of the world. His words as head of Facebook\'s AI research lab, 2013 to 2018, are not counted.',
       "liangwenfeng": 'Founder and head of <a href="https://www.deepseek.com/">DeepSeek</a> since 2023.',
       "mensch": 'Co-founder and head of <a href="https://mistral.ai/">Mistral AI</a> since 2023.',
       "zuckerberg": 'Founder and head of Facebook, now Meta. Not on the site\'s fixed list of experts: he is on this page only.',
       "pichai": 'Head of <a href="https://about.google/">Google</a> since 2015 and of its parent <a href="https://abc.xyz/">Alphabet</a> since 2019. Not on the site\'s fixed list of experts: he is on this page only.',
       "kaifulee": 'Founder and head of <a href="https://www.01.ai/">01.AI</a> since 2023; earlier a venture investor and head of Google China. His words from before 01.AI are not counted.',
       "nadella": 'Head of <a href="https://www.microsoft.com/">Microsoft</a> since 2014 and its chair since 2021. Not on the site\'s fixed list of experts: he is on this page only.'}
# Each person's name links, at its first mention on the page (the counts table), to their Wikipedia article.
WHO_LINK = {sp: f"https://en.wikipedia.org/wiki/{slug}" for sp, slug in {
    "altman": "Sam_Altman", "musk": "Elon_Musk", "amodei": "Dario_Amodei", "huang": "Jensen_Huang",
    "hassabis": "Demis_Hassabis", "suleyman": "Mustafa_Suleyman", "sutskever": "Ilya_Sutskever", "legg": "Shane_Legg",
    "lecun": "Yann_LeCun", "liangwenfeng": "Liang_Wenfeng", "mensch": "Arthur_Mensch", "zuckerberg": "Mark_Zuckerberg",
    "pichai": "Sundar_Pichai", "nadella": "Satya_Nadella", "kaifulee": "Kai-Fu_Lee"}.items()}
# The long-time thinkers the "now" figure's caption names, linked the same way: Wikipedia, or for Ajeya
# Cotra, who has no Wikipedia article, her profile at METR, where she works (each opened 2026-10-20).
THINKER_LINK = {sp: f"https://en.wikipedia.org/wiki/{slug}" for sp, slug in {
    "yudkowsky": "Eliezer_Yudkowsky", "aschenbrenner": "Leopold_Aschenbrenner", "kokotajlo": "Daniel_Kokotajlo",
    "bengio": "Yoshua_Bengio", "marcus": "Gary_Marcus", "hanson": "Robin_Hanson", "kurzweil": "Ray_Kurzweil",
    "hinton": "Geoffrey_Hinton"}.items()} | {"cotra": "https://metr.org/team/ajeya-cotra/"}


def load_claims(all_claims=False):
    """Every claim file, oldest first; without all_claims, not the ones from a piece the person did not lead (A37)."""
    folder = DATA / "claims"
    if not folder.exists():
        return []
    out = []
    for path in sorted(folder.glob("*.toml")):
        c = tomllib.loads(path.read_text(encoding="utf-8"))["claim"]
        if all_claims or not c.get("not_lead_author"):
            out.append(c)
    out.sort(key=lambda c: (str(c["when"]), c["id"]))
    return out


def claims_csv(claims):
    """The flat table of the ledger, one row per claim, for download beside the other tables."""
    out = SITE / "data" / "claims.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(CLAIM_FIELDS)
        for c in claims:
            w.writerow(["; ".join(str(x) for x in c[k]) if isinstance(c.get(k), list) else ("" if k not in c else str(c[k]).lower() if isinstance(c[k], bool) else str(c[k])) for k in CLAIM_FIELDS])


def forecast_years(c):
    """A drawn forecast's date in words: about a year, a range, by a year, or not before a year."""
    return {"year": f"about {c['due']}", "range": f"{c.get('due_early')} to {c['due']}", "by": f"by {c['due']}",
            "not_before": f"not before {c.get('not_before_year')}", "chance_tail": f"{c['due']}"}[c["form"]]


def verdict_note(c):
    """The small note on a claim (amendment A31; John, 2026-10-19: verdicts are "not the point of the
    tracker"): whether its date has passed, and what happened. Never totalled anywhere."""
    end = c["due_date"] if isinstance(c.get("due_date"), date) else date(c["due"], 12, 31)
    passed = end < pacific_today()
    # Before its date a prediction carries no note: the year beside it already says the date is still to come, and
    # "Its date has not come" on some 250 cards said it again (cut 2026-12-19). An untestable one still says so.
    when = f'Its date passed on {prose_date(end.isoformat())}' if passed else ""
    src = f' (<a href="{esc(c["verdict_source"])}">where this is shown</a>)' if c.get("verdict_source") else ""
    # A49 (John, 2026-12-17): every verdict says how recent the evidence behind it is.
    asof = (f" Judged on evidence as of {prose_date(c['evidence_as_of'].isoformat())}."
            if isinstance(c.get("evidence_as_of"), date) else "")
    if c["status"] == "awaiting_evidence":
        grace = c["held_until"] if isinstance(c.get("held_until"), date) else end + timedelta(days=90)
        seen = f" {esc(record_text(c['verdict_why']))}" if c.get("verdict_why") else ""
        if isinstance(c.get("held_until"), date):
            return (f"{when}; no verdict yet. It is held open until {prose_date(grace.isoformat())} to see whether a newer "
                    f"figure is published, and judged on the best evidence there is then. The source that would settle it: "
                    f"{esc(record_text(c['deciding_source']).rstrip('.'))}.{seen}")
        return (f"{when}; no verdict yet, because the source that would settle it has not yet published a figure "
                f"dated after that day. That source: {esc(record_text(c['deciding_source']).rstrip('.'))}. It is judged on the best "
                f"evidence there is by {prose_date(grace.isoformat())} at the latest.{seen}")
    if c["status"] == "hit":
        return f"{when}; it came true. {esc(record_text(c['verdict_why']))}{src}{asof}"
    if c["status"] == "missed":
        way = f" ({esc(DIRECTION_WORDS[c['direction']])})" if c.get("direction") else ""
        return f"{when}; it did not come true as said{way}. {esc(record_text(c['verdict_why']))}{src}{asof}"
    if c["status"] == "withdrawn":
        return f"Taken back. {esc(record_text(c['verdict_why']))}{src}{asof}"
    if c["status"] == "unfalsifiable":
        why = f"It names nothing an outsider could check: {esc(record_text(c['verdict_why']))}"
        return f"{when}. {why}" if when else why
    return f"{when}." if when else ""


# Amendment A57 (2026-12-25): results made mainly by AI, listed on the claims page and never scored.
AI_RESULT_CHECK_WORDS = {
    "maker": "only the maker's word so far",
    "outside_partial": "partly checked by people outside the maker",
    "outside_confirmed": "confirmed by people outside the maker",
    "disputed": "disputed",
    "withdrawn": "withdrawn",
}
AI_RESULT_SCOPE_WORDS = {"whole": "the whole problem", "version": "one version of the problem",
                         "bound": "a better bound, not the whole problem", "disproof": "a disproof"}
CLAY, SMALE = "https://www.claymath.org/millennium-problems/", "https://en.wikipedia.org/wiki/Smale%27s_problems"
AI_RESULT_LISTED_WORDS = {"clay": f'it is one of the <a href="{CLAY}">Millennium Prize Problems</a>, or a step on one',
                          "smale": f'it is on <a href="{SMALE}">Smale’s list</a>',
                          "prize": "it carries a prize of a million dollars",
                          "start": "it was one of the four results the list began with"}


def ai_results_section():
    """The table of results made mainly by AI (data/ai_results.csv). Read here only: no gauge,
    progress number or headline reads it (A57 item 1)."""
    rows = sorted(read("ai_results.csv"), key=lambda r: r["announced"], reverse=True)
    items = []
    for r in rows:
        since = f' On record as an open problem since {esc(r["open_since"])} (<a href="{esc(r["open_since_source"])}">source</a>).' if r["open_since"] else ""
        routes = ", ".join({"lean": "a proof a computer checks (Lean)", "paper": "a paper", "code": "code", "data": "the example or data itself"}[x]
                           for x in r["check_route"].split(";") if x)
        items.append(f'<li id="{esc(r["result_id"])}"><span class="dim">{esc(text_date(r["announced"]))}</span> '
                     f'<span class="chip">{esc(AI_RESULT_CHECK_WORDS[r["check"]])}</span><br>'
                     f'<b><a href="{esc(r["problem_url"])}">{esc(r["problem"][:1].upper() + r["problem"][1:])}</a></b>: {esc(r["claim"])} '
                     f'(<a href="{esc(r["source_url"])}">the announcement</a>; {esc(r["announced_by"])})<br>'
                     f'<span class="dim"><b>What it covers:</b> {esc(AI_RESULT_SCOPE_WORDS[r["scope"]])}.{since} '
                     f'<b>Why it is here:</b> {AI_RESULT_LISTED_WORDS[r["why_listed"]]}. '
                     f'<b>Made with:</b> {esc(r["ai_system"])}{"" if r["maker"] in r["ai_system"] else ", from " + esc(r["maker"])}. {esc(r["people_part"])} '
                     f'<b>How it can be checked:</b> {esc(routes)}.</span><br>'
                     f'<small class="dim"><b>The check, as of {esc(text_date(r["check_date"]))}:</b> {esc(r["check_note"])} '
                     f'(<a href="{esc(r["check_source"])}">source</a>)</small></li>')
    return (f'<h2 id="results">Results made mainly by AI</h2>\n'
            f'<p>Some of the predictions on this page are about AI finding things people had not, such as new results in mathematics. '
            f'This list records results that their makers say were produced mainly by an AI system, on famous problems that were open before the work began. '
            f'Each entry says how far people outside the company that made the system have checked it, and a result found wrong stays here with that mark.</p>\n'
            f'<p>The list is short on purpose. OpenAI alone has posted <a href="https://github.com/openai/math">hundreds of mathematics papers written by its AI</a>, too many to list or to check here. '
            f'So a problem has to be one that people outside the AI companies had already singled out: one of the <a href="{CLAY}">Millennium Prize Problems</a> of the Clay Mathematics Institute, '
            f'one of the problems on <a href="{SMALE}">Stephen Smale’s list</a> from 1998, or a problem with a prize of a million dollars or more. '
            f'Some large results fall outside that rule, such as OpenAI’s claimed proof of the <a href="https://math.mit.edu/~drew/abc/">abc conjecture</a>.</p>\n'
            f'<p>None of these results is scored. They do not move any part of the singularity test, and a prediction is still judged at its own date, under its own rules. '
            f'The reasons are in <a href="{amendment_url("A57")}">the record of method changes</a>, and the list is also <a href="/data/ai_results.csv">a table</a>.</p>\n'
            f'<ul>{"".join(items)}</ul>\n')


def claims_page(sc, claims, built, commit):
    speakers = {r["speaker_id"]: r for r in read("speakers.csv")}
    words = cs.load_words()
    now = cs.leaders_now(claims, words)
    band = cs.academics_band()
    fresh_claims = esc(cs.freshness(set(cs.LEADERS) | {p["id"] for p in (band["people"] if band else [])}))
    people = {c["speaker_id"] for c in claims}
    order = [sp for sp in LEDGER_ORDER if sp in people]
    name = lambda sp: esc(speakers[sp]["name"])

    def said(x):
        return esc(text_date(x["when"]))

    def words_line(w):
        tr = f' ({esc(w["translation"])})' if w.get("translation") else ""
        return (f'Latest words with no date ({said(w)}): &ldquo;{esc(w["quote"])}&rdquo;{tr} '
                f'(<a href="{esc(w["source_url"])}">the source</a>; {esc(record_text(w["occasion"]))})')

    # What they say now: the chart's rows in its order, then those with no dated forecast of this kind.
    rows = sorted((sp for sp in cs.LEADERS if now[sp]["latest"]), key=lambda sp: (now[sp]["nearest"] is None, now[sp]["nearest"] or 0, sp))
    rows += [sp for sp in cs.LEADERS if not now[sp]["latest"]]
    now_items = []
    for sp in rows:
        n = now[sp]
        parts = []
        if n["latest"]:
            fs = "; ".join(f'<a href="#{esc(c["id"])}">{esc(c["arrives_term"])}, {esc(forecast_years(c))}</a>'
                           + (f" (first said {esc(text_date(c['when']))}, repeated that day)" if str(c["when"]) != n["day"] else "")
                           + (" (reported, not their own words)" if c["source_kind"] == "coverage_only" else "")
                           + (" (added from a tip)" if c.get("from_tip") else "") for c in n["latest"])
            parts.append(f"Latest dated forecast ({esc(text_date(n['day']))}): {fs}.")
        else:
            parts.append("No dated forecast of AGI, superintelligence or AI better than people at most things.")
        w = n["words"]
        if w and (not n["day"] or str(w["when"]) > n["day"]):
            parts.append(words_line(w) + ".")
        a = n["any"]
        if a and a not in n["latest"] and (not n["day"] or str(a["when"]) >= n["day"]):  # only when it is not older
            parts.append(f'Latest dated prediction of any kind ({said(a)}): <a href="#{esc(a["id"])}">{esc(record_text(a["prediction"]))}</a>')
        now_items.append(f'<li><b><a href="{WHO_LINK[sp]}">{name(sp)}</a></b><br>{"<br>".join(parts)}</li>')

    sections = []
    for sp in order:
        items = []
        for c in [c for c in claims if c["speaker_id"] == sp]:
            marks = []
            if c.get("is_goal"):
                marks.append('<span class="chip">a stated goal</span>')
            if c.get("has_probability"):
                marks.append('<span class="chip">a stated chance</span>')
            if c["source_kind"] == "coverage_only":
                marks.append('<span class="chip">reported, not their own words</span>')
            if c.get("from_tip"):
                marks.append('<a class="chip" href="/method/keeping-current/#added-from-a-tip">added from a tip</a>')
            if c.get("restates"):
                marks.append(f'<a class="chip" href="#{esc(c["restates"])}">restates an earlier claim</a>')
            quote = (f'&ldquo;{esc(c["quote"])}&rdquo;' if c.get("quote") else f'<span class="dim">{esc(record_text(c["reported_as"]))}</span>')
            due = f'for {c["due"]}' + (f' (by {prose_date(c["due_date"].isoformat())})' if c.get("due_date") else "") + (f', or as early as {c["due_early"]}' if c.get("due_early") else "")
            note = verdict_note(c)
            items.append(f'<li id="{esc(c["id"])}"><span class="dim">{said(c)}</span> {" ".join(marks)}<br>'
                         f'{quote} (<a href="{esc(c["source_url"])}">the source</a>; {esc(record_text(c["occasion"]))}) &middot; {esc(due)}<br>'
                         f'<span class="dim"><b>What it says:</b> {esc(record_text(c["prediction"]))} <b>What would show it:</b> {esc(record_text(c["bar"]))}</span>'
                         + (f'<br><small class="dim">{note}</small>' if note else "") + '</li>')
        mine = [w for w in words if w["speaker_id"] == sp]
        wl = f'<p class="dim">{words_line(mine[-1])}.</p>' if mine else ""
        who = speakers[sp]
        sections.append(f'<h3 id="{esc(sp)}">{esc(who["name"])}</h3>'
                        f'<p class="dim">{WHO.get(sp) or esc(who["role_summary"].split(";")[0] + ".")}</p>{wl}'
                        f'<ul>{"".join(items)}</ul>')

    # Names first met here link to their pages (the link-what-you-name rule); the lines below link the rest.
    silent = [f'<a href="{WHO_LINK[sp]}">{name(sp)}</a>' for sp in cs.LEADERS if not now[sp]["latest"]]
    nums = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}
    silent_line = (f"{nums.get(len(silent), len(silent))} of them, {', '.join(silent[:-1]) + ' and ' + silent[-1] if len(silent) > 1 else silent[0]}, "
                   f"{'has' if len(silent) == 1 else 'have'} never put a date on it. ") if silent else ""
    lab = [p["name"] for p in band["people"] if p["id"] in cs.WORKED_AT_A_LAB] if band else []
    band_line = (f"Under them, in green, are the {band['n']} long-time thinkers on the panel who don't run AI companies, "
                 f"each once, at their latest dated guess since 2023, counted the same way as the leaders: "
                 + "; ".join((f'<a href="{THINKER_LINK[p["id"]]}">{esc(p["name"])}</a>' if p["id"] in THINKER_LINK else esc(p["name"])) + f" {p['year']}" for p in band["people"]) + ". "
                 + (f"Two of them, {esc(lab[0])} and {esc(lab[1])}, worked at OpenAI earlier in their careers. " if len(lab) == 2 else "")
                 + f"Their middle year is {band['middle']:.0f}. ") if band else ""
    body = f"""<section class="section prose">
<p>I keep this page as one of the tracker's two voices. The home page follows the academics and long-time thinkers who have written about AGI and the singularity for decades; this page follows the people now running the companies that build it, whose dates tend to run ahead of everyone else's. Both are part of the mood of the time. I record what they say, when they said it and where, so it can be read for what they are predicting now and how that has shifted. It is not a scorecard. Where a prediction's date has passed, a small note says what happened, and that is all.</p>

<h2 id="now">What they say now</h2>
<figure class="fig"><a href="/claims-now.png" title="Open the chart full size"><picture><source media="(max-width: 640px)" srcset="/claims-now-phone.png"><img src="/claims-now.png" alt="Each industry leader's most recent dated forecast of AGI, superintelligence or AI better than people at most things, on one timeline, against a band for the academics' dated guesses since 2023"></picture></a>
<figcaption>Each leader's forecasts from the latest day they put a date on AGI, superintelligence or AI better than people at most things, in their own terms. {band_line}The forecasts are in <a href="/data/claims.csv">a table</a>; the academics' guesses are in <a href="/data/statements.csv">another</a>. {fresh_claims}</figcaption></figure>
<p>Each of them uses their own words for what is coming: AGI, superintelligence, "a country of geniuses in a data center", AI better than people at most things. They do not mean the same thing, so the line beside each name gives their term. {silent_line}For anyone who has spoken on when since their last dated forecast, or who has never given one, their latest words with no date are given too, quoted and dated, and never drawn.</p>
<ul class="claims-now">{"".join(now_items)}</ul>

<h2 id="moved">How their dates have moved</h2>
<figure class="fig"><a href="/claims-moved.png" title="Open the chart full size"><picture><source media="(max-width: 640px)" srcset="/claims-moved-phone.png"><img src="/claims-moved.png" alt="Each industry leader's dated forecasts since 2023, placed at the day each was said and the year it named"></picture></a>
<figcaption>Every dated forecast of this kind since 2023, one panel per leader. Earlier ones are in each person's list below. The same view for the panel of experts, academics and builders together, is the <a href="/#belief">frontier-voices chart</a> on the home page. {fresh_claims}</figcaption></figure>

<h2 id="who">Who is on this page</h2>
<p>The industry's figureheads: the head, founder-leader or chair of a company that builds the most advanced AI models or the chips they are trained on, or that company's named chief scientist. A prediction counts only if it was made while the person held that role. Twelve of them are on the site's fixed list of experts; three, Mark Zuckerberg, Sundar Pichai and Satya Nadella, are not, and they appear on this page only, never in the record of what experts expect.</p>
<p>A prediction gets in if the person is one of these figureheads at the time, the words look forward, the words carry a date or a length of time, and there is a record of them being said. Their latest words with no date are kept separately, as words only. Every search behind this page is in <a href="/data/search_log.csv">the search log</a>, and the rules are in <a href="/method/leaders/">how the predictions are recorded</a>.</p>

<h2 id="all">Everything they have predicted with a date</h2>
<p>Each prediction gives the day it was said and the year it names. A prediction whose date is still to come carries no note, unless its words name nothing an outsider could check.</p>
{"".join(sections)}

{ai_results_section()}
<h2 id="notes">About the notes</h2>
<p>Each prediction carries the test that would show it, written when it was entered and never changed afterwards, and a small note once its date has passed: whether it came true, shown by a dated public record, or did not, and which way. A prediction whose words name nothing anyone outside could check says so. To argue with a note, use <a href="/disagree/">the disagree page</a>.</p>
</section>"""
    out = SITE / "claims"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(shell(f"Claims | {SITE_TITLE}", "What the people who run the AI companies say is coming, in their own words, set beside the academics.",
                                          body, built, commit, canonical_path="/claims/", eyebrow="Claims", active="/claims/",
                                          h1="What the industry's leaders predict",
                                          lede="When the people building AI expect it to match or pass us, in their own words and dated, beside the academics who have watched the question for decades."), encoding="utf-8")
    claims_csv(load_claims(all_claims=True))
    named = [sp for sp in cs.LEADERS if now[sp]["nearest"] is not None]
    drawn_people = [sp for sp in cs.LEADERS if now[sp]["latest"]]
    return dict(claims=len(claims), people=len(people), page=f"{SITE_URL}/claims/", table=f"{SITE_URL}/data/claims.csv",
                academics=band,
                ahead_of_academics=sum(1 for sp in named if band and now[sp]["nearest"] < band["middle"]) if band else None,
                leaders_with_a_date=len(drawn_people),
                now={sp: dict(said=now[sp]["day"], nearest=now[sp]["nearest"],
                              forecasts=[dict(id=c["id"], arrives=c["arrives"], term=c["arrives_term"], form=c["form"],
                                              early=c.get("due_early"), year=c["due"]) for c in now[sp]["latest"]],
                              undated_words=(dict(id=now[sp]["words"]["id"], said=str(now[sp]["words"]["when"])) if now[sp]["words"] else None))
                     for sp in cs.LEADERS})


# ----------------------------------------------------------------------------- html
# The plain name of what each amendment a news post names is about, for the line under the post.
RECORD_NAMES = {"A24": "what replaces METR's measure", "A52": "how the pace part is measured now", "A25": "how the headline is worked out",
                "A26": "why statements about today's systems are always kept",
                "A27": "how the ledger works", "A28": "how the panel's statements are sorted",
                "A29": "how tips are taken in", "A30": "who the ledger covers", "A31": "what the ledger is for",
                "A57": "how results made mainly by AI are listed"}
# Where each of those links: the part of a method page that gives the rule as it stands. An amendment with no
# page of its own links its entry in the changelog, which stays in the repository (2026-12-11).
RECORD_PAGES = {"A24": "/method/singularity-test/#if-a-measure-stops", "A52": "/method/singularity-test/#if-a-measure-stops", "A25": "/method/singularity-test/#how-far-along-each-part-is",
                "A26": "/method/keeping-current/#busy-years", "A27": "/method/leaders/",
                "A28": "/method/statements/#how-each-statement-is-sorted", "A29": "/method/keeping-current/#statements-i-send-in",
                "A30": "/method/leaders/#whose-predictions", "A31": "/method/leaders/"}


def amendment_url(aid):
    """The address of one amendment's entry in docs/amendments.md in the repository, at the anchor GitHub gives
    its heading ("### A24. Successor to ..." becomes #a24-successor-to-...)."""
    text = (DOCS / "amendments.md").read_text(encoding="utf-8")
    m = re.search(rf"^### ({re.escape(aid)}\..*)$", text, re.M)
    if not m:
        return AMENDMENTS_URL
    anchor = re.sub(r"[^\w\- ]", "", m.group(1).strip().lower()).replace(" ", "-")
    return f"{AMENDMENTS_URL}#{anchor}"


def record_url(rid):
    return RECORD_PAGES.get(rid) or amendment_url(rid)


def esc(s):
    return html.escape(str(s), quote=True)


def table(headers, rows):
    out = ['<table class="data"><thead><tr>' + "".join(f"<th>{esc(h)}</th>" for h in headers) + "</tr></thead><tbody>"]
    for r in rows:
        out.append("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>")
    out.append("</tbody></table>")
    return "\n".join(out)


def link(url, row_id):
    """A source link in a table: the word "source", with the data row's id kept in the hover text."""
    return f'<a href="{esc(url)}" title="row {esc(row_id)}">source</a>'


def gauge_bar(g):
    if g is None:
        return '<div class="bar none"><span>not yet measurable</span></div>'
    return f'<div class="bar"><i style="width:{g*100:.0f}%"></i><span>{g*100:.0f}% of the way to its line</span></div>'


MARKET_PAGES = {"hh2bXhwKDTioZ7KtGKfC": "https://manifold.markets/RemNi/will-we-get-agi-before-2030"}


def market_page(api_url):
    """The reader-facing page for a betting market whose number was read from its API."""
    for cid, page in MARKET_PAGES.items():
        if cid in api_url:
            return page
    return api_url


def expert_dates(since=2023):
    """Each traced expert's latest dated statement since `since` (A54, as the claims page counts) giving a year for AGI (a machine matching people at
    thinking work: target broad_competence), where the statement accepts, hedges or conditions it.
    Returns (median year, low, high, [(name, year, date, url)])."""
    speakers = {r["speaker_id"]: r["name"] for r in read("speakers.csv")}
    panel = cs.panel(read("speakers.csv"))  # the experts' dates come from the panel only, never the ledger-only list (A30)
    latest = {}
    for r in read("statements.csv"):  # tip rows count like any other (A32)
        if r["speaker_id"] not in panel:
            continue
        if r["target_capability"] != "broad_competence" or not r.get("timeline_year"):
            continue
        if r["endorsement"] not in ("accepts", "uncertain", "conditional") or int(r["date"][:4]) < since:
            continue
        if r["speaker_id"] not in latest or r["date"] > latest[r["speaker_id"]]["date"]:
            latest[r["speaker_id"]] = r
    rows = sorted(((speakers.get(k, k), int(v["timeline_year"]), v["date"], v["source_url"]) for k, v in latest.items()), key=lambda x: x[1])
    years = [y for _, y, _, _ in rows]
    med = (years[len(years) // 2] if len(years) % 2 else round((years[len(years) // 2 - 1] + years[len(years) // 2]) / 2))
    return med, years[0], years[-1], rows


NEWS_ON_HOME = 3
NEWS_MIN_POSTS = 1


def side_news():
    """The latest news, on the right of the first screen under the "When?" card (the tracker family's
    home-page panel, first built on The Belt Equation on 2026-11-14; both layouts considered are drawn
    in sentient-horizons/design/proposals/home-latest-news-2026-11-14.md). Titles and links only: the
    three newest posts, newest first, read from the same files as the News page. The pinned start-here
    post is not one of the three; it gets its own line underneath. One dated post is enough to show
    the panel: its date tells the reader how fresh it is."""
    posts = []
    for src in sorted((DOCS / "news").glob("*.md")):
        fm, _ = news_frontmatter(src.read_text(encoding="utf-8"))
        posts.append({"slug": src.stem, "fm": fm})
    posts.sort(key=lambda p: (p["fm"].get("date", ""), p["slug"]), reverse=True)
    opener = next((p for p in posts if p["fm"].get("kind") == "start-here"), None)
    dated = [p for p in posts if p["fm"].get("kind") != "start-here"]
    if len(dated) < NEWS_MIN_POSTS:
        return ""
    items = "".join(
        f'<li><p class="side-news-meta"><time datetime="{p["fm"]["date"]}">{long_date(p["fm"]["date"])}</time>'
        f'<span class="kind">{esc(NEWS_KINDS.get(p["fm"].get("kind"), ""))}</span></p>'
        f'<a class="side-news-title" href="/news/{p["slug"]}/">{esc(p["fm"]["title"])}</a></li>' for p in dated[:NEWS_ON_HOME])
    foot = f'<p class="side-news-foot">New here? <a href="/news/{opener["slug"]}/">Start with where the test stands</a>.</p>' if opener else ""
    return ('<aside class="side-news" aria-labelledby="side-news-title"><div class="side-news-head"><h2 id="side-news-title">Latest news</h2>'
            f'<a href="/news/">All news</a></div><ul class="side-news-list">{items}</ul>{foot}</aside>')


def landing(sc, b_pts, mani, aggregates, built, commit, ytl):
    """The first screen: the answer, the four conditions, the experts' date."""
    A, C, D = sc["A"], sc["C"], sc["D"]
    answer = {"not entered": "Not yet.", "approaching": "Getting close.",
              "mark crossed, under persistence test": "Crossing now.", "entered": "Yes."}[sc["status"]]
    conds = [
        ("A", "AI is getting better faster and faster", A.get("gauge"),
         f"How long a job the best AI can do by itself has been doubling every {A['reading']:.0f} days, estimated from a score that Epoch AI, a research group, gives each new system. It would count at {A['t_star']:.0f} days and still speeding up."),
        ("B", "Nobody can predict AI progress any more", None,
         "Cannot be scored yet: that needs a record of old predictions set against what actually happened, and it has not been built."),
        ("C", "AI now does most of the work of improving AI", C.get("gauge"),
         f"Anthropic, an AI company, says its own AI leads {C['reading']*100:.0f}% of its AI research. It would count at half. Only the company can check that."),
        ("D", "The world's economy grows ten times faster than it ever has", D.get("gauge"),
         f"The world's economy grew {D['reading']:.1f}% in {D['year']}. It would count at {D['g_star']:.0f}% in a year."),
    ]
    rows = "".join(f'<div class="cond"><span class="k">{k}</span><span class="n">{esc(n)}</span>{gauge_bar(g)}<span class="d">{esc(d)}</span></div>' for k, n, g, d in conds)
    share_names = {"A": "Pace", "B": "Forecasts", "C": "AI doing the research", "D": "Economy"}
    share_rows = [(share_names[k], f"{round(sc[k]['gauge'] * 100)}%" if sc[k].get("measurable") else "unmeasured") for k in "ABCD"]
    latest = b_pts[-1]
    med, lo, hi, ex_rows = expert_dates()
    hlmi10 = next((int(float(r["value"])) for r in aggregates if r["aggregate_id"] == f"aiimpacts-{latest['date'].year}-hlmi10"), "")
    faol = next((int(float(r["value"])) for r in aggregates if r["aggregate_id"] == f"aiimpacts-{latest['date'].year}-faol50"), "")
    m = mani[-1] if mani else None
    market = (f' People betting on Manifold put the odds of AGI before 2030 at <a href="{esc(market_page(m["source_url"]))}">{float(m["value"])*100:.0f}%</a>.' if m else "")
    return f"""<section class="land">
<div>
<p class="eyebrow">{esc(HEADLINE_QUESTION)}</p>
<p class="answer">{esc(sc["headline"])}</p>
<p class="kicker">{esc(sc["headline_label"])}</p>
<p class="shares">{" · ".join(f"{esc(n)} {v}" for n, v in share_rows)}</p>
<p class="shares">{esc(ytl["_sentence"])}</p>
<p class="eyebrow eyebrow-verdict">Are we in the singularity?</p>
<h1><span class="verdict">{answer}</span> Four things would all have to be true, and stay true for a year. Today none of them is.</h1>
<p class="lede">The singularity is the idea that machines will one day get smarter so quickly that the world changes faster than anyone can keep up with. The step before it is artificial general intelligence, or AGI: a machine that can do most of the thinking work a person can. This site checks whether the singularity has started, and records when people expect AGI.</p>
<p class="fresh">One of several projects by John Andrew Fredrickson on three questions: which minds exist in the universe today, how far can they go, and how should we act as new ones appear? This one asks how close machines are to doing most of the thinking work a person can. <a href="/about/#fits">See how the projects fit together.</a></p>
<div class="first-signup">{signup()}</div>
<p class="kicker">The four pillars of the singularity</p>
<div class="conds">{rows}</div>
<p class="fresh">Each bar shows how far that measure has come since {sc['reference_year']} toward the line where it would count.</p>
<p class="fresh">Scored {long_date(built)} from public numbers. <a href="{AMENDMENTS_URL}">Track the changes here.</a></p>
</div>
<div class="land-side">
<aside class="card">
<p class="ch-big">When?</p>
<p class="ch">It depends what you mean by AGI</p>
<p class="big">about {med}</p>
<p class="what"><b>Machines match people at thinking and digital work.</b> The middle of the latest dates from the {len(ex_rows)} experts on the panel who have given one since 2023 ({lo} to {hi}).{market}</p>
<div class="ladder">
<div><b>{int(latest['m'])}</b><span><b>Every task, better and cheaper than a human worker.</b> Even odds, from {latest['n'] or 'AI researchers'} in the <a href="{esc(latest['url'])}">largest survey</a> ({latest['date'].year}); one-in-ten odds by {hlmi10}. {int(b_pts[0]['m']) - int(latest['m'])} years closer than the {b_pts[0]['date'].year} survey said.</span></div>
<div><b>{faol}</b><span><b>All human work could be automated.</b> Even odds, same survey. Factories and hospitals move far more slowly than software.</span></div>
</div>
{agi_line_note()}
<p class="foot"><a href="#belief">The full record is below.</a></p>
</aside>
{side_news()}
</div>
</section>"""


def signup():
    """The email signup, on the home page and at the end of every news post (2026-12-22). The Sentient
    Horizons newsletter is the one list for the whole family of sites. A plain form that posts straight to
    the newsletter service, so no key lives here; the service sends an email the reader must confirm, and
    records which page a signup came from."""
    base = "https://buttondown.com"
    return (f'<aside class="follow" aria-labelledby="follow-title"><h2 class="follow-label" id="follow-title">Get the news by email</h2>'
            f'<p>News from the AGI Zeitgeist goes out in the <a href="https://sentient-horizons.com/">Sentient Horizons</a> newsletter, '
            f'along with new essays and news from the sister sites.</p>'
            f'<form action="{base}/api/emails/embed-subscribe/sentienthorizons" method="post" target="popupwindow" '
            f"""onsubmit="window.open('{base}/sentienthorizons', 'popupwindow')">"""
            f'<input type="email" name="email" placeholder="you@example.com" required autocomplete="email" aria-label="Email address">'
            f'<button class="btn" type="submit">Subscribe</button></form></aside>')


def agi_line_note():
    """The home page's short reading of the line for AGI, from the latest filed reading in its thresholds file."""
    av = json.loads(AGI_LINE.read_text())["availability"]
    key = max(k for k in av if k.startswith("reading_"))
    r = av[key]
    when = long_date(key.removeprefix("reading_").replace("_", "-"))
    return (f'<div class="line-note"><p class="ch">A line for AGI, drawn in advance</p>'
            f'<p class="what"><b>Has one AI system become generally intelligent? Not yet.</b> '
            f'The line reads three things at once, and only one of them can be measured today. On that one, the best system on '
            f'<a href="https://arcprize.org/leaderboard">ARC-AGI-3</a>, {esc(r["best_system"])}, scored {r["score_percent"]:.0f}% as of {when}, '
            f'against a line of {av["threshold_percent"]}%. <a href="/method/agi-line/">How the line for AGI works.</a></p></div>')


def rail(sc, built, commit):
    names = {"A": "Pace", "B": "Forecasts", "C": "AI doing research", "D": "Economy"}
    rows = []
    for k in "ABCD":
        g = sc[k].get("gauge") if sc[k].get("measurable") else None
        bar = gauge_bar(g)
        val = "not yet measurable" if g is None else f"{g:.2f} of 1"
        rows.append(f'<span class="k">{k}</span>{bar}<span class="v">{esc(names[k])}: {val}</span>')
    progress = ("at most " if sc["progress_is_upper_bound"] else "") + f"{sc['progress']:.2f}"
    toc = [("#belief", "The current zeitgeist", ""), ("#singularity", "Are we in the singularity?", ""),
           ("#leg-a", "A. The pace", "d3"), ("#leg-b", "B. Forecasts", "d3"), ("#leg-c", "C. AI doing research", "d3"), ("#leg-d", "D. The economy", "d3"),
           ("#owed", "Not finished yet", "d3"), ("/about/#method", "Method and data", "")]
    toc_html = "".join(f'<a href="{h}" class="{c}">{esc(t)}</a>' for h, t, c in toc)
    return f"""<aside class="rail">
<h4>On this page</h4>
<nav class="toc">{toc_html}</nav>
<h4 class="rail-sec">Use the data</h4>
<p class="use"><a href="/data/">Download every table</a> (free to reuse with credit) · <a href="/about/#cite">How to cite</a> · <a href="/data/">What each file holds</a></p>
</aside>"""


def build_html(a_pts, a_series, a_extra, b_pts, b_steps, mani, c_pts, d_pts, sc, built, commit, robots=()):
    eci = a_extra["eci"]
    latest = eci[-1]
    last_step = b_steps[-1]
    A, B, C, D = sc["A"], sc["B"], sc["C"], sc["D"]
    lead = C["row"]

    a_rows = [[p["date"].isoformat(), esc(p["name"]),
               f"{p['value']/60:.1f} h" if p["value"] >= 60 else f"{p['value']:.1f} min",
               f"{p['lo']/60:.1f} to {p['hi']/60:.1f} h" if p["hi"] >= 60 else f"{p['lo']:.1f} to {p['hi']:.1f} min",
               "yes" if p["frontier"] else "", "past 16 h" if p["over16"] else "",
               link(p["url"], p["id"])] for p in a_pts]
    dt_rows = [[s["date"].isoformat(), "METR" if s["source"] == "METR" else "Epoch's index", f"{s['days']:.0f}", s["n"],
                "yes" if s["over16"] else "", "yes" if s["scored"] else ""]
               for s in sorted(a_extra["metr_series"] + a_extra["eci_series"], key=lambda s: (s["date"], s["source"]))]
    eci_rows = [[q["date"].isoformat(), esc(q["name"]), f"{q['value']:.1f}", f"{q['minutes'] / 60:.1f} h" if q["minutes"] >= 60 else f"{q['minutes']:.1f} min",
                 link(q["url"], q["id"])] for q in eci]
    chk_rows = [[c["date"].isoformat(), esc(c["name"]), f"{c['value'] / 60:.1f} h" if c["value"] >= 60 else f"{c['value']:.1f} min",
                 f"{c['lo'] / 60:,.0f} to {c['hi'] / 60:,.0f} h" if c["lo"] >= 60 else f"{c['lo']:.0f} min to {c['hi'] / 60:,.0f} h",
                 "yes" if c["frontier"] else "", link(c["url"], c["id"])] for c in a_extra["check"]]
    # The overlap at the join, and METR's pooled-task fit set beside the index over the same stretch.
    join = a_extra["join"]
    at_join_m = [w for w in a_extra["metr_series"] if w["date"] <= join and not w["over16"]][-1]
    at_join_e = [w for w in a_extra["eci_series"] if w["date"] <= join][-1]
    # Each scorable METR window beside the index window that ended most recently on or before it.
    pairs = [(m, [e for e in a_extra["eci_series"] if e["date"] <= m["date"]][-1]) for m in a_extra["metr_series"]
             if m["date"] <= join and not m["over16"] and any(e["date"] <= m["date"] for e in a_extra["eci_series"])]
    ratios = [e["days"] / m["days"] for m, e in pairs]
    cf = a_extra["check_fit"]
    check_text = ""
    if cf:
        span = [q for q in eci if cf["frm"] <= q["date"] <= cf["to"]]
        xs = [year_frac(q["date"]) for q in span]; ys = [q["value"] for q in span]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        same_span = 365.25 * a_extra["ppd"] / (sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs))
        top = max((c for c in a_extra["check"] if c["frontier"]), key=lambda c: c["value"])
        check_text = (f'<p><strong>A check, not scored.</strong> On November 20th, 2026, METR published <a href="{esc(cf["url"])}">a harder set of 36 tasks</a>, '
                      f'scored together with its old ones. On the two sets pooled, METR finds the job length doubled about every {cf["days"]:.0f} days between '
                      f'{text_date(cf["frm"].isoformat())} and {text_date(cf["to"].isoformat())} (its likely range is {cf["lo"]:.0f} to {cf["hi"]:.0f} days); over the same '
                      f'stretch, the index gives {same_span:.0f} days. The best system METR measured on the pooled tasks, {esc(top["name"])}, gets right half the time a job of '
                      f'about {top["value"] / 60:.0f} hours, with a likely range of {top["lo"] / 60:.0f} to {top["hi"] / 60:,.0f} hours. METR gives one figure for the whole stretch, '
                      f'not one for each year, so it cannot be scored the way this part is; it is shown so that a disagreement between METR\'s newer measure and the index would be seen.</p>')
    b_rows = [[p["date"].isoformat(), int(p["m"]), f"{p['remaining']:.1f}", link(p["url"], p["id"])] for p in b_pts]
    step_rows = [[f"{s['frm']['date'].year} to {s['to']['date'].year}", f"{s['years']:.1f}", f"{s['change']:+.1f}", f"{s['pull_in']:+.1f}"] for s in b_steps]
    mani_rows = [[r["date"], f"{float(r['value'])*100:.0f}%", link(market_page(r["source_url"]), r["aggregate_id"])] for r in mani]
    c_rows = [[p["date"].isoformat(), esc(p["measure"]), f"{int(p['value'])}%" + (f" ({p['bound']})" if p["bound"] else ""), link(p["url"], p["id"])] for p in c_pts]
    r_rows = [[esc(r["date"]), esc(r["measure"]), f"{r['value']:,.0f}", esc(r["kind"]), link(r["url"], r["id"])] for r in robots]
    d_rows = [[q["year"], f"{q['growth']:.2f}%", f"{q['doubling']:.1f}" if q["doubling"] else "none (output fell)", link(q["url"], q["id"])] for q in reversed(d_pts)]

    progress_word = "at most " if sc["progress_is_upper_bound"] else ""
    status_line = {
        "not entered": "Not entered.",
        "approaching": "Approaching: every gauge is above one half.",
        "mark crossed, under persistence test": "Mark crossed; the four-quarter persistence count is running.",
    }[sc["status"]]

    ytl = years_to_line(a_series, c_pts, d_pts, sc, a_extra["metr_series"] + a_extra["eci_series"])
    _panel = cs.panel(read("speakers.csv"))  # the ledger-only list (A30) is never counted as the panel
    _stmts = [r for r in read("statements.csv") if r["speaker_id"] in _panel]
    n_panel, n_statements = len({r["speaker_id"] for r in _stmts}), len(_stmts)
    cl = _CLAIMS
    # About the present, never a total of verdicts (amendment A31; John, 2026-10-19). The same figures as
    # the claims page's first chart.
    claims_line = (f'Of the {cl["leaders_with_a_date"]} industry leaders who have put a date on AGI or something beyond it, {cl["ahead_of_academics"]} now name a year '
                   f'before the middle year of the latest guesses by the panel\'s long-time thinkers who don\'t run AI companies, {cl["academics"]["middle"]:.0f}, each person counted once. What each of them says now, in their own words, '
                   f'is on <a href="/claims/">the claims page</a>. ' + esc(cs.freshness(set(cs.LEADERS) | {p["id"] for p in cl["academics"]["people"]}))) if cl.get("academics") else ""
    # The same reading as the frontier-voices chart's title (charts.frontier_reading), so the two agree.
    from charts import EXPERT_POINTS, frontier_reading, frontier_rows
    fr = frontier_reading()
    ab = cs.academics_band()
    # Every chart or headline that compares people says how recently each of them was searched (A32, item 3).
    fresh_experts = esc(cs.freshness({pid for pid, _, _ in EXPERT_POINTS}))
    fresh_frontier = esc(cs.freshness({r["speaker"] for r in frontier_rows()}))
    fresh_claims = esc(cs.freshness(set(cs.LEADERS) | {p["id"] for p in (ab["people"] if ab else [])}))
    if fr["enough"] and fr["builders_now"] and fr["others_now"]:
        b, o, t = fr["builders_now"], fr["others_now"], fr["others_then"]
        frontier_line = (f"the people building these systems have named about the same year all along, about {b:.0f}, and the people studying them have come down to meet it."
                         if abs(o - b) <= 3 else
                         f"the people building these systems have named about {b:.0f} all along, and the people studying them have come down from {'2100 or later' if t and t >= 2100 else f'about {t:.0f}'} in their earliest guesses to about {o:.0f} across all their guesses since 2023, most of the way but not all."
                         + (f" (Counted once each, at their latest guess, as the claims page counts them, the people studying it have a middle year of {ab['middle']:.0f}.)" if ab and round(ab["middle"]) != round(o) else ""))
    else:
        frontier_line = "too few dated guesses on one side yet to compare the people building these systems with the people studying them."
    body = f"""{landing(sc, b_pts, mani, _AGG, built, commit, ytl)}
<div class="with-rail"><div>
<section class="section prose" id="belief">
<h2>The current zeitgeist</h2>
<p>"Zeitgeist" is a German word for the mood of a time: what people are saying and what they expect. This part of the site records what well-known experts, surveys of researchers, opinion polls, betting markets and online forums have said since 2005 about AGI. Every quote carries its date and a link to where it was said.</p>
<p>It follows two voices. One is the academics and long-time thinkers who have written about AGI and the singularity for decades. The other is the people now running the companies that build it, whose dates have tended to run ahead of everyone else's. Both are part of the mood of the time. The site keeps both, says what each is saying now, how far apart they are and how both have moved, and scores neither. The industry's leaders have <a href="/claims/">a page of their own</a>. What the wider public thinks is read through the opinion polls and surveys beside the two voices; it is not a voice of its own.</p>
<p>So what have the two voices said, and what do the surveys, polls and forums around them show? Five things stand out so far.</p>
<p>First, the doubters have moved. Geoffrey Hinton, a computer scientist whose work underlies today's AI, said "no sooner than 2070" in 2015 and "between five and 20 years" in 2025. Gary Marcus, a psychologist and the best-known critic of today's AI, said "at least thirty or fifty years" in 2016 and "10-25 years" in 2025. Ray Kurzweil has said 2029 the whole time. This is where the "about 2030" at the top of the page comes from.</p>

<figure class="fig"><a href="zeitgeist-experts.png" title="Open the chart full size"><img src="zeitgeist-experts.png" alt="Each of five experts' earliest and latest guess at when machines will match people at most thinking work"></a>
<figcaption>Only guesses in the person's own words are shown, not a reporter's summary of them. Every guess, with its quote and a link to where it was said, is in <a href="/data/statements.csv">a table</a>. {fresh_experts}</figcaption></figure>

<p>Second, and this is a reading of the same rows rather than a new measure: {frontier_line} The chart below takes every dated guess by a panel member for machines matching people at most thinking work and draws apart the people tagged as having led, founded or done senior research at a company that builds frontier systems, and the industry leaders who run one, from the rest: the academics, the critics and the philosophers. Both are part of the zeitgeist: the builders see the work up close and have tended to name early years, and the academics have watched the question for decades. The chart shows whether the two groups differ and whether the gap moves; it does not say which group is right.</p>

<figure class="fig"><a href="zeitgeist-frontier.png" title="Open the chart full size"><img src="zeitgeist-frontier.png" alt="Every dated guess by a panel member for when machines will match people at most thinking work, from 2005 to 2026, with the people who build frontier AI systems drawn apart from the people who study them, and each group's median by year"></a>
<figcaption>One dot per dated guess; the lines join each group's median for years with two or more guesses. Who counts as a builder is the frontier-lab tag in <a href="/data/speakers.csv">the speakers table</a>, with the dates that justify it, together with the fifteen industry leaders on <a href="/claims/">the claims page</a>, so that Jensen Huang, who runs Nvidia, is drawn among the builders. The numbers are in <a href="/data/statements.csv">a table</a>. {fresh_frontier}</figcaption></figure>

<p>Third, AI researchers have moved too, more slowly, and how far depends on the question. In the largest repeated survey of researchers, the year they give an even chance that machines could do every task better and more cheaply than people came 14 years closer between 2016 and 2023, to 2047. Asked when machines could do every job that way, they say 2116.</p>

<figure class="fig"><a href="zeitgeist-researchers.png" title="Open the chart full size"><img src="zeitgeist-researchers.png" alt="AI researchers' even-chance year for machines doing every task and every job, in surveys from 2016, 2022 and 2023"></a>
<figcaption>Two different groups of researchers answered the two questions in each survey. The numbers are in <a href="/data/aggregates.csv">a table</a>.</figcaption></figure>

<p>Fourth, ordinary people have started paying attention. Google searches for artificial general intelligence were flat for fifteen years and have climbed steeply since 2023, and in polls since 2023 about half of American adults say they are more concerned than excited about the growing use of AI in daily life.</p>

<figure class="fig"><a href="zeitgeist-search.png" title="Open the chart full size"><img src="zeitgeist-search.png" alt="Worldwide Google searches for artificial general intelligence and for the singularity, each year from 2005 to 2026"></a>
<figcaption>Google reports searches on its own scale rather than as counts. The numbers, and the polls, are in <a href="/data/aggregates.csv">a table</a>.</figcaption></figure>

<p>Fifth, almost no one says the machine has arrived, not even on r/singularity, a forum on the website Reddit for people who expect it.</p>

<figure class="fig"><a href="zeitgeist-forum.png" title="Open the chart full size"><img src="zeitgeist-forum.png" alt="The most popular posts on the r/singularity forum every three months from late 2024 to 2026, by what each mainly says"></a>
<figcaption>One forum, not the public. The numbers are in <a href="vanguard-pilot-r-singularity.csv">a table</a>.</figcaption></figure>

<p>This rests on the {n_panel} people on the expert panel, each traced year by year from their first public statement on AGI ({n_statements} statements in all, every search written down), {len(b_pts)} waves of the largest survey of AI researchers, opinion polls, betting markets and one online forum. A weekly reading adds what is new.</p>
<p>{claims_line}</p>
<p>Expecting it soon is not the same as it happening. Whether the singularity has actually begun is the test below.</p>
</section>

<section class="section prose" id="singularity">
<h2>Are we in the singularity?</h2>
<p>The number at the top of the page is the average, across the parts that can be measured, of how far each is from its starting point toward its line, and the words beneath it give each part's share and when each would cross on its current trend; the test's own single progress number is stricter, the weakest part's share, today {"at most " if sc["progress_is_upper_bound"] else ""}{round(sc["progress"] * 100)}% (the {({"A": "pace", "B": "forecasts", "C": "AI-research share", "D": "economy"})[sc["bottleneck"]]}). The answer itself comes from a test with four parts. The singularity has been described in three classic ways: machines getting better faster and faster, machines doing the work of making machines better, and change so fast that nobody can predict what comes next. Each alone gives false alarms. A fast decade in any industry looks like the first; a company's claim that its AI does its own research cannot be checked from outside; and every new technology makes old forecasts look foolish, the internet included. So the test asks for all three at once, plus a fourth that people outside the AI world measure: whether the world's economy has changed gear. Each part has a line where it would count, fixed before anyone looked at the numbers. The full rules are in <a href="/method/singularity-test/">how the singularity test works</a>.</p>

<h3 id="leg-a">A. Is AI getting better faster and faster?</h3>
<p><em>The idea, from the inventor Ray Kurzweil: AI gets better faster and faster, so the time it takes to double is itself shrinking.</em></p>
<p>The measure is how long a job the best AI can finish on its own, counted in the time a skilled person needs for the same job. It first came from METR, a research group that tests AI systems: METR gives each new system computer-programming jobs of known length, from seconds to days of a skilled person's time, and finds the longest it gets right half the time. In September 2026 METR stopped updating that series, and its tasks could not measure past 16 hours, a length the best system had already passed. So since December 20th, 2026, this part has been scored from the <a href="https://epoch.ai/eci">Epoch Capabilities Index</a>, a score that <a href="https://epoch.ai/">Epoch AI</a>, a research group that collects data on AI, works out for each new system from its results on many tests at once. The index has no top to its scale. For the {a_extra['conversion_systems']} systems measured by both, every {a_extra['ppd']:g} points on the index went with one doubling of METR's job length, and that line, fixed on the day of the switch and never refitted, puts the index on METR's scale. Across the {len(pairs)} yearly figures both give, the index's figure runs from {100 * (1 - min(ratios)):.0f}% quicker than METR's to {100 * (max(ratios) - 1):.0f}% slower. The two come closest at the join: over the year to {text_date(at_join_e['date'].isoformat())} the index gives a doubling every {at_join_e['days']:.0f} days, and METR, over the year to {text_date(at_join_m['date'].isoformat())}, two months later, {at_join_m['days']:.0f} days. After that the figures are test scores translated into job length, not jobs anyone timed. <a href="{amendment_url('A52')}">The switch</a> follows the rule for replacing a measure that was <a href="/method/singularity-test/#if-a-measure-stops">written before the series stopped</a>: the replacement ran alongside the old measure, the stretch where both run is published, and the change is a dated entry in the changelog, so a swap cannot move the line or the starting point. I chose it knowing the index read higher than METR's last figure.</p>
<p>That length has been doubling every few months. Steady doubling is fast, but it is not a singularity: for this part to count, the doubling itself has to keep getting quicker, down to {A['t_star']:.0f} days. Over the year to {A['date'].strftime('%B %Y')} it took {A['reading']:.0f} days; in {sc['reference_year']} it took {A['t_ref']:.0f}. The rules also ask for it to have got quicker two readings in a row, which today it {"has" if A['falling'] else "has not"}. {esc(ytl.get("A", ""))}</p>
{check_text}
<figure class="fig"><a href="leg-a-time-horizon.png" title="Open the chart full size"><img src="leg-a-time-horizon.png" alt="The longest programming job the best AI system gets right half the time, from 2019 to 2026, measured by METR and estimated from Epoch's index, and how many days that length took to double"></a>
<figcaption>Blue: METR's measurements; filled dots were the best system on the day they came out, hollow dots were not. Orange: Epoch's index for the best system at the time, put on METR's scale. Green: METR's harder pooled tasks, a check. In the lower chart the filled points are the ones scored, METR's up to {text_date(join.isoformat())} and the index's after it; the hollow ones are shown for the stretch where both run, or include a METR reading past 16 hours, which METR says its tasks cannot measure reliably. The latest best system on the index is {esc(latest['name'])}, {latest['date'].strftime('%B %Y')}, which the line puts at a job of about {latest['minutes']/60:.0f} hours, far beyond the lengths it was fitted on (up to about 12 hours). The numbers are in <a href="leg-a-doubling-time.csv">a table</a>.</figcaption></figure>
<details><summary>Every system measured, and every twelve-month window</summary>
<p>METR's measurements ({len(a_pts)} systems):</p>
{table(["came out", "system", "longest job it gets right half the time", "likely range", "best at the time", "", "source"], a_rows)}
<p>Epoch's index, the best system at the time ({len(eci)} systems), from Epoch AI under the <a href="https://creativecommons.org/licenses/by/4.0/">CC BY 4.0 license</a>:</p>
{table(["came out", "system", "index", "on METR's scale", "source"], eci_rows)}
<p>Every twelve-month window:</p>
{table(["window ends", "from", "days to double", "systems in the window", "includes a METR reading past 16 hours", "scored"], dt_rows)}
<p>METR's harder pooled tasks, a check, not scored:</p>
{table(["came out", "system", "longest job it gets right half the time", "likely range", "best at the time", "source"], chk_rows)}
</details>

<h3 id="leg-b">B. Has AI become impossible to predict?</h3>
<p><em>The idea, from the writer Vernor Vinge: past some point nobody can predict what comes next, and it can only be confirmed after the fact. A post on an online forum put it this way: "Any prediction made now about the next five years will look stupid in retrospect."</em></p>
<p>This part cannot be scored yet. Scoring it needs old predictions of the measure in part A set against what then happened, to see how far ahead forecasts still beat the simplest guess, that the trend carries on. Nobody has collected that record, and it can only be scored once the predicted dates have passed. The nearest evidence is the surveys of AI researchers in the section above. If their forecasts had been right, the year they expect would have stood still while time passed. Instead it jumped closer: between {last_step['frm']['date'].year} and {last_step['to']['date'].year}, about {abs(last_step['change']):.0f} years of expected waiting disappeared in {last_step['years']:.1f} years. Forecasts that keep being wrong in the same direction, too slow, are what this part looks for, but surveys about a distant year are only a hint, not the score.</p>
<details><summary>The surveys, the steps between them, and the betting odds for comparison</summary>
{table(["survey", "even-odds year", "years away at the time", "source"], b_rows)}
{table(["step", "years of real time", "change in years away", "years closer per year, beyond the passage of time"], step_rows)}
<p>Betting odds on Manifold for "AGI created and publicly announced before 2030", for comparison only (a price people bet at, not a survey):</p>
{table(["date", "odds", "source"], mani_rows)}
</details>

<h3 id="leg-c">C. Is AI doing the work of improving AI?</h3>
<p><em>The idea, from the mathematician I. J. Good: once machines do the work of making machines better, progress feeds on itself.</em></p>
<p>Nobody outside the AI companies can measure how much of the work of improving AI is now done by AI, so what exists is what the companies say about themselves. Anthropic, which makes the Claude AI systems, reports what share of its AI research work its own AI leads, as judged by that AI. That is the figure scored, and it would count at half. Google says about three-quarters of its new computer code is written by AI, but that covers all its code, not its research, so it is not scored. Anthropic also says its AI takes part in more than 90% of its research work, a lower bar than leading it. Its figure that its AI wrote more than 80% of the code it added to its software, as of May 2026, counts code, not research, so like Google's it is in the table but not scored. {esc(ytl.get("C", ""))}</p>
<figure class="fig"><a href="leg-c-self-reports.png" title="Open the chart full size"><img src="leg-c-self-reports.png" alt="The share of Anthropic's AI research work led by its own AI: under 1% in February 2026 and 26% in August 2026, against a line at one half"></a>
<figcaption>Anthropic gave its February figure as "under 1%". Every statement, including Google's, is in the table below.</figcaption></figure>
<details><summary>What the companies said</summary>
{table(["date", "what was measured", "figure", "source"], c_rows)}
</details>

<h3 id="leg-d">D. Has the economy changed gear?</h3>
<p><em>The idea, from the economist Robin Hanson: each new era of history has made the world's economy double about a hundred times faster than the one before.</em></p>
<p>The economist Robin Hanson looked at the whole history of the world's economy and found three eras: hunting, farming and industry. In each, the amount the world produces doubled about a hundred times faster than in the era before: every 230,000 years, then every 860 years, then every 15 years. A fourth era would double it in a few years or less. This part asks whether that has started, using the World Bank's yearly count of everything the world produces. In {D['year']} it grew {D['reading']:.1f} percent, a pace that doubles it every {D['doubling']:.0f} years; since 1961 it has averaged {D['g_ref']:.1f} percent. The line, 30 percent in a year, would double it every {D['t_star']:.1f} years. It comes from a 2021 report by Tom Davidson for the research funder Open Philanthropy, not from this project, and it is far above the best year since 1961, {max(q['growth'] for q in d_pts):.1f} percent. This is the one part measured by people outside the AI world, which is why it is in the test; the cost is that the economy reacts years after the technology, so it will usually be the furthest behind. {esc(ytl.get("D", ""))}</p>
<figure class="fig"><a href="leg-d-world-growth.png" title="Open the chart full size"><img src="leg-d-world-growth.png" alt="Growth of the world's economy each year since 1961, between about minus 3 and 7 percent, with the line at 30 percent far above"></a>
<figcaption>One bar per year. Countries revise their figures for years afterwards; if a revision pulls a year back below the line, the clock on this part starts again. How many years each rate takes to double the economy is in <a href="leg-d-world-growth.csv">a table</a>.</figcaption></figure>
<details><summary>Every year ({len(d_pts)} readings)</summary>
{table(["year", "growth", "years to double at that rate", "source"], d_rows)}
</details>
<p>One way the economy could change gear is machines taking on far more of the world's physical work: making, moving, building and repairing things. So beside this part, and not counted in it, is a table of measured counts of machines doing paid physical work. Each row says who counted it: someone other than the maker, the customer, or the maker itself. Company announcements, targets and demonstration videos are not counts, so they are not in it (<a href="{amendment_url('A33')}">the change that added it</a>).</p>
<details><summary>Machines doing paid work ({len(r_rows)} counts, shown and not scored)</summary>
{table(["year", "what was counted", "number", "who counted it", "source"], r_rows)}
</details>

<h3 id="owed">Not finished yet</h3>
<p>The trial run on the past is done. On October 9th, 2026 the test was run on the years 1995 to 2019, and it said "not yet" in every quarter, as it should. That pass rests entirely on the economy part. Neither pattern the trial was expected to show was confirmed: that the internet boom would trip only part B, and that the years when today's AI methods took off would trip only part A (<a href="/method/singularity-test/#tried-on-the-past">the trial in full</a>).</p>
<p>Two pieces the test still needs before it is complete.</p>
<ol>
<li><b>The record of old predictions, for part B.</b> Forecasts of the measure in part A, set against what then happened. Nobody has built that record yet, so part B cannot be scored. The dates researchers gave in a 2016 survey are checked separately, and they show which way forecasts missed, but they cannot score this part, because they are forecasts of single milestones, not of that measure (<a href="/method/singularity-test/#b-have-forecasts-stopped-working">part B in full</a>).</li>
<li><b>A second source for part C</b> that is not a company talking about itself.</li>
</ol>
</section>

<section class="section prose" id="method">
<h2>Method and data</h2>
<p>How the record is kept, who did what, and how to cite it are now on <a href="/about/#method">the About page</a>.</p>
{METHOD_FORWARD}
</section>
</div>
{rail(sc, built, commit)}
</div>
"""
    return shell(SITE_TITLE, TAGLINE, body, built, commit, backdrop=True)


# ----------------------------------------------------------------------------- about
# About (/about/), added 2026-10-21 under tracker pattern rule 4.21, in the shape of The Quiet Galaxy's and
# Outrunning Ageing's: who is asking and why, then how the record is kept (the method, moved from the home
# page), then the story so far. The opening is drafted only from words John has already published (the start-here
# post of 2026-10-18, the claims-ledger post of 2026-10-19). John edited it and approved it to go live on 2026-10-21
# ("Otherwise push it live"), so the draft mark is off.
ABOUT_OPENING_IS_DRAFT = False

# The story so far: the main changes, newest first, each linked to its entry in the changelog
# (docs/amendments.md), which keeps every change in full. A line is added here when a change is one a
# newcomer would want to know about; the changelog stays the full record.
STORY = [
    ("2026-10-21", "2026-10-21-robots-doing-paid-work-shown-beside-the-economy-part",
     "Counts of machines doing paid physical work are shown beside the economy part of the test. They are not scored."),
    ("2026-10-21", "2026-10-21-every-tip-counts-and-every-person-on-the-panel-is-searched-every-week",
     "Every statement I come across and send in counts like any other, and from October 26th, 2026 every person on the panel is searched for new statements every week."),
    ("2026-10-19", "2026-10-19-two-voices-of-one-zeitgeist-and-the-claims-ledger-as-the-industrys-voice",
     "The record of what the industry's leaders predict becomes one of the site's two voices, beside the long-time thinkers. It records their words; it is not a scorecard."),
    ("2026-10-19", "2026-10-19-the-claims-ledger-widened-to-the-industrys-figureheads-with-a-ledger-only-list",
     "That record widens from two people to fifteen: the people who lead the companies building the most advanced AI, or the chips it is trained on."),
    ("2026-10-18", "2026-10-18-tip-intake-a-way-in-for-panel-statements-found-between-full-passes",
     "A way in for statements I find myself, in an interview or an article, between the full searches."),
    ("2026-10-17", "2026-10-17-a-dated-claims-ledger-per-person-scored-against-delivery",
     "A dated record of each industry leader's predictions is set up, with its rules written before any prediction was entered."),
    ("2026-10-17", "2026-10-17-the-headline-becomes-the-average-share-of-the-way-with-an-on-current-trends-crossing-sentence",
     "The headline becomes how far along the way the parts of the test are, on average, with the slowest part named and a sentence on where current trends lead."),
    ("2026-10-17", "2026-10-17-the-pace-gauges-anchor-series-has-stopped-updating-the-successor-question-is-opened",
     'The measurements the pace part is scored on have stopped being updated. The question of what replaces them is opened, and nothing is changed until it is answered.'),
    ("2026-10-08", "2026-10-08-the-singularity-entry-definition-adopted-with-a-fourth-leg",
     "The test of whether the singularity has begun is adopted, with the line each part must cross fixed in advance. A fourth part, the economy, is added, because it is the only one measured outside the AI world."),
    ("2026-10-06", "2026-10-06-the-expert-panel-is-frozen",
     "The panel of experts whose words the site follows is fixed, so that it cannot drift toward the story. Any change to it is a dated entry of its own."),
    ("2026-09-30", "2026-09-30-reconciliation-of-the-two-outside-reviews-gemini-31-pro-gpt-6-astra-medium",
     "The project starts. Two outside reviews of the first plan reshape it into the second version of the method."),
]


def prose_date(iso):
    """A date as public prose spells it: "October 21st, 2026" (John, 2026-10-21)."""
    d = date.fromisoformat(iso)
    suffix = "th" if 11 <= d.day <= 13 else {1: "st", 2: "nd", 3: "rd"}.get(d.day % 10, "th")
    return f"{d:%B} {d.day}{suffix}, {d.year}"


def about_page(sc, built, commit):
    draft = ('<div class="status"><strong>Draft opening, for John to edit.</strong> These two paragraphs are drawn only from '
             'words already published on this site: <a href="/news/2026-10-18-start-here/">the start-here post</a> and '
             '<a href="/news/2026-10-19-the-claims-ledger-opens/">the post opening the claims page</a>.</div>') if ABOUT_OPENING_IS_DRAFT else ""
    story = "".join(f'<li><span class="story-date">{esc(prose_date(d))}</span> {esc(t)} <a href="{AMENDMENTS_URL}#{a}">The change in full</a>.</li>'
                    for d, a, t in STORY)
    body = f"""{draft}
<section class="section prose" id="who">
<h2>Who is asking</h2>
<p>I'm <a href="https://johnandrewfredrickson.com/" rel="noopener">John Andrew Fredrickson</a>, and I write about AI, sentience and the spread of conscious life beyond Earth at <a href="https://sentient-horizons.com/" rel="noopener">Sentient Horizons</a>. I built this site to follow one question, which can be asked three ways: are we in the singularity, has artificial general intelligence arrived, and when will a superintelligence arrive? Artificial general intelligence, or AGI, is a machine that can do most of the thinking work a person can; a superintelligence is a machine that does that work far better than any person. Asking which minds exist today includes asking whether a new kind has arrived. This site tracks how close machines are to doing most of the thinking work a person can. It does not say whether such a machine would feel anything. Some say such a machine is decades away, some say the change is already starting, and the trouble is agreeing on what would count as an answer. Because the question is so hard to answer, the site comes at it two ways. First, it records what two groups have said about AGI, with <a href="/#belief">every quote dated and linked</a> to where it was said. One is the academics and writers who have talked about this for decades. The other is <a href="/claims/">the people who run the AI companies</a>, who are actually building it and who tend to run well ahead of the evidence with their predictions. Both belong in the picture, and the point is to see what each says and how both have moved, not to score anyone. What the wider public thinks is read through the opinion polls and surveys beside them. Second, the site makes a direct attempt at an answer to the first framing, are we in the singularity yet, and sets <a href="/#singularity">a test that anyone can check</a>.</p>
<h2 id="fits">Where this site fits</h2>
<p>The AGI Zeitgeist is one of several projects that grew out of <a href="https://sentient-horizons.com/" rel="noopener">Sentient Horizons</a>. Together they work on three large questions: which minds exist in the universe today, how far can they go, and how should we act as new ones appear? The essays take on all three, and each of the other projects takes one.</p>
<ul>
<li><strong>Which minds exist today?</strong> <a href="https://thequietgalaxy.com/" rel="noopener">The Quiet Galaxy</a> works out how likely it is that our galaxy holds another civilization we could detect. <a href="https://minimumviablemind.sentient-horizons.com/" rel="noopener">Minimum Viable Mind</a> shows how far each theory of consciousness has been tested. The AGI Zeitgeist belongs here, because asking which minds exist today includes asking whether a new kind has arrived. This site tracks how close machines are to doing most of the thinking work a person can, and does not say whether such a machine would feel anything.</li>
<li><strong>How far can they go?</strong> <a href="https://beltequation.com/" rel="noopener">The Belt Equation</a> asks how much farther from Earth people could be living and working in my lifetime. <a href="https://outrunningageing.com/" rel="noopener">Outrunning Ageing</a> asks when, if ever, medicine will start adding years faster than aging takes them away. <a href="https://theupgradetree.com/" rel="noopener">The Upgrade Tree</a> counts the ways technology has already changed what a person's body and brain can do.</li>
<li><strong>How should we act as new ones appear?</strong> <a href="https://beyondthewindow.org/" rel="noopener">Beyond the Window</a> records what the developers of AI models have done so far about how those models are treated. My first book, <a href="https://sentient-horizons.com/books/the-calibration-problem/" rel="noopener"><em>The Calibration Problem</em></a>, is about how to act toward AI systems before anyone can say whether they are conscious.</li>
</ul>
<p>What I think about these questions, and what would change my mind, is on <a href="https://sentient-horizons.com/positions/" rel="noopener">Working Positions</a>. If all of this is new to you, <a href="https://sentient-horizons.com/start-here/" rel="noopener">Start Here</a> gives a route through the essays. You can see where each project stands now on <a href="https://sentient-horizons.com/projects/" rel="noopener">the Projects page</a>.</p>
<h2>Why the name?</h2>
<p>"Zeitgeist" is a German word for the mood of a time: what people are saying and what they expect. Two kinds of people shape that mood. The long-time thinkers give the long view; the leaders are the ones making it happen, and what they say is the clearest sign of what the industry expects right now.</p>
<ul class="about-toc">
<li><a href="#fits">Where this site fits</a> among my other projects</li>
<li><a href="#method">How the record is kept</a>, who did what, and how to cite it</li>
<li><a href="#story">The story so far</a>, the main changes with their dates</li>
<li><a href="/method/">How it works</a>, the rules behind every figure, in plain words</li>
<li><a href="{AMENDMENTS_URL}">The changelog</a>, every change in full, with its reason and who decided it</li>
<li><a href="/disagree/">Feedback</a>, if something here is wrong</li>
<li>To follow along or talk it over: <a href="https://x.com/SentHorizons" rel="noopener">@SentHorizons on X</a> and <a href="https://www.reddit.com/r/SentientHorizons/" rel="noopener">r/SentientHorizons on Reddit</a></li>
</ul>
</section>
{method_section(sc, built, commit)}
<section class="section prose about-part" id="story">
<h2>The story so far</h2>
<p>The main changes to how the record is kept and how the test is scored, newest first. Each links to its entry in <a href="{AMENDMENTS_URL}">the changelog</a>, which keeps every change in full with its date, its reason and who decided it.</p>
<ul class="story">{story}</ul>
</section>"""
    out = SITE / "about"
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(shell(f"About: who is asking, how the record is kept, and what has changed | {SITE_TITLE}",
                                          "Who built the AGI Zeitgeist Tracker and why, how the record of what people expect from AI is kept and the singularity test scored, and the main changes so far, each dated.",
                                          body, built, commit, canonical_path="/about/", eyebrow="About", h1="Who is asking, and how it works", active="/about/"), encoding="utf-8")


# The method section, moved from the home page to About on 2026-10-21 (tracker pattern rule 4.21) with its
# text unchanged but for two words: "this page" became "the home page" twice, since the figures it describes
# stay there. Old links to /#method are sent on to /about/#method by METHOD_FORWARD on the home page.
def method_section(sc, built, commit):
    return f"""<section class="section prose about-part" id="method">
<h2>Method and data</h2>
<p>Everything on the home page is worked out from tables anyone can <a href="/data/">download</a>, and every row in those tables links to where it came from. What people said and expected is kept in <a href="/data/statements.csv">one set of tables</a>, and what the world actually did (how good AI got, what the companies reported, how the economy grew) in <a href="/data/world_measures.csv">another</a>; the two are never mixed. Every search that was run to find a quote is <a href="/data/search_log.csv">written down</a>, so that someone else can run it again. The rules are set out in plain words on four pages: <a href="/method/singularity-test/">how the singularity test works</a>, <a href="/method/statements/">how a statement is found and sorted</a>, <a href="/method/leaders/">how the industry leaders' predictions are recorded</a> and <a href="/method/keeping-current/">how the record is kept up to date</a>. The full working files, with the history of every rule and every change, are in <a href="{WORKING_FILES}" rel="noopener">the project's public repository</a>.</p>
<p>Most statements are found by the same fixed searches, run for every person on the panel. Some I come across myself, in an interview or an article, and send in; these are taken in the same way as any other, coded by the same rules, and count in every figure, and each is marked "added from a tip" (<a href="/method/keeping-current/#added-from-a-tip">the full list, with how many each person has</a>). So that what I happen to read does not decide whose words are on the record, every person on the panel is searched for new statements every week (from October 26th, 2026), and every chart that compares people says how recently all of them were searched. When the searches miss something I sent in, a better search is added automatically and run for everyone from the next week, not only for that person; searches are only ever added, and each one is listed on <a href="/method/keeping-current/#searches-added-from-tips">a list of its own</a> with its date and the tip that prompted it. <a href="/method/keeping-current/#statements-i-send-in">How tips are taken in</a>.</p>
<p>I wrote the rules for finding and sorting statements, and I decided every rule and every line of the test; Claude, an AI model made by Anthropic, did the searching and sorting by those rules. The forum posts were sorted by three AI systems from three companies with no person checking them, and systems from different companies can still share blind spots.</p>
<p class="cite" id="cite">Cite as: Fredrickson, J. A. (2026). <em>AGI Zeitgeist Tracker</em> [dataset]. Version of {built} ({esc(commit)}). {SITE_URL}. Data under <a href="/data/LICENSE-DATA.txt">CC BY 4.0</a>; scripts under MIT. The charts are pictures; the table linked beside each one holds the numbers drawn. The test's lines were fixed on {long_date(sc['adopted'])}; <a href="{REPO}/blob/main/docs/singularity-entry-definition.md#7-record-of-the-rulings-2026-10-08">the record of that decision</a>.</p>
</section>"""


# An old link to the home page's method (/#method) lands on its new place in About. A server cannot forward
# it, because the part after "#" never reaches the server, so a one-line script does it; without scripts the
# pointer line in the same spot links there.
METHOD_FORWARD = "<script>if(location.hash==='#method')location.replace('/about/#method');</script>"


def write_sitemap():
    """Write site/sitemap.xml from the pages this build wrapped in the shell: every public page at its
    stable address, nothing else. The sister sites build theirs the same way from their own pages
    (upgrade-tree and quiet-galaxy, site/src/pages/sitemap.xml.ts). Added 2026-10-31, when a search
    for the family's sites by name found four of them, this one among them, serving no sitemap;
    site/robots.txt names it."""
    paths = ["/"] + sorted(p for p in PAGES if p != "/" and in_search(p))  # the home page first, then by address, so two builds of the same pages give the same file
    urls = "\n".join(f"<url><loc>{esc(SITE_URL + path)}</loc></url>" for path in paths)
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n'
                                      '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                      f"{urls}\n</urlset>\n", encoding="utf-8")
    return len(paths)


def main():
    SITE.mkdir(exist_ok=True)
    world = read("world_measures.csv")
    aggregates = read("aggregates.csv")
    a_pts, a_series, a_extra = leg_a(world)
    b_pts, b_steps, mani = leg_b(aggregates)
    c_pts = leg_c(world)
    d_pts = leg_d(world)
    sc = score(load_thresholds(), a_series, c_pts, d_pts)
    ytl = years_to_line(a_series, c_pts, d_pts, sc, a_extra["metr_series"] + a_extra["eci_series"])
    globals()["_AGG"] = aggregates
    built = pacific_today().isoformat()
    claims = load_claims()
    globals()["_CLAIMS"] = claims_page(sc, claims, built, git_commit())
    (SITE / "index.html").write_text(build_html(a_pts, a_series, a_extra, b_pts, b_steps, mani, c_pts, d_pts, sc, built, git_commit(), leg_d_context(world)), encoding="utf-8")
    last_reading = max((p.stem for p in (ROOT / "data" / "readings").glob("*.json")), default=None)
    newest_measurement = max((r["date"] for r in world if r["speaker_id"] in ("metr", "epoch_ai", "anthropic_institute", "world_bank") and r["aggregate_id"] != "metr-th11-doubling-all"
                              and not r["aggregate_id"].startswith("metr-th2-pooled-")), default=None)
    headline = {"headline_question": HEADLINE_QUESTION, "headline": sc["headline"], "headline_label": sc["headline_label"], "crossing_sentence": ytl["_sentence"],
                "verdict": "Not yet." if sc["status"] == "not entered" else sc["status"], "status": sc["status"],
                "average_share": round(sc["average_share"], 3), "progress": round(sc["progress"], 3), "bottleneck": sc["bottleneck"],
                "gauges": {k: (round(sc[k]["gauge"], 3) if sc[k].get("measurable") else None) for k in "ABCD"},
                "computed_on": built, "last_reading": last_reading, "newest_measurement": newest_measurement, "version": git_commit(),
                "definition": f"{SITE_URL}/method/singularity-test/", "status_file": f"{SITE_URL}/status.json"}
    (SITE / "status.json").write_text(json.dumps({
        "built": built, "version": git_commit(), "last_reading": last_reading, "newest_measurement": newest_measurement,
        "status": sc["status"], "progress": round(sc["progress"], 3),
        "progress_is_upper_bound": sc["progress_is_upper_bound"], "bottleneck": sc["bottleneck"],
        "gauges": {k: (round(sc[k]["gauge"], 3) if sc[k].get("measurable") else None) for k in "ABCD"},
        "unmeasured": sc["unmeasured"],
        "headline_question": HEADLINE_QUESTION, "headline": sc["headline"], "headline_label": sc["headline_label"],
        "average_share": round(sc["average_share"], 3), "parts_past_half": sc["parts_past_half"],
        "crossing_sentence": ytl["_sentence"],
        "crossings": {k: (list(v) if v else None) for k, v in ytl["_cross"].items()},
        "definition": f"{SITE_URL}/method/singularity-test/",
        # The claims ledger's own block (amendment A27): counts only, never a field the headline could be mistaken for.
        "claims_ledger": _CLAIMS}, indent=2), encoding="utf-8")
    n_docs = render_method(built, git_commit())
    n_news = render_news(built, git_commit())
    n_data = copy_data()
    (SITE / "data" / "headline.json").write_text(json.dumps(headline, indent=2), encoding="utf-8")
    disagree_page(built, git_commit())
    about_page(sc, built, git_commit())
    n_pages = write_sitemap()
    print(f"site/sitemap.xml: {n_pages} pages")
    print(f"site/index.html built: {len(a_pts)} time-horizon readings, {len(a_extra['eci'])} index systems, {len(a_series)} scored doubling-time windows, "
          f"{len(b_pts)} survey points, {len(c_pts)} self-reports, {len(d_pts)} years of world growth; "
          f"status {sc['status']!r}, progress {'<= ' if sc['progress_is_upper_bound'] else ''}{sc['progress']:.2f} "
          f"(A {sc['A']['gauge']:.2f}, B none, C {sc['C']['gauge']:.2f}, D {sc['D']['gauge']:.2f}); {n_docs} method pages rendered, {n_news} news posts, {n_data} data files copied; "
          f"claims page: {len(claims)} claims by {_CLAIMS['people']} people")


if __name__ == "__main__":
    main()
