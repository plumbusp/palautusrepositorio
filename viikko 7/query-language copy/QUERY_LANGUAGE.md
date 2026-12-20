# Query language

The query-language project can select players with a query string. `parse()`
translates the string into a matcher built with the existing `QueryBuilder`.
The resulting matcher can be passed to `Statistics.matches()`.

## Syntax

```text
query          := conjunction ("or" conjunction)*
conjunction    := condition ("and" condition)*
condition      := "team" "=" team_code
                | numeric_attribute ">=" integer
                | numeric_attribute "<" integer
numeric_attribute := "goals" | "assists" | "points"
```

`and` and `or` must be lowercase. `and` binds more strongly than `or`, so
conjunctions are evaluated as groups before they are combined with `or`.
Whitespace around operators is optional.

Examples:

```text
team = NYR
goals >= 10
assists >= 10 and goals < 10
team = PHI and assists >= 10 and goals < 10 or team = EDM and points >= 50
```

The last query means:

```text
(team = PHI and assists >= 10 and goals < 10)
or
(team = EDM and points >= 50)
```

The precedence for that query can be represented as:

```mermaid
flowchart TD
    OR["or"]
    OR --> PHI["and conjunction"]
    OR --> EDM["and conjunction"]
    PHI --> PHI_TEAM["team = PHI"]
    PHI --> PHI_ASSISTS["assists >= 10"]
    PHI --> PHI_GOALS["goals < 10"]
    EDM --> EDM_TEAM["team = EDM"]
    EDM --> EDM_POINTS["points >= 50"]
```

Parentheses and operators other than those listed above are not supported.
Team codes must start with an ASCII letter or underscore; subsequent
characters may also include digits and hyphens. Numeric values are non-negative
integers. `parse()` raises `ValueError` for a non-string input, malformed
queries, unsupported attributes, or unsupported operators.

## Usage

Run code from the project's `src` directory so its modules are importable:

```python
from query_parser import parse
from statistics import Statistics
from player_reader import PlayerReader

reader = PlayerReader("https://studies.cs.helsinki.fi/nhlstats/2024-25/players.txt")
stats = Statistics(reader)

matcher = parse("team = NYR and goals >= 10 and goals < 20")
for player in stats.matches(matcher):
    print(player)
```

For the example data, the query selects these players:

```text
Alexis Lafrenière    NYR          17 + 28 = 45
Jonny Brodzinski     NYR          12 + 7  = 19
Adam Fox             NYR          10 + 51 = 61
```

## How it is implemented

`query_parser.py` tokenizes the input, then parses `or` expressions as a
sequence of `and` conjunctions. Each condition is translated into a method call
on `QueryBuilder`: `plays_in()`, `has_at_least()`, or `has_fewer_than()`.
Conjunctions are built as separate builder chains, and `one_of()` combines
those chains for `or`. Finally, `build()` returns the matcher used by
`Statistics.matches()`. The parser does not reimplement matcher evaluation.

```mermaid
flowchart LR
    QUERY["Query string"] --> TOKENS["Tokenize"]
    TOKENS --> OR_PARSE["Parse or expressions"]
    OR_PARSE --> AND_PARSE["Parse and conjunctions"]
    AND_PARSE --> CONDITIONS["Parse conditions"]
    CONDITIONS --> BUILDER["Build QueryBuilder chains"]
    BUILDER --> MATCHER["Build matcher"]
    MATCHER --> FILTER["Statistics.matches()"]
```

## Tests

Run the unit tests from PowerShell at the repository root:

```powershell
Push-Location '.\viikko 6\query-language\src'
python -m unittest discover -s tests -v
Pop-Location
```
