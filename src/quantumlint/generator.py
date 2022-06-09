"""Small prompt generator for QuantumLint."""

from __future__ import annotations

import json
import random
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable, Mapping


@dataclass(frozen=True)
class PromptIdea:
    title: str
    focus: str
    tags: list[str]


class PromptGenerator:
    """Produces semi-random prompts from a local corpus."""

    def __init__(self, corpus_path: Path | None = None):
        candidate = corpus_path or self._default_path()
        self.corpus_path = Path(candidate)
        self.corpus = self._load_corpus()

    def _default_path(self) -> Path:
        return Path(__file__).resolve().parents[1] / "data" / "prompt_corpus.json"

    def _load_corpus(self) -> list[Mapping[str, str]]:
        if not self.corpus_path.exists():
            return []
        with self.corpus_path.open(encoding="utf-8") as handle:
            data = json.load(handle)
        return data

    def pick(self, count: int = 3) -> list[PromptIdea]:
        if not self.corpus:
            return []
        sample = random.sample(self.corpus, min(count, len(self.corpus)))
        return [PromptIdea(title=item["title"], focus=item.get("focus", ""), tags=item.get("tags", [])) for item in sample]


