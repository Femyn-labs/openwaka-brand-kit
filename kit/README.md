# Editable templates

Each folder in `templates/` is one layout: an X card, a LinkedIn slide, a YouTube thumbnail, a film end card, a brand board or a logo animation. Each is a HyperFrames project, an HTML page that can be captured as a picture or rendered as a video. The finished PNGs are in `../design-system/templates` and `../design-system/boards`.

## Change the words in a template

1. Copy `shared/` into the template's folder as `assets/`. The template reads its fonts, logos, people and styles from there. `build.py` does this for every template.
2. Open the template's `index.html` and change the text. Keep the class names: they carry the type, colour and spacing.
3. Capture it as a picture with HyperFrames. A template opens on its first frame, before anything has animated in, so a plain browser shows it empty:

```bash
python3 -I build.py t02-x-channel-card
```

`build.py` needs Node.js. It copies `shared/` into each template and captures `out/<template>.png` at canvas size and `out/<template>@2x.png` at twice the density. With no name it captures every template.

## What is in `shared/`

- `openwaka-tokens.css`: the colours, type sizes, spacing and radii as CSS variables, built from `tokens/openwaka.tokens.json` by `tokens/build_tokens.py`.
- `openwaka.css`: the type styles, the lockup, the highlight and the other pieces the templates share.
- `brand/`: the face in blue, white and black, the avatar disc and the ball.
- `fonts/`: Outfit, Plus Jakarta Sans, Inter and Geist Mono, all under the SIL Open Font License (`fonts/OFL.txt`).
- `logos/`: the apps Waka works in. These logos belong to their companies and are here only to show those apps.
- `people/`: portraits of the made-up sample team used in the examples.
- `lib/gsap.min.js`: the animation library the templates use.

The people, companies and numbers in every template are a made-up example.
