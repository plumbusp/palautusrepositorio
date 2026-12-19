# Kivi-Paperi-Sakset

This is a UV project. Manage dependencies and run commands through UV:

```bash
uv sync
uv run python src/index.py
```

## Web interface

Start the Flask web interface on port 5001:

```bash
uv run python src/app.py
```

Open <http://127.0.0.1:5001>. The interface is plain HTML and CSS and does
not use JavaScript. It supports two-player games and both built-in AI modes.
Port 5001 avoids port 5000, which is reserved on macOS.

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
uv run robot --outputdir results tests/robot
```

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