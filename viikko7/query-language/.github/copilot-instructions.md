# Copilot instructions

The commands and design notes below apply to project`viikko6/query-language`.

## Build, test, and run

From `viikko6/query-language`, run the example with:

```sh
python src/index.py
```

Use Python 3.14 or newer, as required by `pyproject.toml`. The example fetches NHL player data from a remote URL, so it needs network access. The project has no configured build, test, or lint commands; unit tests use Python's standard-library `unittest`.

Run the unit tests with:

```sh
PYTHONPATH=src python -m unittest discover -s tests
```

## Architecture

- `src/player_reader.py` downloads and parses semicolon-separated player records into `Player` objects from `src/player.py`. A player's `points` are computed as goals plus assists.
- `src/statistics.py` loads and retains the reader's player list when `Statistics` is constructed. Its `matches` method filters that list by calling a matcher's `test(player)` method.
- `src/matchers.py` provides individual predicates (`PlaysIn`, `HasAtLeast`, `HasFewerThan`) and compositors (`And`, `Or`, `Not`); `All` matches every player.
- `src/query_builder.py` builds those matchers into queries. `src/index.py` demonstrates direct matcher composition and fluent queries against the same `Statistics` interface.
- `src/query_parser.py` parses string queries into matcher trees using `QueryBuilder`, with `and` binding more strongly than `or`.

## Project conventions

- Matchers share the `test(player)` interface, and `And`/`Or` accept matchers as positional arguments. Keep new query conditions compatible with that interface so they work both directly and through `Statistics.matches`.
- `QueryBuilder` is immutable-style: each filtering method returns a new builder by appending to its matcher tuple. `build()` returns `All` for an empty query and otherwise combines conditions with `And`; `one_of()` combines built subqueries with `Or`.
- Source modules use bare imports such as `from matchers import ...`. Run the example as `python src/index.py` from the project directory so those imports resolve as intended.
