
## How was the use of the Playwright MCP server, and did the agent encounter any problems with the browser?

I couldn't enable the server throught he VSCode and did it throught the command line. Playwright worked really well, and ther were no problems. 

## Did the agent enable the skills without a separate request? How did the wording of the description affect this?
Yes. I used an AI model (Claude Sonnet) to help me draft the skill description and it was able to read it really well. I tested it both with opencode and copilot. Copilot did not find some issues in the UI that Opencode did.

## When would you use skills, when would you use a prompt file, and when would you use a help file?
I would use skills for repeated actions, prompt file for a one-time action that die to complexity I need to describe in more details and specify more thinfs, an a help file for intructions that I want my AI to always follow

## Outputs of AI models
### Output of opencode:
 Tested all three modes in the browser; app started on port 5001 and was stopped afterward.
- Human vs human: OK — 4 rounds, correct scoring (3–1), winner message, both move choices shown, move form removed.
- Easy AI: OK — 3 rounds, AI played Paper/Scissors/Rock in sequence, 3–0 win, correct end state.
- Hard AI: OK — 3 rounds, AI adapted (Kivi/Kivi/Sakset), 3–0 win, correct end state.
- Game end / no more moves: OK — ends at 3 wins with a 2-win lead; a direct POST /move after the end left rounds at 3 and showed no form.
- Invalid input: OK — first_move=x returned HTTP 200 with “Virheellinen siirto. Peli päättyi.”, no error page.
- Reset: OK — “Palaa alkuun” returned to mode selection and new games started 0–0, 0 rounds.
Problem found: in src/static/style.css:77, .move-buttons input { position: absolute; opacity: 0; } stacks all three radios at the same coordinates, so clicking the left edge of the visible “Rock” button actually selects Sakset (confirmed: first-s became checked). Center label clicks work, but this is a real mis-click risk. Minor: console shows a 404 for /favicon.ico.
I couldn't inspect the screenshot visually because this model doesn't support image input.

### Output of Copilot (no chnage to code):

copilot run UI testing completed at http://127.0.0.1:5001.

Human vs human: OK — played a full game; first player won 3–0 and moves disappeared at game end.
Easy AI: OK — played a full game; computer won 3–0.
Hard AI: OK — played a full game; computer won 3–1.
Invalid input: OK — displayed “Virheellinen siirto. Peli päättyi.” without an error page.
Reset/new game: OK — scores and rounds reset to zero.
Game-end rule: OK — games ended and move controls disappeared after the winning score was reached.
No UI problems were found. The app was stopped after testing.

### Output of Copilot (little html chnage (bug) to the code):

The application does not work after the change.

Problem: the “Aloita peli” button has pointer-events: none.
A real browser click fails because the button cannot receive pointer events.
The button remains visible and enabled but cannot start a game.
The app itself responds with HTTP 200.
The change likely caused this issue at index.html.

