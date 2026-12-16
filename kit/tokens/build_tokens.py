"""OpenWaka design tokens: one source, two outputs.

Writes tokens/openwaka.tokens.json (W3C design-tokens format) and shared/openwaka-tokens.css
(CSS custom properties). Every value is measured from something OpenWaka already ships:
the logo (#1029D6), the V3 film (fields, inks, radii, shadows, eases, durations), the site
(paper #FDF8EE, night #07178B) and the app (#4A5FF0). Ramp steps between those anchors are
mixed in OKLab so the blue keeps one hue. Run: python3 -I tokens/build_tokens.py
"""
import json, math
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent


def _lin(c):
    c /= 255
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def _gam(c):
    c = 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
    return max(0, min(255, round(c * 255)))


def to_lab(h):
    r, g, b = (_lin(int(h[i:i + 2], 16)) for i in (1, 3, 5))
    l = (0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b) ** (1 / 3)
    m = (0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b) ** (1 / 3)
    s = (0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b) ** (1 / 3)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)


def from_lab(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    rgb = (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
           -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
           -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)
    return "#%02X%02X%02X" % tuple(_gam(x) for x in rgb)


def mix(a, b, t):
    A, B = to_lab(a), to_lab(b)
    return from_lab(*(A[i] + (B[i] - A[i]) * t for i in range(3)))


def lum(h):
    r, g, b = (_lin(int(h[i:i + 2], 16)) for i in (1, 3, 5))
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    x, y = sorted((lum(a), lum(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


# Anchors (measured): 200 = film periwinkle field, 400 = app dark primary, 500 = logo, 800 = site night band.
A200, A400, A500, A800 = "#B7C2F8", "#4A5FF0", "#1029D6", "#07178B"
blue = {
    "50": mix("#FFFFFF", A200, 0.16),
    "100": mix("#FFFFFF", A200, 0.38),
    "200": A200,
    "300": mix(A200, A400, 0.5),
    "400": A400,
    "500": A500,
    "600": mix(A500, A800, 0.34),
    "700": mix(A500, A800, 0.68),
    "800": A800,
    "900": mix(A800, "#000000", 0.30),
    "950": mix(A800, "#000000", 0.55),
}

T = {
    "color": {
        "blue": {k: {"$value": v, "$type": "color"} for k, v in blue.items()},
        "brand": {
            "waka": {"$value": "{color.blue.500}", "$type": "color", "$description": "The logo blue. The one brand blue (decided 16 Dec 2026)."},
            "night": {"$value": "{color.blue.800}", "$type": "color", "$description": "The one dark surface: stat cards, announcements, end cards."},
        },
        "ink": {
            "900": {"$value": "#0A0A0A", "$type": "color", "$description": "All text. Never navy."},
            "700": {"$value": "#3A3A40", "$type": "color"},
            "500": {"$value": "#6E6E73", "$type": "color", "$description": "Secondary text, footnotes."},
            "300": {"$value": "#A8A8AE", "$type": "color", "$description": "Placeholders, timestamps."},
        },
        "surface": {
            "white": {"$value": "#FFFFFF", "$type": "color"},
            "wash": {"$value": "#F1F2F6", "$type": "color", "$description": "Chips, inputs, quiet panels (V3 chip ground)."},
            "line": {"$value": "#E6E6EA", "$type": "color", "$description": "Hairlines and card borders."},
        },
        "field": {
            "mint": {"$value": "#A6E0B8", "$type": "color", "$description": "V3 'Waka works in WhatsApp' cut."},
            "sky": {"$value": "#A3D2EC", "$type": "color", "$description": "V3 'Waka works in [all apps]' cut."},
            "periwinkle": {"$value": "{color.blue.200}", "$type": "color", "$description": "V3 Orders sheet ground."},
            "lilac": {"$value": "#D9BEDD", "$type": "color", "$description": "V3 opener field."},
            "grey": {"$value": "#E8E8EB", "$type": "color", "$description": "The pain world, before Waka arrives."},
            "paper": {"$value": "#FDF8EE", "$type": "color", "$description": "The site's warm paper, for the team's drawings."},
        },
        "status": {
            "done": {"$value": "#2FB67C", "$type": "color"},
            "failed": {"$value": "#E5302F", "$type": "color"},
        },
    },
    "font": {
        "family": {
            "display": {"$value": ["OW Outfit", "Outfit", "sans-serif"], "$type": "fontFamily", "$description": "Headlines and numbers. 600, tracking -0.035em. As in the V1 to V3 films."},
            "banner": {"$value": ["OW Jakarta", "Plus Jakarta Sans", "sans-serif"], "$type": "fontFamily", "$description": "The heavy banner face and the 'Waka' wordmark. 800."},
            "text": {"$value": ["OW Inter", "Inter", "sans-serif"], "$type": "fontFamily", "$description": "Text and product UI. cv08 on."},
            "mono": {"$value": ["OW Mono", "Geist Mono", "monospace"], "$type": "fontFamily", "$description": "Typed prompts, URLs, machine text."},
        },
        "weight": {k: {"$value": v, "$type": "fontWeight"} for k, v in {"regular": 400, "medium": 500, "semibold": 600, "bold": 700, "heavy": 800}.items()},
        "tracking": {
            "display": {"$value": "-0.035em", "$type": "dimension"},
            "banner": {"$value": "-0.04em", "$type": "dimension"},
            "wordmark": {"$value": "-0.045em", "$type": "dimension"},
            "text": {"$value": "-0.011em", "$type": "dimension"},
        },
    },
    "size": {
        "canvas": {k: {"$value": f"{v}px", "$type": "dimension"} for k, v in {
            "mega": 240, "xl": 172, "l": 128, "m": 96, "s": 64, "xs": 44, "ui-l": 34, "ui": 28, "ui-s": 23, "foot": 19}.items()},
        "web": {k: {"$value": f"{v}px", "$type": "dimension"} for k, v in {
            "h1": 72, "h2": 52, "h3": 32, "h4": 22, "lead": 20, "body": 17, "small": 14, "micro": 12}.items()},
    },
    "space": {str(v): {"$value": f"{v}px", "$type": "dimension"} for v in (4, 8, 12, 16, 24, 32, 48, 64, 96, 128)},
    "radius": {k: {"$value": f"{v}px", "$type": "dimension"} for k, v in {
        "xs": 6, "s": 10, "m": 14, "l": 18, "xl": 24, "2xl": 32, "pill": 999}.items()},
    "shadow": {
        "soft": {"$value": "0 1px 2px rgba(10,10,10,.06), 0 6px 16px rgba(10,10,10,.08)", "$type": "shadow", "$description": "Chips, small cards (V3)."},
        "card": {"$value": "0 2px 3px rgba(10,10,10,.08), 0 10px 24px rgba(10,10,10,.14)", "$type": "shadow", "$description": "Result cards (V3)."},
        "lift": {"$value": "0 1px 2px rgba(10,10,10,.06), 0 18px 44px rgba(10,10,10,.12), 0 60px 120px rgba(10,10,10,.12)", "$type": "shadow", "$description": "The hero app window (V3)."},
        "blue": {"$value": "0 2px 4px rgba(16,41,214,.18), 0 14px 32px rgba(16,41,214,.22)", "$type": "shadow", "$description": "Blue buttons and the Waka note."},
    },
    "motion": {
        "ease": {
            "enter": {"$value": [0.165, 0.84, 0.44, 1], "$type": "cubicBezier", "$description": "power3.out, 65 uses in V3."},
            "settle": {"$value": [0.215, 0.61, 0.355, 1], "$type": "cubicBezier", "$description": "power2.out, 48 uses."},
            "move": {"$value": [0.645, 0.045, 0.355, 1], "$type": "cubicBezier", "$description": "power2.inOut, camera and carries."},
            "exit": {"$value": [0.55, 0.055, 0.675, 0.19], "$type": "cubicBezier", "$description": "power2.in."},
        },
        "duration": {k: {"$value": f"{v}s", "$type": "duration"} for k, v in {
            "tick": 0.12, "quick": 0.18, "base": 0.3, "slow": 0.5}.items()},
        "stagger": {"$value": "0.06s", "$type": "duration"},
    },
}


def resolve(v):
    if isinstance(v, str) and v.startswith("{"):
        node = T
        for p in v.strip("{}").split("."):
            node = node[p]
        return resolve(node["$value"])
    return v


def css_lines(node, path):
    for k, v in node.items():
        if k.startswith("$"):
            continue
        if isinstance(v, dict) and "$value" in v:
            val = resolve(v["$value"])
            if v["$type"] == "fontFamily":
                val = ", ".join(f'"{x}"' if " " in x else x for x in val)
            elif v["$type"] == "cubicBezier":
                val = "cubic-bezier(" + ", ".join(str(x) for x in val) + ")"
            yield f"  --ow-{'-'.join(path + [k])}: {val};"
        elif isinstance(v, dict):
            yield from css_lines(v, path + [k])


def main():
    (KIT / "tokens" / "openwaka.tokens.json").write_text(json.dumps(T, indent=2) + "\n")
    css = ["/* Generated by tokens/build_tokens.py. Do not edit by hand. */", ":root {"]
    css += list(css_lines(T, []))
    css += ["}", ""]
    (KIT / "shared" / "openwaka-tokens.css").write_text("\n".join(css))
    print("blue ramp:", blue)
    for name, fg, bg in [("waka on white", "#1029D6", "#FFFFFF"), ("white on waka", "#FFFFFF", "#1029D6"),
                         ("white on night", "#FFFFFF", "#07178B"), ("ink on mint", "#0A0A0A", "#A6E0B8"),
                         ("ink on sky", "#0A0A0A", "#A3D2EC"), ("waka on periwinkle", "#1029D6", "#B7C2F8"),
                         ("ink-500 on white", "#6E6E73", "#FFFFFF"), ("blue-200 on night", blue["200"], "#07178B")]:
        print(f"  {name}: {contrast(fg, bg):.2f}")


if __name__ == "__main__":
    main()
