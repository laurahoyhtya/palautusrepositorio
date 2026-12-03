*** Settings ***
Documentation    HTTP-level acceptance flows for the Flask web interface.
...              Start the application at ${BASE_URL} before running this suite.
Library          Collections
Library          RequestsLibrary
Suite Setup      Connect To Running Application
Suite Teardown   Delete All Sessions
Test Setup       Start With Clean Game
Test Teardown    End Current Game
Test Tags        web    http

*** Variables ***
${BASE_URL}      http://127.0.0.1:8000
${SESSION}       kps

*** Test Cases ***
Home Page Lists All Game Modes
    ${response}=    GET On Session    ${SESSION}    /
    Status Should Be    200    ${response}
    Should Contain    ${response.text}    Ihmistä vastaan
    Should Contain    ${response.text}    Tekoälyä vastaan
    Should Contain    ${response.text}    Parannettua tekoälyä vastaan

Basic AI Round Updates Moves And Score
    ${page}=    Start Game    b
    Should Contain    ${page}    Tekoälyä vastaan

    ${page}=    Submit Move    k
    Should Match Regexp
    ...    ${page}
    ...    Edellinen kierros:\\s*Pelaaja 1 valitsi\\s*Kivi ja\\s*Pelaaja 2 valitsi\\s*Paperi\\.
    Score Should Be    ${page}    0    1    0

Improved AI Round Updates Moves And Score
    ${page}=    Start Game    c
    Should Contain    ${page}    Parannettua tekoälyä vastaan

    ${page}=    Submit Move    p
    Should Match Regexp
    ...    ${page}
    ...    Edellinen kierros:\\s*Pelaaja 1 valitsi\\s*Paperi ja\\s*Pelaaja 2 valitsi\\s*Kivi\\.
    Score Should Be    ${page}    1    0    0

First Player Needs Three Wins And A Two-Point Lead
    Start Game    a
    Play Player Versus Player Round    k    s
    ${page}=    Play Player Versus Player Round    k    s

    Should Not Contain    ${page}    Peli päättyi!
    Score Should Be    ${page}    2    0    0

    ${page}=    Play Player Versus Player Round    k    s

    Should Contain    ${page}    Peli päättyi!
    Should Contain    ${page}    Pelaaja 1 voitti pelin vähintään kolmella voitolla
    Should Contain    ${page}    Valitse uusi peli
    Should Not Contain    ${page}    Tee siirto
    Score Should Be    ${page}    3    0    0

    ${page}=    Submit Move    s
    Should Contain    ${page}    Peli on jo päättynyt.
    Score Should Be    ${page}    3    0    0

Second Player Needs Three Wins And A Two-Point Lead
    Start Game    a
    Play Player Versus Player Round    k    p
    Play Player Versus Player Round    k    p
    ${page}=    Play Player Versus Player Round    k    p

    Should Contain    ${page}    Pelaaja 2 voitti pelin vähintään kolmella voitolla
    Should Not Contain    ${page}    Tee siirto
    Score Should Be    ${page}    0    3    0

Three Wins With One-Point Lead Does Not End Game For First Player
    Start Game    a
    Play Player Versus Player Round    k    s
    Play Player Versus Player Round    k    s
    Play Player Versus Player Round    k    p
    Play Player Versus Player Round    k    p
    ${page}=    Play Player Versus Player Round    k    s

    Should Not Contain    ${page}    Peli päättyi!
    Should Contain    ${page}    Tee siirto
    Score Should Be    ${page}    3    2    0

    ${page}=    Play Player Versus Player Round    k    s
    Should Contain    ${page}    Peli päättyi!
    Score Should Be    ${page}    4    2    0

Three Wins With One-Point Lead Does Not End Game For Second Player
    Start Game    a
    Play Player Versus Player Round    k    p
    Play Player Versus Player Round    k    p
    Play Player Versus Player Round    k    s
    Play Player Versus Player Round    k    s
    ${page}=    Play Player Versus Player Round    k    p

    Should Not Contain    ${page}    Peli päättyi!
    Should Contain    ${page}    Tee siirto
    Score Should Be    ${page}    2    3    0

    ${page}=    Play Player Versus Player Round    k    p
    Should Contain    ${page}    Peli päättyi!
    Score Should Be    ${page}    2    4    0

Tied Rounds Do Not Count Toward The Win Threshold
    Start Game    a
    FOR    ${ties}    IN RANGE    1    6
        Submit Move    k
        ${page}=    Submit Move    k
        Score Should Be    ${page}    0    0    ${ties}
    END

    Should Not Contain    ${page}    Peli päättyi!
    Should Contain    ${page}    Tee siirto

Player Versus Player Scores Only After Both Moves
    ${page}=    Start Game    a
    ${page}=    Submit Move    k
    Should Contain    ${page}    Siirrä vuoro toiselle pelaajalle.
    Should Not Contain    ${page}    Edellinen kierros
    Score Should Be    ${page}    0    0    0

    ${page}=    Submit Move    p
    Should Match Regexp
    ...    ${page}
    ...    Edellinen kierros:\\s*Pelaaja 1 valitsi\\s*Kivi ja\\s*Pelaaja 2 valitsi\\s*Paperi\\.
    Score Should Be    ${page}    0    1    0

Invalid Move Leaves Score Unchanged
    Start Game    b
    ${page}=    Submit Move    x
    Should Contain    ${page}    Valitse siirroksi kivi, paperi tai sakset.
    Should Not Contain    ${page}    Edellinen kierros
    Score Should Be    ${page}    0    0    0

Unknown Game Mode Returns Bad Request
    ${form}=    Create Dictionary    pelimuoto=unknown
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/aloita    data=${form}    allow_redirects=${False}
    ...    expected_status=400
    Status Should Be    400    ${response}

Ending Game Clears The Current Session
    Start Game    b
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/lopeta    allow_redirects=${False}
    Status Should Be    302    ${response}

    ${response}=    GET On Session    ${SESSION}    /peli
    Status Should Be    200    ${response}
    Should Contain    ${response.text}    Aloita uusi peli valitsemalla pelimuoto.
    Should Not Contain    ${response.text}    Pelitilanne

Game State Is Isolated Between HTTP Sessions
    Start Game    b
    Create Session    toinen-pelaaja    ${BASE_URL}    timeout=5

    ${response}=    GET On Session    toinen-pelaaja    /peli
    Status Should Be    200    ${response}
    Should Contain    ${response.text}    Valitse pelimuoto
    Should Not Contain    ${response.text}    Pelitilanne

*** Keywords ***
Connect To Running Application
    Create Session    ${SESSION}    ${BASE_URL}    timeout=5
    ${response}=    GET On Session    ${SESSION}    /
    Status Should Be    200    ${response}
    Should Contain    ${response.text}    Valitse pelimuoto

Start With Clean Game
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/lopeta    allow_redirects=${False}
    Status Should Be    302    ${response}
    GET On Session    ${SESSION}    /

Start Game
    [Arguments]    ${mode}
    ${form}=    Create Dictionary    pelimuoto=${mode}
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/aloita    data=${form}    allow_redirects=${False}
    Status Should Be    302    ${response}
    ${response}=    GET On Session    ${SESSION}    /peli
    Status Should Be    200    ${response}
    RETURN    ${response.text}

Submit Move
    [Arguments]    ${move}
    ${form}=    Create Dictionary    siirto=${move}
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/siirto    data=${form}    allow_redirects=${False}
    Status Should Be    302    ${response}
    ${response}=    GET On Session    ${SESSION}    /peli
    Status Should Be    200    ${response}
    RETURN    ${response.text}

Play Player Versus Player Round
    [Arguments]    ${first_move}    ${second_move}
    Submit Move    ${first_move}
    ${page}=    Submit Move    ${second_move}
    RETURN    ${page}

Score Should Be
    [Arguments]    ${page}    ${player_one}    ${player_two}    ${ties}
    Should Match Regexp    ${page}    <dt>Pelaaja 1</dt>\\s*<dd>${player_one}</dd>
    Should Match Regexp    ${page}    <dt>Pelaaja 2</dt>\\s*<dd>${player_two}</dd>
    Should Match Regexp    ${page}    <dt>Tasapelit</dt>\\s*<dd>${ties}</dd>

End Current Game
    ${response}=    POST On Session
    ...    ${SESSION}    /peli/lopeta    allow_redirects=${False}
    Status Should Be    302    ${response}
    GET On Session    ${SESSION}    /
