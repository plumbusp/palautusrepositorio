# Review: tennis_refactoring → main
Reviewer: Claude Sonnet agent, given only the PR description and the diff.

**Verdict: Request changes.** A reasonable start, but the description contradicts the diff and some changes make the code less clear.

## Findings (most important first)

1. **Description and diff disagree about the tests and the API** (`tests/tennis_game_test.py`, `index.py`)
   The description says `game.player_1.won_point()` was changed to `game.won_point("player1")`. The diff does the opposite: it removes `TennisGame.won_point` and changes the tests and index.py from `game.won_point("player1")` to `game.player_1.won_point()`. That's a public API break, and the description claims the reverse.
   → Fix the description. Better: keep `TennisGame.won_point(player_name)` and have it delegate to the right `Player`. Then the tests and index.py don't need to change at all.

2. **Leaky encapsulation.** Callers now reach into `game.player_1.won_point()`, the opposite of "encapsulation of Player class" (a Law of Demeter violation). → Restore the method on `TennisGame`.

3. **Point-name constants misused.** `i == self.fifteen`, `minus_result == self.fifteen`, `-self.fifteen`, `>= self.thirty` are loop indices and score differences, not tennis scores. They only work because 1 and 2 happen to match. → Use plain or properly named values for differences, or remove the loop and handle the two players explicitly.

4. **Magic number 4 still there** (`>= 4`, the winning threshold). → Add a constant, e.g. `WIN_THRESHOLD`.

5. **Constants as instance attributes.** `self.love` etc. are the same for every game and can be reassigned by accident. → Module- or class-level constants (`LOVE = 0`), or an Enum.

6. **Layout.** `Player` is appended right after `return score`, with no blank lines. → Move it above `TennisGame` or into its own `player.py`.

7. **Dead code and style.** `_name` is stored but never used. `score()` could be a property. There are stray blank lines and trailing whitespace in `__init__`, `=name` and `+=1` spacing, and no newline at the end of the file. `temp_score` and the `for` loop are leftover complexity. → Run a formatter.

8. **`uv.lock` (+79 lines)** is unexplained and unrelated to the refactor. → Explain why it changed, or remove it from the PR.

9. **Tests.** Only call sites changed, which is fine for a pure refactor. A small `Player` unit test would be good.

## Suggested PR description (matching the current diff)

> ## What
> Refactors `viikko 5/tennis`. Extracts a `Player` class (name, points, `won_point()`, `score()`). `TennisGame` now holds `player_1` and `player_2` instead of `m_score1` and `m_score2`. Score-name constants (`love`, `fifteen`, `thirty`, `forty`) replace some magic numbers in `get_score()`.
>
> ## API change
> `TennisGame.won_point(player_name)` is removed. Callers now use `game.player_1.won_point()` and `game.player_2.won_point()`. `index.py` and the `play_game` test helper are updated accordingly. No test assertions changed.
>
> ## Dependencies
> `TennisGame` uses `Player`. `index.py` uses `TennisGame`.
>
> ## Why
> Separate per-player state from game scoring logic and improve readability.
>
> ## Testing
> Ran pytest after each step; all tests pass.
>
> ## Other
> `uv.lock` changed (explain why).

## What's good
- Extracting `Player` is a sensible direction.
- Small steps with tests after each one is good practice, and the scoring behavior appears unchanged.
