"""Which claims in the claims ledger have come due, and which are waiting for evidence (amendment A49).

A claim whose date has passed is not judged at once. It waits, as awaiting_evidence, until the source
named in its deciding_source publishes a figure dated after the due date, or for 90 days, whichever
comes first; at 90 days it is judged on the best evidence there is (John's ruling of 2026-12-17).

    python3 scripts/claims_due.py            # list what has come due, what is waiting, what comes due soon
    python3 scripts/claims_due.py --apply    # also move every past-due not_yet_due claim to awaiting_evidence

--apply changes only the status line of a claim file. It never enters a verdict: verdicts are entered
by hand and dated (docs/claims-ledger-method.md).
"""
import re
import sys
import tomllib
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent.parent
CLAIMS = ROOT / "data" / "claims"
GRACE_DAYS = 90
SOON_DAYS = 30


def today():
    return datetime.now(ZoneInfo("America/Los_Angeles")).date()


def due_end(c):
    if isinstance(c.get("due_date"), date):
        return c["due_date"]
    return date(c["due"], 12, 31)


def main():
    apply = "--apply" in sys.argv
    now = today()
    moved, waiting, overdue, soon = [], [], [], []
    for path in sorted(CLAIMS.glob("*.toml")):
        c = tomllib.loads(path.read_text(encoding="utf-8"))["claim"]
        if c.get("not_lead_author"):
            continue
        end = due_end(c)
        grace = end + timedelta(days=GRACE_DAYS)
        if isinstance(c.get("held_until"), date):  # held open by John past the grace window
            grace = c["held_until"]
        st = c["status"]
        if st == "not_yet_due" and end < now:
            moved.append((c, end, grace))
            if apply:
                text = path.read_text(encoding="utf-8")
                new, n = re.subn(r'^status = "not_yet_due"$', 'status = "awaiting_evidence"', text, count=1, flags=re.M)
                if n != 1:
                    sys.exit(f"{path.name}: could not find its status line")
                path.write_text(new, encoding="utf-8")
        elif st == "awaiting_evidence":
            (overdue if grace < now else waiting).append((c, end, grace))
        elif st == "not_yet_due" and end <= now + timedelta(days=SOON_DAYS):
            soon.append((c, end, grace))

    def show(title, rows):
        print(f"\n{title}: {len(rows)}")
        for c, end, grace in rows:
            print(f"  {c['id']}\n    due {end}; grace window ends {grace}\n    deciding source: {c.get('deciding_source', '(none named)')}")

    show("Past due and still not_yet_due" + (" (moved to awaiting_evidence)" if apply else " (run with --apply to move)"), moved)
    show("Awaiting evidence, inside the grace window (enter a verdict once the deciding source publishes)", waiting)
    show("Awaiting evidence, grace window ended (judge now on the best evidence)", overdue)
    show(f"Coming due in the next {SOON_DAYS} days", soon)


if __name__ == "__main__":
    main()
