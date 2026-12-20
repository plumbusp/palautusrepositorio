*** Settings ***
Documentation     Acceptance tests for the Kivi-Paperi-Sakset command-line application.
Library           Process


*** Variables ***
${PROJECT_ROOT}    ${CURDIR}${/}..${/}..
${APP}             src${/}index.py


*** Test Cases ***
Application Starts And Can Be Closed
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=q
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Valitse pelataanko

Player Versus Player Round Can Be Played
    ${input}=    Set Variable    a\nk\np\nx\nx\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 0 - 1
    Should Contain    ${result.stdout}    Kiitos!

Invalid Game Mode Terminates The Application
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=x
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Valitse pelataanko
    Should Not Contain    ${result.stdout}    Ensimmäisen pelaajan siirto

Player Versus Player Game Ends After First Player Gets Three Wins And Two In A Row
    ${input}=    Set Variable    a\nk\ns\nk\np\nk\ns\nk\ns\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 3 - 1
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 4 - 1

Player Versus Player Game Ends After Second Player Gets Three Wins And Two In A Row
    ${input}=    Set Variable    a\nk\np\nk\ns\nk\np\nk\np\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 1 - 3
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 1 - 4

Player Versus Player Game Continues Until Two Wins In A Row
    ${input}=    Set Variable    a\nk\ns\nk\np\nk\ns\nk\np\nk\ns\nk\np\nk\ns\nk\ns\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 3 - 2
    Should Contain    ${result.stdout}    Pelitilanne: 5 - 3

Player Versus AI Game Ends After Three Wins And Two In A Row
    ${input}=    Set Variable    b\nk\nk\np\ns\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 3 - 1
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 4 - 1
