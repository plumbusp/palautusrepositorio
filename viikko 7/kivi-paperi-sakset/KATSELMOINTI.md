# Code review

## 1. Design principles (part 4)

- **The improved AI can choose a response for the wrong move count.** In [src/tekoaly_parannettu.py:43](src/tekoaly_parannettu.py#L43), the comparisons use `or`. For example, with counts `k=4`, `p=3`, and `s=5`, the AI chooses paper even though scissors is most frequent. The comment says to choose paper only when rock is most frequent, scissors only when paper is most frequent, and rock otherwise. Compare against both other counts with `and`.
- **Move validation is duplicated.** The same validation is implemented in [src/kps_pelaaja_vs_pelaaja.py:24](src/kps_pelaaja_vs_pelaaja.py#L24) and [src/kps_tekoaly.py:35](src/kps_tekoaly.py#L35). Put it in one shared helper so the two game modes cannot drift apart.
- **There are unused imports.** [src/kps_tekoaly.py:2](src/kps_tekoaly.py#L2) and [src/kps_tekoaly.py:3](src/kps_tekoaly.py#L3) import AI classes that this module does not use. Remove them; game creation already happens in `src/index.py`.

The main responsibilities are otherwise separated clearly: `Tuomari` records game results, the game classes run rounds, and Flask routes handle web requests.

## 2. Tests

- **The improved AI has no focused tests.** [tests/test_app.py:38](tests/test_app.py#L38) checks the basic AI only. Add tests for `TekoalyParannettu`'s prediction, ties between move counts, and memory limit behavior.
- **A draw does not clear a win streak.** [src/tuomari.py:17](src/tuomari.py#L17) increments the draw count without resetting either strike, while [src/tuomari.py:48](src/tuomari.py#L48) uses that strike to end the game. If “two wins in a row” means consecutive rounds, a draw between wins should break the streak. Clarify the intended rule, then reset the streak on a draw and test that case.
- **The README describes an outdated rule.** [README.md:40](README.md#L40) says the game ends at five wins. The current rule is at least three wins and a two-win streak; update the README.

The current tests cover both players winning, the 3–2 case where a streak is not yet complete, and CLI/web termination. The latest test runs passed: pytest **12 passed** and Robot Framework **14 passed**.

## 3. Security

- **The Flask signing key is hard-coded.** [src/app.py:16](src/app.py#L16) uses a known value as `SECRET_KEY`. If the app is deployed, someone who knows the value may forge Flask session cookies. Load a strong key from deployment configuration and do not use this fallback in production.
- **The CLI game selector accepts any input ending in `a`, `b`, or `c`.** [src/index.py:12](src/index.py#L12) checks only the last character, so an input like `abc` selects mode `c` instead of exiting as the prompt promises. Validate the whole trimmed input against the allowed choices.
- **Old web games stay in memory.** [src/app.py:40](src/app.py#L40) adds every new game to a process-wide dictionary, while [src/app.py:97](src/app.py#L97) only removes the session's game ID. Repeated requests can grow the dictionary indefinitely. Remove old game records or give them an expiry.

The app starts with `debug=False` at [src/app.py:104](src/app.py#L104). Web game modes and moves are also checked before use in [src/app.py:28](src/app.py#L28), [src/app.py:62](src/app.py#L62), and [src/app.py:69](src/app.py#L69).

## Files reviewed

### Source and UI

- [src/index.py](src/index.py)
- [src/app.py](src/app.py)
- [src/kps_pelaaja_vs_pelaaja.py](src/kps_pelaaja_vs_pelaaja.py)
- [src/kps_tekoaly.py](src/kps_tekoaly.py)
- [src/tekoaly.py](src/tekoaly.py)
- [src/tekoaly_parannettu.py](src/tekoaly_parannettu.py)
- [src/tuomari.py](src/tuomari.py)
- [src/static/style.css](src/static/style.css)
- [src/templates/index.html](src/templates/index.html)

### Tests

- [tests/test_app.py](tests/test_app.py)
- [tests/test_tuomari.py](tests/test_tuomari.py)
- [tests/robot/kivi_paperi_sakset.robot](tests/robot/kivi_paperi_sakset.robot)
- [tests/robot/web_interface.robot](tests/robot/web_interface.robot)

### Other project files

- [README.md](README.md)
- [pyproject.toml](pyproject.toml)
- [.github/prompts/katselmointi.prompt.md](.github/prompts/katselmointi.prompt.md)
