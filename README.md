# VolunteerGrid

VolunteerGrid checks a volunteer rota before it is shared. It reads a plain CSV file, validates shift times, detects overlapping assignments for the same person, and reports how many shifts are assigned to each role.

![Audit flow](assets/flow.svg)

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![Dependencies](https://img.shields.io/badge/Dependencies-Standard%20Library-brightgreen) ![License](https://img.shields.io/badge/License-MIT-green)

## Features
- Checks required CSV columns and blank names or roles.
- Parses ISO 8601 start and end times.
- Detects overlapping shifts for the same volunteer.
- Counts assignments by role.
- Produces readable output or JSON.
- Returns a non-zero exit status when the schedule contains errors.

## Requirements
Python 3.10+. No packages or network access are required.

## Quick start
Create `rota.csv`:
```csv
volunteer,role,start,end
Sam,Welcome desk,2026-12-05T09:00,2026-12-05T11:00
Lee,Room setup,2026-12-05T08:30,2026-12-05T09:30
Sam,Welcome desk,2026-12-05T11:30,2026-12-05T13:00
```
Run:
```bash
python3 main.py rota.csv
python3 main.py rota.csv --json
```
Times may include a UTC offset. If an offset is used, provide it consistently for both ends of a shift.

## Tests
```bash
python3 -m unittest discover -s tests -v
```
Tests cover overlap detection, reversed intervals and missing columns.

## Limitations
VolunteerGrid checks the data it receives; it does not allocate people automatically or decide the minimum staffing level for an event. Review role coverage with the event organiser.

## Layout
```text
main.py
tests/test_main.py
assets/flow.svg
.github/workflows/test.yml
```

## Contributing
Add a small CSV fixture and a regression test when reporting a bug. Keep the tool dependency-free.

## License
MIT. See [LICENSE](LICENSE).
