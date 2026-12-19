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
    Should Contain    ${result.stdout}    Ensimmäisen pelaajan siirto
    Should Contain    ${result.stdout}    Toisen pelaajan siirto
    Should Contain    ${result.stdout}    Pelitilanne: 0 - 1
    Should Contain    ${result.stdout}    Kiitos!
