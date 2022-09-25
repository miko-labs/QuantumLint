# Architecture notes

QuantumLint lives in a tight circle of three layers:

1. **Corpus layer (`data/`)** – holds the prompt list that mixes domain labels so the generator can rotate between web2, web3, AI, trading, and science ideas.
2. **Core layer (`src/quantumlint/`)** – `PromptGenerator` centralizes corpus loading and shapes `PromptIdea` dataclass instances for downstream use.
3. **Surface layer (`bin/quantumlint.py`, `scripts/`)** – the CLI prints a small plan, and the sampler script experiments with turning the corpus into a weekly study schedule.

This book-of-lists layout keeps the repo lightweight, mirroring the solo experiments I want to keep in the evenings.
