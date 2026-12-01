#!/usr/bin/env python3
"""Validate volunteer rota CSV files without a server or third-party packages."""
import argparse, csv, datetime as dt, json, sys
from pathlib import Path
from collections import Counter, defaultdict

REQUIRED = {"volunteer", "role", "start", "end"}

def audit_csv(text):
    reader = csv.DictReader(text.splitlines())
    missing = REQUIRED - set(reader.fieldnames or [])
    if missing: raise ValueError("Missing CSV columns: " + ", ".join(sorted(missing)))
    shifts, errors = [], []
    for line, row in enumerate(reader, 2):
        try:
            volunteer, role = row["volunteer"].strip(), row["role"].strip()
            if not volunteer or not role: raise ValueError("volunteer and role are required")
            start = dt.datetime.fromisoformat(row["start"].strip().replace("Z","+00:00"))
            end = dt.datetime.fromisoformat(row["end"].strip().replace("Z","+00:00"))
            if (start.tzinfo is None) != (end.tzinfo is None): raise ValueError("start and end must use the same timezone style")
            if end <= start: raise ValueError("end must be later than start")
            shifts.append({"line":line,"volunteer":volunteer,"role":role,"start":start,"end":end})
        except (ValueError, TypeError, AttributeError) as exc: errors.append({"line":line,"message":str(exc)})
    grouped = defaultdict(list)
    for shift in shifts: grouped[shift["volunteer"].casefold()].append(shift)
    conflicts = []
    for assignments in grouped.values():
        assignments.sort(key=lambda x:x["start"])
        for a,b in zip(assignments,assignments[1:]):
            if b["start"] < a["end"]:
                conflicts.append({"volunteer":b["volunteer"],"first_line":a["line"],"second_line":b["line"],"message":"overlapping shifts"})
    return {"valid_rows":len(shifts),"errors":errors,"conflicts":conflicts,
            "role_counts":dict(Counter(x["role"] for x in shifts))}

def main(argv=None):
    p=argparse.ArgumentParser(description="Audit volunteer rota CSV files.")
    p.add_argument("csv_file",type=Path); p.add_argument("--json",action="store_true")
    a=p.parse_args(argv)
    try:
        report=audit_csv(a.csv_file.read_text(encoding="utf-8-sig"))
        if a.json: print(json.dumps(report,indent=2))
        else:
            print(f"Valid shifts: {report['valid_rows']}")
            print(f"Input errors: {len(report['errors'])}; overlaps: {len(report['conflicts'])}")
            for item in report["errors"]+report["conflicts"]: print(item)
        return 1 if report["errors"] or report["conflicts"] else 0
    except (OSError,UnicodeError,ValueError) as exc:
        print(f"error: {exc}",file=sys.stderr); return 2

if __name__=="__main__": raise SystemExit(main())