"""Build the OpenWaka brand kit: sync the shared look into every template, then snapshot each one.

Each folder in templates/ is a HyperFrames project (index.html, one root composition "main").
The capture time is the root's data-duration minus 0.05 s unless the root sets data-capture.
Outputs: out/<template>.png at canvas size, and out/<template>@2x.png (a 2x density crop of the
whole canvas, for posting). Run: python3 -I build.py [name ...] [--no-2x]
"""
import json, re, shutil, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parent
SHARED, TEMPLATES, OUT = KIT / "shared", KIT / "templates", KIT / "out"
HF = "hyperframes@0.10.29"  # the HyperFrames version the kit was built and checked with


def sync(tpl: Path):
    dst = tpl / "assets"
    if dst.exists():
        shutil.rmtree(dst)
    shutil.copytree(SHARED, dst)


def root_attrs(html: str):
    m = re.search(r'<div[^>]+data-composition-id="main"[^>]*>', html)
    tag = m.group(0) if m else ""
    g = lambda k, d=None: (re.search(fr'{k}="([^"]+)"', tag) or [None, d])[1]
    return int(g("data-width", 1920)), int(g("data-height", 1080)), float(g("data-duration", 3)), g("data-capture")


def snap(tpl: Path, hi=True):
    html = (tpl / "index.html").read_text()
    w, h, dur, cap = root_attrs(html)
    t = float(cap) if cap else round(dur - 0.05, 3)
    tmp = tpl / ".snap"
    OUT.mkdir(exist_ok=True)
    runs = [("", [])]
    if hi:
        runs.append(("@2x", ["--zoom", f"0,0,{w},{h}", "--zoom-scale", "2"]))
    for suffix, extra in runs:
        if tmp.exists():
            shutil.rmtree(tmp)
        cmd = ["npx", "--yes", HF, "snapshot", str(tpl), "--at", str(t), "--no-end", "-o", str(tmp), "--no-browser-gpu", "--json"] + extra
        r = subprocess.run(cmd, capture_output=True, text=True)
        pngs = sorted(tmp.glob("*.png"), key=lambda p: p.stat().st_mtime) if tmp.exists() else []
        if r.returncode != 0 or not pngs:
            print(f"[{tpl.name}{suffix}] snapshot failed\n{r.stdout[-1500:]}\n{r.stderr[-1500:]}")
            return False
        shutil.copy(pngs[-1], OUT / f"{tpl.name}{suffix}.png")
        print(f"[{tpl.name}{suffix}] {w}x{h} at {t}s -> out/{tpl.name}{suffix}.png")
    shutil.rmtree(tmp, ignore_errors=True)
    return True


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    hi = "--no-2x" not in sys.argv
    tpls = [TEMPLATES / a for a in args] if args else sorted(p for p in TEMPLATES.iterdir() if (p / "index.html").exists())
    ok = True
    for tpl in tpls:
        sync(tpl)
        ok &= snap(tpl, hi)
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
