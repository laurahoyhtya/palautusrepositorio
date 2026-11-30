# Query Language Parser

The query language lets you describe player searches as text and convert them
into a matcher with `parse`. The resulting matcher can be passed directly to
`Statistics.matches`:

```python
from query_parser import parse

matcher = parse("team = NYR and goals >= 10 and goals < 20")
for player in stats.matches(matcher):
    print(player)
```

## Query Language Syntax

A query consists of one or more conditions, joined with the `and` and `or`
operators. `and` has higher precedence than `or`: conditions are first grouped
by AND, and those groups are then combined with OR.

```text
query        ::= conjunction ("or" conjunction)*
conjunction  ::= condition ("and" condition)*
condition    ::= "team" "=" TEAM
               | ATTRIBUTE ">=" INTEGER
               | ATTRIBUTE "<" INTEGER

ATTRIBUTE    ::= "goals" | "assists" | "points"
TEAM         ::= identifier
INTEGER      ::= digit+
```

The grammar is case-sensitive: keywords and attributes must be lowercase
(`and`, `or`, `goals`), while a team code must exactly match the player's team
code. Parentheses are not supported.

| Condition | Meaning |
| --- | --- |
| `team = NYR` | The player's team is NYR. |
| `goals >= 10` | The player has at least 10 goals. |
| `assists >= 10` | The player has at least 10 assists. |
| `points >= 50` | The player has at least 50 points. |
| `goals < 20` | The player has fewer than 20 goals. |

For example, this query selects NYR players with 10–19 goals:

```python
matcher = parse("team = NYR and goals >= 10 and goals < 20")
```

OR branches can be combined in a single query:

```python
matcher = parse(
    "team = PHI and assists >= 10 and goals < 10 "
    "or team = EDM and points >= 50"
)
```

This is equivalent to:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

The grouping of the `and` and `or` conditions is shown below:

```mermaid
flowchart TD
    OR["OR"]
    AND_PHI["AND"]
    AND_EDM["AND"]
    OR --> AND_PHI
    OR --> AND_EDM
    AND_PHI --> PHI["team = PHI"]
    AND_PHI --> ASSISTS["assists >= 10"]
    AND_PHI --> GOALS["goals < 10"]
    AND_EDM --> EDM["team = EDM"]
    AND_EDM --> POINTS["points >= 50"]
```

`Statistics.matches` preserves the original player order. Therefore, result
ordering may vary depending on the player data file.

## How the Implementation Works

The parser is implemented in `src/query_parser.py`. It reads the query one
token at a time, recognizes the conditions, and builds matchers with the
existing `QueryBuilder` methods. Matcher comparison and filtering logic is not
reimplemented.

```mermaid
flowchart TD
    INPUT["Query string"] --> TOKENIZE["_tokenize: tokens"]
    TOKENIZE --> PARSE_OR["parse: OR branches"]
    PARSE_OR --> PARSE_AND["_parse_conjunction: AND group"]
    PARSE_AND --> CONDITION["_parse_condition: condition tuples"]
    CONDITION --> BUILD["_build_conjunction: QueryBuilder methods"]
    BUILD --> ONE["Single branch: build()"]
    BUILD --> MANY["Multiple branches: one_of(...).build()"]
    ONE --> MATCHER["Matcher"]
    MANY --> MATCHER
    MATCHER --> FILTER["stats.matches(matcher)"]
```

In detail:

1. `_tokenize` separates comparison operators, identifiers, and integers.
   An unrecognized character raises `ValueError`.
2. `parse` reads the OR branches. Each branch is parsed by
   `_parse_conjunction`, which collects one or more `and` conditions.
3. `_parse_condition` checks that each condition follows the supported syntax.
   The supported numeric attributes are `goals`, `assists`, and `points`.
4. `_build_conjunction` maps a team condition to `plays_in`, a `>=` condition
   to `has_at_least`, and a `<` condition to `has_fewer_than`. Multiple OR
   branches are combined using `QueryBuilder.one_of`.

An empty query, invalid syntax, unknown numeric attribute, or unsupported
operator raises `ValueError`.

## Running the Examples and Tests

`src/index.py` includes direct matcher examples and both string queries. The
program fetches player data from the network:

```sh
python src/index.py
```

Run the unit tests from the project directory:

```sh
PYTHONPATH=src python -m unittest discover -s tests
```
