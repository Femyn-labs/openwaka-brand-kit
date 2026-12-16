# Button

Pill-shaped buttons: Waka blue for the one action, ink for the second, ghost for the rest.

- Shape: `radius-pill`, 52 px tall on the web (64 px on a 1920 canvas), Inter 600.
- Blue: `waka` ground, `white` text, `shadow-blue` under it. One per frame or section.
- Ink: `ink` ground, `white` text. The second action, such as "Open source".
- Ghost: `white` ground with a 1.5 px `line` ring. Everything else.
- Labels are two or three words in sentence case: "Start free", "Open source", "Docs".
- The consumer provides the label and the link.
- Inside a rebuilt app window, the app's own buttons stay the app's (Slack's green Approve, its white Deny).
