#!/usr/bin/env python3
"""Command-line entry point to humanize the prompt set."""

from __future__ import annotations

import click
from quantumlint.generator import PromptGenerator


@click.command()
@click.option("--count", default=3, show_default=True, help="How many ideas to pull for the next session.")
def main(count: int) -> None:
    """Print a mini-plan that mixes the corpus ideas."""
    generator = PromptGenerator()
    ideas = generator.pick(count)
    if not ideas:
        click.echo("No ideas found. Maybe the corpus file is missing.")
        return
    click.echo("QuantumLint Prompt Mix:")
    for idx, idea in enumerate(ideas, start=1):
        click.echo(f"{idx}. {idea.title}")
        click.echo(f"   focus: {idea.focus}")
        if idea.tags:
            click.echo(f"   tags: {', '.join(idea.tags)}")
        click.echo("")


if __name__ == "__main__":
    main()
