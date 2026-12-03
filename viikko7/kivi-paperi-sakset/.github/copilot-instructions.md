# Copilot instructions

## Project commands

- This is a `uv` project and requires Python 3.14 or newer (`.python-version` is `3.14`); `pyproject.toml` declares no dependencies.
- Run the game from the project root with `uv run python src/index.py`.
- There is no configured build or lint command, test runner, or test file in this project. Consequently, there is no single-test command.

## Architecture

- `src/index.py` is the console entry point. It reads a game-mode choice and delegates creation to `pelin_tehdas.luo_peli`, which selects player-vs-player, basic-AI, or improved-AI play.
- `KiviPaperiSakset` in `src/kivi_paperi_sakset.py` owns the shared round loop: it gets both moves, validates them (`k`, `p`, or `s`), records valid rounds, and prints the score. Game modes subclass it and supply the second player's move.
- `Tuomari` in `src/tuomari.py` tracks each player's wins and ties. It is the shared scoring authority for all game modes.
- `KPSTekoaly` adapts an AI strategy to the game loop. `Tekoaly` cycles through moves; `TekoalyParannettu` remembers up to ten player moves and uses observed transitions to choose a counter-move. `KPSParempiTekoaly` combines that strategy with the same game-mode adapter.

## Codebase conventions

- Source files are flat modules under `src/`, imported by module name (for example, `from tuomari import Tuomari`). Preserve this layout and invoke the program as `uv run python src/index.py` from the project root.
- Names and console messages are in Finnish. The move abbreviations are `k` (kivi/rock), `p` (paperi/paper), and `s` (sakset/scissors); validation, AI strategies, and scoring rely on these exact values.
- Add game modes by subclassing `KiviPaperiSakset` and implementing `_toisen_siirto`. AI strategies expose `anna_siirto()` and `aseta_siirto(siirto)`; the adapter accepts a strategy object, allowing alternative strategies to reuse the same game flow.
- Reuse the existing game loop, judge, factory, and AI abstractions; do not duplicate or reimplement game logic.
- If adding server functionality, do not use port 5000 on macOS; choose another port.
