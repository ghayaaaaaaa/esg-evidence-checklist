"""Report category coverage without displaying source text or references."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path
from typing import Iterable, Mapping

INDICATOR_CATEGORY = {
    "energy_use": "environmental",
    "water_use": "environmental",
    "waste_tracking": "environmental",
    "workforce_training": "social",
    "worker_safety": "social",
    "community_programs": "social",
    "board_independence": "governance",
    "ethics_policy": "governance",
    "risk_oversight": "governance",
}
VALID_STATUSES = {"available", "planned", "missing"}
DEMO_ROWS = (
    {"indicator": "energy_use", "status": "available"},
    {"indicator": "water_use", "status": "planned"},
    {"indicator": "waste_tracking", "status": "missing"},
    {"indicator": "workforce_training", "status": "available"},
    {"indicator": "worker_safety", "status": "available"},
    {"indicator": "community_programs", "status": "planned"},
    {"indicator": "board_independence", "status": "available"},
    {"indicator": "ethics_policy", "status": "available"},
    {"indicator": "risk_oversight", "status": "missing"},
)


def summarize_rows(rows: Iterable[Mapping[str, str]]) -> tuple[dict[str, Counter[str]], int]:
    totals: dict[str, Counter[str]] = {
        category: Counter() for category in ("environmental", "social", "governance")
    }
    unmapped = 0
    for row_number, row in enumerate(rows, start=2):
        indicator = (row.get("indicator") or "").strip().casefold()
        status = (row.get("status") or "").strip().casefold()
        if status not in VALID_STATUSES:
            raise ValueError(f"Invalid status on CSV row {row_number}.")
        category = INDICATOR_CATEGORY.get(indicator)
        if category is None:
            unmapped += 1
            continue
        totals[category][status] += 1
    return totals, unmapped


def summarize_csv(input_path: Path) -> tuple[dict[str, Counter[str]], int]:
    with input_path.open("r", encoding="utf-8-sig", newline="") as source:
        reader = csv.DictReader(source)
        if not {"indicator", "status"}.issubset(reader.fieldnames or []):
            raise ValueError("CSV must contain indicator and status columns.")
        return summarize_rows(reader)


def print_summary(totals: dict[str, Counter[str]], unmapped: int) -> None:
    for category, counts in totals.items():
        total = sum(counts.values())
        available = counts["available"]
        coverage = available / total if total else 0.0
        print(
            f"{category}: indicators={total}, available={available}, "
            f"planned={counts['planned']}, missing={counts['missing']}, "
            f"available_share={coverage:.0%}"
        )
    print(f"Unmapped indicator rows: {unmapped}")
    print("Coverage counts are not a compliance assessment.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Summarize a synthetic ESG checklist.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--input", type=Path, help="CSV file with indicator and status columns")
    source.add_argument("--demo", action="store_true", help="Use the synthetic in-source indicators")
    args = parser.parse_args()
    try:
        totals, unmapped = summarize_rows(DEMO_ROWS) if args.demo else summarize_csv(args.input)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print_summary(totals, unmapped)


if __name__ == "__main__":
    main()
