*** Settings ***
Documentation    Game factory accepts only the configured mode identifiers.
Library          ../src/pelin_tehdas.py

*** Test Cases ***
Factory Accepts Exact Mode Identifier
    ${game}=    Luo Peli    a
    Should Not Be Equal    ${game}    ${None}

Factory Rejects Input That Merely Ends With A Mode Identifier
    ${game}=    Luo Peli    unexpected-a
    Should Be Equal    ${game}    ${None}
