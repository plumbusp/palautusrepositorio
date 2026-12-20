*** Settings ***
Documentation     HTTP acceptance tests for the Flask web interface.
Library           Process
Library           RequestsLibrary
Suite Setup       Start Web Application
Suite Teardown    Stop Web Application


*** Variables ***
${PROJECT_ROOT}    ${CURDIR}${/}..${/}..
${BASE_URL}        http://127.0.0.1:5001


*** Test Cases ***
Start Page Shows Game Modes
    ${response}=    GET On Session    web    /
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    Tekoälyä vastaan
    Should Contain    ${response.text}    Kaksi pelaajaa

Two Player Page Shows Rock Paper Scissors Buttons
    ${data}=    Create Dictionary    mode=kaksinpeli
    POST On Session    web    /new    data=${data}
    ${response}=    GET On Session    web    /
    Should Contain    ${response.text}    Ensimmäisen pelaajan siirto
    Should Contain    ${response.text}    Toisen pelaajan siirto
    Should Contain    ${response.text}    Rock
    Should Contain    ${response.text}    Paper
    Should Contain    ${response.text}    Scissors

Two Player Move Updates The Score
    ${data}=    Create Dictionary    mode=kaksinpeli
    POST On Session    web    /new    data=${data}
    ${move}=    Create Dictionary    first_move=k    second_move=p
    ${response}=    POST On Session    web    /move    data=${move}
    Should Be Equal As Integers    ${response.status_code}    200
    Should Contain    ${response.text}    0</strong> - <strong>1
    Should Contain    ${response.text}    Kierroksia: 1

Game Ends When A Player Wins Five Rounds
    ${data}=    Create Dictionary    mode=kaksinpeli
    POST On Session    web    /new    data=${data}
    ${move}=    Create Dictionary    first_move=k    second_move=s
    FOR    ${index}    IN RANGE    5
        POST On Session    web    /move    data=${move}
    END
    ${response}=    GET On Session    web    /
    Should Contain    ${response.text}    Ensimmäinen pelaaja voitti!
    Should Contain    ${response.text}    Kierroksia: 5
    Should Not Contain    ${response.text}    Pelaa kierros

Invalid Move Ends A Two Player Game
    ${data}=    Create Dictionary    mode=kaksinpeli
    POST On Session    web    /new    data=${data}
    ${move}=    Create Dictionary    first_move=k    second_move=x
    POST On Session    web    /move    data=${move}
    ${response}=    GET On Session    web    /
    Should Contain    ${response.text}    Virheellinen siirto. Peli päättyi.
    Should Contain    ${response.text}    Kierroksia: 0
    Should Not Contain    ${response.text}    Pelaa kierros

Move Submitted After Win Is Ignored
    ${data}=    Create Dictionary    mode=kaksinpeli
    POST On Session    web    /new    data=${data}
    ${move}=    Create Dictionary    first_move=k    second_move=s
    FOR    ${index}    IN RANGE    5
        POST On Session    web    /move    data=${move}
    END
    POST On Session    web    /move    data=${move}
    ${response}=    GET On Session    web    /
    Should Contain    ${response.text}    Kierroksia: 5
    Should Not Contain    ${response.text}    Kierroksia: 6


*** Keywords ***
Start Web Application
    Create Session    web    ${BASE_URL}
    Start Process    uv    run    python    src${/}app.py
    ...    cwd=${PROJECT_ROOT}
    ...    alias=web_app
    Wait Until Keyword Succeeds    10s    500ms
    ...    GET On Session    web    /

Stop Web Application
    Terminate Process    web_app
