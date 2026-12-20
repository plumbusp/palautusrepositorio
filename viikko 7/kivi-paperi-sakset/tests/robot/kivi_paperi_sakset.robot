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

Player Versus Player Game Ends When First Player Wins Five Rounds
    ${input}=    Set Variable    a\nk\ns\nk\ns\nk\ns\nk\ns\nk\ns\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 5 - 0
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 6 - 0

Player Versus Player Game Ends When Second Player Wins Five Rounds
    ${input}=    Set Variable    a\nk\np\nk\np\nk\np\nk\np\nk\np\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 0 - 5
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 0 - 6

Player Versus AI Game Ends At Five Wins
    ${input}=    Set Variable    b\ns\nk\np\ns\nk\nq\n
    ${result}=    Run Process    uv    run    python    ${APP}
    ...    cwd=${PROJECT_ROOT}
    ...    stdin=${input}
    Should Be Equal As Integers    ${result.rc}    0
    Should Contain    ${result.stdout}    Pelitilanne: 5 - 0
    Should Contain    ${result.stdout}    Kiitos!
    Should Not Contain    ${result.stdout}    Pelitilanne: 6 - 0
