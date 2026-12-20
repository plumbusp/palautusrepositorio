---
name: ui-testaus
description: Tests the rock-paper-scissors (kivi-paperi-sakset) web UI in a real browser using the Playwright MCP server. Use when the UI has changed, after any change to src/app.py or templates, or when the user asks to test, check or verify the UI.
---

# UI testing

## Starting the app
1. From the `kivi-paperi-sakset` directory run `uv run python src/app.py` (run it in the background).
2. The app listens on http://127.0.0.1:5001 (never port 5000).
3. Stop the app when testing is done.

## How to test
Use the Playwright MCP tools to drive the browser. Do not just read the HTML.

Test at least these cases:
- Human vs human: play a full game, both players choosing moves.
- Easy AI: play a full game against the computer.
- Hard AI: play a full game against the computer.
- Game end: the game ends only when a player has at least 3 wins and a 2-win lead (or the current end rule in the code); check the end message and that no more moves are accepted.
- Invalid input: submit an invalid move (for example a value other than k, p or s) and check the app handles it without an error page.
- Reset / new game: the reset button starts a fresh game with scores at zero.

## Reporting
Finish with a list of every tested case and its result (OK / problem), and describe any UI problems found, with what you did and what you saw.
