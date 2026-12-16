# WakaNote

A blue pill with the Waka face that points, along a dashed line, at the thing in a frame that matters.

- The pill: `waka` ground, `white` Inter 600 text, `radius-pill`, `shadow-blue`, the inverse face at the left.
- The line: 3 px, `waka`, dashes of 2 with gaps of 9, round caps, ending in a 5 px `waka` dot on the target.
- Two to four words: "Your OK first", "Draft 1 of 3".
- One note per frame. It takes the place of a handwritten note, so the kit never uses handwriting.
- In motion the pill pops in (from 70 % scale, back.out) and the line draws itself to the target.
- The Approve and Deny buttons in the preview are Slack's own, shown as a target: the note never restyles the app.
- The consumer provides the words and the target's position.
