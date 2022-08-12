#!/usr/bin/env python3
"""Toy script to split the corpus into a simple weekly structure."""

from __future__ import annotations

from collections import defaultdict
from datetime import datetime, timedelta
from pathlib import Path
import json

SCHEDULE_DAYS = 5


def build_schedule(corpus_path: Path) -> list[dict[str, str]]:
    raw = json.loads(corpus_path.read_text(encoding="utf-8"))
    grouped = defaultdict(list)
    for idea in raw:
        grouped[idea.get("focus", "misc")].append(idea["title"])

    seeds = []
    today = datetime.today()
    day = today - timedelta(days=SCHEDULE_DAYS)
    for idx in range(SCHEDULE_DAYS):
        focus = list(grouped.keys())[idx % len(grouped)]
        choices = grouped[focus]
        title = choices[idx % len(choices)]
        seeds.append({
            "date": (day + timedelta(days=idx)).strftime("%Y-%m-%d"),
            "focus": focus,
            "title": title,
        })
    return seeds


def main() -> None:
    path = Path(__file__).resolve().parents[1] / "data" / "prompt_corpus.json"
    if not path.exists():
        raise SystemExit("Corpus missing, run after data is available.")
    schedule = build_schedule(path)
    for item in schedule:
        print(f"{item['date']}: [{item['focus']}] {item['title']}")


if __name__ == "__main__":
    main()
