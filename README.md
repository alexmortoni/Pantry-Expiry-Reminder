Pantry Expiry Reminder

A small, solo-style CLI to track pantry items and get reminded before they expire. Built as a weekend and evening tinkering project. No runtime guarantees; code is intended as a learning sandbox and a personal utility.

Features (incremental):
- Add pantry items with names, quantities, and expiry dates
- List items and see upcoming expiries
- Simple JSON file storage in the project directory
- Planned: configurable reminder window, basic import/export

Quick start (conceptual):
- `python -m pantry add "Milk" 2025-05-20 --qty 1`
- `python -m pantry list --soon 7`

Structure:
- `pantry/` – CLI and library code
- `data/` – local JSON database (ignored by Git)
- `tests/` – lightweight tests

This repo evolves in small commits to mirror a realistic solo workflow.


# Dev notes
Known limitations: no concurrency; JSON only.
