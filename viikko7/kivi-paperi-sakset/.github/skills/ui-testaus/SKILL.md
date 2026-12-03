---
name: ui-testaus
description: 'Test the application web UI in a browser using Playwright MCP. Use when the UI has changed or when asked to test the UI.'
---

# Browser UI Testing

Test the application's visible user flows in a browser. Do not replace browser testing with HTTP requests or Robot Framework's RequestsLibrary: those tests do not verify that the UI works.

1. Start the project from its root directory with `uv run python src/web_app.py`. The application runs at `http://127.0.0.1:8000`. If the server is already running, use it instead of starting another instance.
2. Open the URL using Playwright MCP browser tools. Use the page view or accessibility tree to locate controls, and interact through the browser (navigation, clicks, and form input). Take screenshots when useful. Do not infer success from the HTTP status alone.
3. Start on the home page and verify that all three game modes are available: Ihmistä vastaan, Tekoälyä vastaan, and Parannettua tekoälyä vastaan. Start each mode using its UI button and check the game view, turn state, move options, and score.
4. Play at least one round in each game mode. In player-versus-player mode, verify that the first move does not yet change the score and that the round and score display correctly after the second player's move. In AI modes, verify that the round result and score update after a move. Do not assume the AI will choose a specific move unless its strategy guarantees it.
5. Test the game-ending condition in player-versus-player mode using controlled moves: three wins with a two-win lead ends the game, while three wins with a one-win lead does not. After the game ends, verify that the winner is announced, the move form is no longer available, and another move does not change the score. Also test that the game can be ended and restarted.
6. Test an invalid move (`x`) and verify that an error message appears and neither the score nor the last round changes. Since the UI radio buttons only allow the values `k`, `p`, and `s`, use the Playwright MCP browser context to submit invalid form data if needed, then verify the error in the browser.
7. Check the UI layout at a standard desktop viewport and a narrow mobile viewport. Verify that text and buttons are visible and usable and do not overlap.

Briefly report the situations tested and the result of each (passed / failed / not tested). For failures, include reproduction steps, the expected and actual results, and any relevant browser-console error or screenshot. Also state if the server or browser MCP could not be used; do not mark an untested situation as passed.
