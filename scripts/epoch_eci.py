"""Epoch AI's Capabilities Index for the pace part (part A) of the singularity test (amendment A52, 2026-12-20).

The pace part has been scored from Epoch AI's Capabilities Index since 2026-12-20, turned into METR's job-length
scale by a line frozen that day (docs/singularity-entry-thresholds.json, leg_a). This script keeps the record's
rows for the index current, and is what the weekly reading runs for part A.

  python3 scripts/epoch_eci.py fetch     download Epoch's data file, keep a dated copy of the index table in
                                         data/epoch-eci/, then do what `update` does with it
  python3 scripts/epoch_eci.py update [FILE]
                                         compare the newest dated copy (or FILE) with the record and append rows
  python3 scripts/epoch_eci.py check     say what `update` would append, and append nothing

What it appends to data/world_measures.csv, and never anything else (a row is never edited):

- a row `epoch-eci-<system>` for every system that was the best on the index on the day it came out (the
  running best by release date, over every system in Epoch's file) and has no row yet;
- a row `epoch-eci-<system>-rev-<date>` when Epoch's newer file gives any recorded system (best at the time or
  no longer) a value that differs from its latest row by `revision_threshold_points` or more (half a point,
  about a tenth of a doubling). Epoch works the whole index out again as new results arrive, so past values
  move a little; smaller moves are left.

A recorded system missing from the newer file gets no row, and one with a changed release date gets a row only if
its value also moved by half a point; the script names both, and the weekly reading flags them for John.

The site reads each system's latest row (scripts/site.py, leg_a). Epoch publishes the data under the Creative
Commons Attribution license (CC BY 4.0): credit Epoch AI, 'Capabilities & benchmarking', epoch.ai/benchmarks.
"""

import csv
import io
import json
import re
import subprocess
import sys
import urllib.request
import zipfile
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORLD = ROOT / "data" / "world_measures.csv"
COPIES = ROOT / "data" / "epoch-eci"
ZIP_URL = "https://epoch.ai/data/benchmark_data.zip"
MEMBER = "epoch_capabilities_index/eci_scores.csv"
PAGE_URL = "https://epoch.ai/eci"
LEG_A = json.loads((ROOT / "docs" / "singularity-entry-thresholds.json").read_text())["leg_a"]
CREDIT = "Credit: Epoch AI, 'Capabilities & benchmarking', epoch.ai/benchmarks, CC BY 4.0."


def pacific_today():
    out = subprocess.run(["date", "+%F"], env={"TZ": "America/Los_Angeles"}, capture_output=True, text=True)
    return out.stdout.strip() or date.today().isoformat()


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def read_file(path):
    """Systems with an index value and a release date, from one of Epoch's eci_scores.csv files."""
    with open(path, newline="", encoding="utf-8") as f:
        return [dict(model=r["Model"], date=r["date"][:10], value=float(r["eci"]),
                     lo=r["eci_ci_low"], hi=r["eci_ci_high"])
                for r in csv.DictReader(f) if r["eci"] and r["date"]]


def running_best(rows):
    """Systems that were the best on the index on the day they came out, oldest first."""
    out, best = [], float("-inf")
    for r in sorted(rows, key=lambda r: (r["date"], -r["value"])):
        if r["value"] > best:
            best = r["value"]
            out.append(r)
    return out


def recorded():
    """The record's index rows, the latest one per system (by the date of the file it came from)."""
    latest = {}
    with WORLD.open(newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if not r["aggregate_id"].startswith("epoch-eci-"):
                continue
            model = r["notes"].split("System in the file: ", 1)[1].split(". ", 1)[0]
            filed = re.search(r"Epoch's file of (\d{4}-\d{2}-\d{2})", r["notes"]).group(1)
            if model not in latest or filed > latest[model]["filed"]:
                latest[model] = dict(id=r["aggregate_id"], value=float(r["value"]), filed=filed, date=r["date"])
    return latest


def row_for(s, filed, revision_of=None):
    rid = f"epoch-eci-{slug(s['model'])}" + (f"-rev-{filed}" if revision_of else "")
    interval = f" Epoch's interval {float(s['lo']):.2f} to {float(s['hi']):.2f}." if s["lo"] and s["hi"] else ""
    rev = (f" Revision: Epoch's file of {filed} gives {s['value']:.2f}, against {revision_of['value']:.2f} in the row "
           f"{revision_of['id']} (Epoch's file of {revision_of['filed']}), which stays." if revision_of else "")
    notes = (f"System in the file: {s['model']}. Best on the index on the day it came out.{interval} Definition: one "
             f"number for how capable a system is, worked out by Epoch AI from its results on many tests at once; only "
             f"differences between systems carry meaning. Part A turns it into METR's job-length scale at "
             f"{LEG_A['index_points_per_doubling']} points a doubling (amendment A52). From Epoch's file of {filed} "
             f"(data/epoch-eci/eci-scores-{filed}.csv), downloaded from {ZIP_URL}.{rev} {CREDIT}")
    return [rid, "epoch_ai", s["date"], f"Epoch Capabilities Index, {s['model']}", f"{s['value']:.2f}", "index", "",
            PAGE_URL, notes]


def plan(path):
    filed = re.search(r"(\d{4}-\d{2}-\d{2})", Path(path).name).group(1)
    have = recorded()
    tol = LEG_A["revision_threshold_points"]
    rows = read_file(path)
    by_model = {r["model"]: r for r in rows}
    new, revised, problems = [], [], []
    for s in running_best(rows):
        if s["model"] not in have:
            new.append(row_for(s, filed))
    for model, h in sorted(have.items()):
        s = by_model.get(model)
        if filed <= h["filed"]:
            continue
        if s is None:
            problems.append(f"{h['id']}: {model} is not in Epoch's file of {filed}")
            continue
        if s["date"] != h["date"]:
            problems.append(f"{h['id']}: Epoch's file of {filed} gives {model} the release date {s['date']}, the record {h['date']}")
        if abs(s["value"] - h["value"]) >= tol:
            revised.append(row_for(s, filed, h))
    return filed, new, revised, problems


def append(rows):
    if not rows:
        return
    with WORLD.open("a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows(rows)


def newest_copy():
    copies = sorted(COPIES.glob("eci-scores-*.csv"))
    if not copies:
        sys.exit("no dated copy in data/epoch-eci/; run `fetch` first")
    return copies[-1]


def fetch():
    req = urllib.request.Request(ZIP_URL, headers={"User-Agent": "agi-zeitgeist weekly reading"})
    with urllib.request.urlopen(req, timeout=120) as r:
        blob = r.read()
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        data = z.read(MEMBER)
    COPIES.mkdir(parents=True, exist_ok=True)
    out = COPIES / f"eci-scores-{pacific_today()}.csv"
    if out.exists() and out.read_bytes() != data:
        # Rows already cite this file by its date, so a different file of the same day is not written over.
        sys.exit(f"{out.relative_to(ROOT)} already exists with different contents; nothing saved or appended")
    out.write_bytes(data)
    print(f"saved {out.relative_to(ROOT)} ({len(data):,} bytes)")
    return out


def report(filed, new, revised, problems, done):
    verb = "appended" if done else "would append"
    print(f"Epoch's file of {filed}: {verb} {len(new)} new and {len(revised)} revision rows")
    for p in problems:
        print(f"  FLAG      {p}")
    for r in new:
        print(f"  new       {r[0]}  {r[2]}  {r[4]}")
    for r in revised:
        print(f"  revision  {r[0]}  {r[2]}  {r[4]}")


def main(argv):
    cmd = argv[1] if len(argv) > 1 else "check"
    if cmd == "fetch":
        path = fetch()
    elif cmd in ("update", "check"):
        path = Path(argv[2]) if len(argv) > 2 else newest_copy()
    else:
        sys.exit(__doc__)
    filed, new, revised, problems = plan(path)
    if cmd != "check":
        append(new + revised)
    report(filed, new, revised, problems, cmd != "check")


if __name__ == "__main__":
    main(sys.argv)
