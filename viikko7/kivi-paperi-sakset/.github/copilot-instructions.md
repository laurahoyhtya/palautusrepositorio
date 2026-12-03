# Copilot instructions

## Project commands

- This is a `uv` project and requires Python 3.14 or newer (`.python-version` is `3.14`).
- Run the game from the project root with `uv run python src/index.py`.
- Run the web interface from the project root with `uv run python src/web_app.py`; it binds to `127.0.0.1:8000`. Keep it running in one terminal while running Robot tests in another.
- Run the full HTTP acceptance suite with `uv run robotcode robot -d results tests/`.
- Run unit tests for session expiry and AI behavior with `PYTHONPATH=src uv run python -m unittest discover -s tests`.
- Run one test by long name with `uv run robotcode robot -d results -bl 'Tests.Web Ui.Home Page Lists All Game Modes' tests/`.
- There are no build or lint commands. Robot tests use RequestsLibrary to exercise server-rendered pages, form routes, game modes, and session behavior; they do not drive a browser.

## Architecture

- `src/index.py` is the console entry point. It reads a game-mode choice and delegates creation to `pelin_tehdas.luo_peli`, which selects player-vs-player, basic-AI, or improved-AI play.
- `src/web_app.py` creates the Flask app and handles browser routes. It keeps active game objects in process memory, keyed by a signed browser session; ending the game removes the object.
- `KiviPaperiSakset` in `src/kivi_paperi_sakset.py` owns move validation, the shared single-round operation, and the finish condition (at least three wins and a two-win lead). `pelaa()` adapts that operation to console input/output, while the web routes call `pelaa_kierros()` directly.
- `Tuomari` in `src/tuomari.py` remains the shared scoring authority. `pelin_tehdas.PELIMUODOT` is the source for mode names and game classes used by both interfaces.
- `KPSTekoaly` adapts existing AI strategies to the shared round operation. `Tekoaly` cycles through moves; `TekoalyParannettu` remembers up to ten player moves and uses observed transitions to choose a counter-move.

## Codebase conventions

- Python modules are flat under `src/` and imported by module name (for example, `from tuomari import Tuomari`). Keep Flask templates in `src/templates/` and static files in `src/static/`.
- Robot Framework HTTP acceptance tests live in `tests/`; run them against the local server at `http://127.0.0.1:8000`.
- Names and console messages are in Finnish. The move abbreviations are `k` (kivi/rock), `p` (paperi/paper), and `s` (sakset/scissors); validation, AI strategies, and scoring rely on these exact values.
- Add game modes through `pelin_tehdas.PELIMUODOT` and the existing `KiviPaperiSakset` subclasses. Keep move validation, round scoring, and AI behavior in the shared game classes; do not duplicate game rules in Flask routes or templates.
- AI strategies expose `anna_siirto()` and `aseta_siirto(siirto)`; preserve the adapter pattern so game flow can reuse alternate strategies.
- Keep server-side game state temporary and in memory unless the user asks for persistence. The local web server must use port 8000, not macOS port 5000.
