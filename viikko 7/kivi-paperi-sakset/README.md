# Kivi-Paperi-Sakset

This is a UV project. Manage dependencies and run commands through UV:

```bash
uv sync
uv run python src/index.py
```

## Robot Framework tests

Robot Framework test suites live in `tests/robot/`.

Create a new test suite with the `.robot` extension. Keep the suite under
`tests/robot/` and use the Robot Framework `Process` library for command-line
application tests. For example:

```robot
*** Settings ***
Library    Process

*** Test Cases ***
Application starts
    ${result}=    Run Process    uv    run    python    src${/}index.py
    ...    cwd=${CURDIR}${/}..${/}..
    ...    stdin=q
    Should Be Equal As Integers    ${result.rc}    0
```

Install dependencies and run all Robot Framework tests:

```bash
uv sync
uv run robot .\tests\
```

The suite tests both the command-line application and the Flask web interface.
The web tests start the app on port 5001 and verify the Rock, Paper, and
Scissors controls, score updates, and that a game ends when either player
reaches five wins.

Open `results/report.html` in a browser to view the test report. Robot output,
including `results/`, is generated locally and should not be committed.

## Development

- Utilize the existing game classes and code as much as possible.
- Do not re-implement the existing game logic, such as move validation,
  scoring, or AI behavior.
- Tests must not be overridden or manipulated to make them pass. Implement
  and correct the application behavior instead.
- If the application is given a web/server interface on macOS, do not use
  port 5000, because port 5000 is reserved on Mac. Use another port, such as
  5001, instead.