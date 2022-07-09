"""Minimal unit tests for the prompt generator."""

from pathlib import Path
from typing import cast

import pytest
from quantumlint.generator import PromptGenerator, PromptIdea


SAMPLE = [
    {"title": "test idea 1", "focus": "web2", "tags": ["tooling"]},
    {"title": "test idea 2", "focus": "web3", "tags": ["bot"]},
]


def test_pick_returns_requested_number(monkeypatch):
    monkeypatch.setattr(PromptGenerator, "_load_corpus", lambda self: SAMPLE)
    generator = PromptGenerator(corpus_path=Path("/tmp/nonexistent.json"))
    ideas = generator.pick(2)
    assert len(ideas) == 2
    assert all(isinstance(item, PromptIdea) for item in ideas)


def test_pick_handles_empty(monkeypatch):
    monkeypatch.setattr(PromptGenerator, "_load_corpus", lambda self: [])
    generator = PromptGenerator(corpus_path=Path("/tmp/empty.json"))
    assert generator.pick() == []


