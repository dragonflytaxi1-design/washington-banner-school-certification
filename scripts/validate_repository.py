#!/usr/bin/env python3
"""Validate repository structure and the Washington county matrix."""

from __future__ import annotations

import csv
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MATRIX = ROOT / "washington_banner_school_county_matrix.csv"

EXPECTED_COLUMNS = [
    "priority",
    "county",
    "state",
    "visualization_status",
    "verified_2026_class_banner_schools",
    "other_banner_evidence_status_to_verify",
    "2027_target_school",
    "target_classification",
    "next_action",
]

ALLOWED_STATUSES = {
    "2027 priority target",
    "Verified 2026 Banner",
    "Other Banner evidence—verify",
    "Inventory pending",
}

REQUIRED_PATHS = [
    ROOT / "README.md",
    ROOT / "CONTRIBUTING.md",
    ROOT / "PLAYBOOKS.md",
    ROOT / "BACKLOG.md",
    ROOT / "docs" / "SDLC.md",
    ROOT / "isdi-circle-community" / "SKILL.md",
    ROOT / "special-olympics-elearn" / "SKILL.md",
]


def fail(message: str) -> None:
    print(f"ERROR: {message}", file=sys.stderr)


def main() -> int:
    errors = 0

    for path in REQUIRED_PATHS:
        if not path.is_file():
            fail(f"required file is missing: {path.relative_to(ROOT)}")
            errors += 1

    try:
        with MATRIX.open(newline="", encoding="utf-8-sig") as handle:
            reader = csv.DictReader(handle)
            if reader.fieldnames != EXPECTED_COLUMNS:
                fail(f"matrix columns differ from the expected schema: {reader.fieldnames}")
                errors += 1
            rows = list(reader)
    except (OSError, csv.Error) as exc:
        fail(f"cannot read matrix: {exc}")
        return 1

    if len(rows) != 39:
        fail(f"matrix must contain 39 Washington county rows; found {len(rows)}")
        errors += 1

    counties = [row.get("county", "").strip() for row in rows]
    if any(not county for county in counties):
        fail("every matrix row must name a county")
        errors += 1
    if len(set(counties)) != len(counties):
        fail("matrix contains duplicate county rows")
        errors += 1

    invalid_states = sorted({row.get("state", "") for row in rows if row.get("state") != "Washington"})
    if invalid_states:
        fail(f"matrix contains non-Washington state values: {invalid_states}")
        errors += 1

    invalid_statuses = sorted(
        {row.get("visualization_status", "") for row in rows}
        - ALLOWED_STATUSES
    )
    if invalid_statuses:
        fail(f"matrix contains unsupported visualization statuses: {invalid_statuses}")
        errors += 1

    targets = [row for row in rows if row.get("priority", "").strip() == "1"]
    if len(targets) != 1:
        fail(f"matrix must have exactly one priority-1 target; found {len(targets)}")
        errors += 1
    elif (
        targets[0].get("county") != "King"
        or targets[0].get("2027_target_school") != "Mercer Island High School"
    ):
        fail("priority-1 target must be Mercer Island High School in King County")
        errors += 1

    if errors:
        return 1

    print("Repository validation passed: structure, schema, 39 counties, statuses, and priority target.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

