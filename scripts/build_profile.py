"""Render the SVG plates of the GitHub profile README (dark + light variants).

    python scripts/build_profile.py            # stats from the GitHub API (GITHUB_TOKEN or `gh auth token`)
    python scripts/build_profile.py --offline  # keep the numbers from assets/stats.json

Every plate is plain SVG with system monospace fonts, so GitHub renders it as an <img>.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import subprocess
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"
USER = "khanhkhmt"
W = 1000
FONT = "ui-monospace, SFMono-Regular, 'JetBrains Mono', Menlo, Consolas, 'Liberation Mono', monospace"

THEMES = {
    "dark": dict(bg="#0E1014", panel="#151922", line="#2A303C", text="#E7E9EE", muted="#8A93A3",
                 accent="#F2B544", accent2="#6CC3FF", ok="#5BD69A"),
    "light": dict(bg="#FBFAF6", panel="#F2F0EA", line="#DAD6CC", text="#15181E", muted="#5C6573",
                  accent="#B4740F", accent2="#1C6DB5", ok="#1F8A55"),
}

# Repositories whose languages are counted (own work only; copies of other projects are left out).
FEATURED = ["arabic-doc-ocr", "ocr-bench", "speaker-attributed-stt", "hoaphat-rag-chatbot", "facedetect-ai",
            "voxora-tts"]  # public repos only, so the Action (GITHUB_TOKEN) sees the same set


def t(x, y, s, size=14, fill="text", weight=400, anchor="start", T=None, extra=""):
    return (f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'fill="{T[fill] if fill in T else fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def frame(h, body, T, label, index):
    """Common plate: background, hairline border, corner ticks, section label."""
    ticks = "".join(
        f'<path d="M{x0} {y0} h{dx} M{x0} {y0} v{dy}" stroke="{T["accent"]}" stroke-width="2"/>'
        for x0, y0, dx, dy in [(8, 8, 18, 18), (W - 8, 8, -18, 18), (8, h - 8, 18, -18), (W - 8, h - 8, -18, -18)])
    head = ""
    if label:
        head = (t(40, 46, index, 13, "accent", 700, T=T) + t(78, 46, label, 13, "muted", 700, T=T,
                extra='letter-spacing="3"') +
                f'<line x1="40" y1="60" x2="{W - 40}" y2="60" stroke="{T["line"]}" stroke-width="1"/>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}">'
            f'<rect width="{W}" height="{h}" rx="14" fill="{T["bg"]}"/>'
            f'<rect x="1" y="1" width="{W - 2}" height="{h - 2}" rx="13" fill="none" stroke="{T["line"]}"/>'
            f'{ticks}{head}{body}</svg>')


def wave(x, y, n, T):
    """Animated level meter: a nod to the speech work."""
    out = []
    for i in range(n):
        base = 8 + (i * 37 % 23)
        peak = 14 + (i * 53 % 46)
        dur = 0.9 + (i % 7) * 0.13
        bx = x + i * 9
        out.append(
            f'<rect x="{bx}" y="{y - base / 2}" width="4" height="{base}" rx="2" fill="{T["accent2" if i % 5 else "accent"]}" opacity="0.85">'
            f'<animate attributeName="height" values="{base};{peak};{base}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'<animate attributeName="y" values="{y - base / 2};{y - peak / 2};{y - base / 2}" dur="{dur:.2f}s" repeatCount="indefinite"/>'
            f'</rect>')
    return "".join(out)


def identity(T):
    h = 300
    b = [
        t(40, 58, "// whoami", 13, "muted", T=T),
        t(40, 118, "NGUYEN QUOC KHANH", 46, "text", 800, T=T, extra='letter-spacing="1"'),
        t(42, 156, "AI Engineer @ AHT (ArrowHiTech)  ·  CS @ Hanoi University of Industry", 16, "accent", 600, T=T),
        t(42, 196, "I build AI systems that have to work on messy real data:", 15, "muted", T=T),
        t(42, 220, "document AI, speech, and quantitative research.", 15, "muted", T=T),
        f'<circle cx="48" cy="259" r="5" fill="{T["ok"]}"><animate attributeName="opacity" values="1;.25;1" dur="2s" repeatCount="indefinite"/></circle>',
        t(62, 264, "now: voice & document AI at AHT  ·  Hanoi, Vietnam (GMT+7)", 13, "text", T=T),
        wave(640, 120, 36, T),
        t(960, 196, "21.03°N  105.85°E", 12, "muted", anchor="end", T=T),
        t(960, 216, "VI · EN", 12, "muted", anchor="end", T=T),
    ]
    return frame(h, "".join(b), T, "", "")


TRACKS = [
    ("DOCUMENT AI", "Typed + handwritten Arabic OCR,", "LoRA fine-tuning of a VLM reader", "93–95 % char. accuracy on handwriting"),
    ("SPEECH AI", "TTS / STT platform, diarization,", "who-said-what pipelines", "pyannote · Whisper · voice ID"),
    ("QUANT RESEARCH", "Genetic search for crypto alphas,", "cost-aware backtests, DSR / PBO", "live at quantcardlab.com"),
    ("LLM & RAG", "Hybrid retrieval, reranking,", "query routing, agents", "92 % on financial Q&A tests"),
]


def focus(T):
    h = 352
    b = []
    cw, ch = 448, 110
    for i, (name, l1, l2, metric) in enumerate(TRACKS):
        x = 40 + (i % 2) * (cw + 24)
        y = 84 + (i // 2) * (ch + 18)
        b += [f'<rect x="{x}" y="{y}" width="{cw}" height="{ch}" rx="10" fill="{T["panel"]}" stroke="{T["line"]}"/>',
              f'<rect x="{x}" y="{y + 18}" width="3" height="{ch - 36}" fill="{T["accent"]}"/>',
              t(x + 22, y + 30, f"0{i + 1}  {name}", 14, "text", 700, T=T, extra='letter-spacing="1.5"'),
              t(x + 22, y + 56, l1, 13, "muted", T=T),
              t(x + 22, y + 75, l2, 13, "muted", T=T),
              t(x + 22, y + 97, "→ " + metric, 13, "accent2", 600, T=T)]
    return frame(h, "".join(b), T, "WHAT I WORK ON", "01")


BAYS = [
    ("MODELS", ["PyTorch", "HF Transformers", "PEFT / LoRA", "Vision-language models", "pyannote · Whisper", "Kraken · OCR / HTR"]),
    ("SERVING", ["Python · FastAPI", "Docker", "Linux GPU servers", "Kaggle / cloud GPUs", "Cloudflare Tunnel", "Next.js (product UIs)"]),
    ("DATA & EVAL", ["pandas · NumPy", "Parquet · PostgreSQL", "pytest · CI", "CER / WER / IoU", "Bootstrap CIs", "Pre-registered tests"]),
]


def stack(T):
    h = 300
    b = []
    bw = 293
    for i, (name, items) in enumerate(BAYS):
        x = 40 + i * (bw + 20)
        b += [f'<rect x="{x}" y="84" width="{bw}" height="186" rx="10" fill="{T["panel"]}" stroke="{T["line"]}"/>',
              t(x + 20, 112, f"BAY {chr(65 + i)} · {name}", 13, "accent", 700, T=T, extra='letter-spacing="1.5"')]
        for j, it in enumerate(items):
            b.append(t(x + 20, 142 + j * 22, "▸ " + it, 13, "text", T=T))
    return frame(h, "".join(b), T, "STACK", "02")


def header(T, index, label, h=80):
    return frame(h, "", T, label, index).replace('y1="60" y2="60"', 'y1="60" y2="60"')


def signal(T, S):
    h = 270
    stats = [(f'{S["contributions"]:,}', f'contributions · {S["year"]}'),
             (f'{S["commits"]:,}', "commits this year"),
             (str(S["public_repos"]), "public repositories"),
             (str(S["featured"]), "projects featured")]
    b = []
    for i, (num, lab) in enumerate(stats):
        x = 40 + i * 232
        b += [t(x, 122, num, 34, "text", 800, T=T), t(x, 146, lab, 12, "muted", T=T)]
    # language bar
    allv = sum(v for _, v in S["languages"]) or 1
    langs = [(n, v) for n, v in S["languages"] if v / allv >= 0.01][:5]
    total = sum(v for _, v in langs) or 1
    x = 40.0
    colors = [T["accent"], T["accent2"], T["ok"], T["muted"], T["line"], T["text"]]
    bar = []
    legend = []
    for i, (name, v) in enumerate(langs):
        w = (W - 80) * v / total
        bar.append(f'<rect x="{x:.1f}" y="178" width="{max(w - 2, 1):.1f}" height="10" rx="3" fill="{colors[i]}"/>')
        legend += [f'<rect x="{40 + i * 185}" y="208" width="10" height="10" rx="2" fill="{colors[i]}"/>',
                   t(56 + i * 185, 218, f"{name} {100 * v / total:.0f}%", 12, "text", T=T)]
        x += w
    b += bar + legend
    b.append(t(40, 250, f"languages across featured projects · updated {S['updated']} by GitHub Actions", 11, "muted", T=T))
    return frame(h, "".join(b), T, "SIGNAL", "04")


def eof(T):
    h = 70
    b = [f'<line x1="40" y1="35" x2="{W / 2 - 110}" y2="35" stroke="{T["line"]}"/>',
         f'<line x1="{W / 2 + 110}" y1="35" x2="{W - 40}" y2="35" stroke="{T["line"]}"/>',
         t(W / 2, 40, "EOF · thanks for reading", 13, "muted", anchor="middle", T=T)]
    return frame(h, "".join(b), T, "", "")


def gh_token() -> str | None:
    if os.environ.get("GITHUB_TOKEN"):
        return os.environ["GITHUB_TOKEN"]
    try:
        return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        return None


def graphql(query: str, token: str) -> dict:
    req = urllib.request.Request("https://api.github.com/graphql", data=json.dumps({"query": query}).encode(),
                                 headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        out = json.load(r)
    if "errors" in out:
        raise RuntimeError(out["errors"])
    return out["data"]


def fetch_stats(token: str) -> dict:
    year = dt.date.today().year
    d = graphql(f"""{{ user(login: "{USER}") {{
        contributionsCollection(from: "{year}-01-01T00:00:00Z") {{
          contributionCalendar {{ totalContributions }} totalCommitContributions restrictedContributionsCount }}
        repositories(ownerAffiliations: OWNER, privacy: PUBLIC, first: 100) {{ totalCount }}
    }} }}""", token)["user"]
    langs: dict[str, int] = {}
    featured = 0
    for name in FEATURED:
        try:
            r = graphql(f"""{{ repository(owner: "{USER}", name: "{name}") {{
                languages(first: 10, orderBy: {{field: SIZE, direction: DESC}}) {{ edges {{ size node {{ name }} }} }} }} }}""",
                        token)["repository"]
        except Exception:
            r = None
        if not r:
            continue
        featured += 1
        for e in r["languages"]["edges"]:
            langs[e["node"]["name"]] = langs.get(e["node"]["name"], 0) + e["size"]
    cc = d["contributionsCollection"]
    return {"year": year,
            "contributions": cc["contributionCalendar"]["totalContributions"],
            "commits": cc["totalCommitContributions"] + cc["restrictedContributionsCount"],
            "public_repos": d["repositories"]["totalCount"],
            "featured": 7,
            "repos_counted": featured,
            "languages": sorted(langs.items(), key=lambda kv: -kv[1]),
            "updated": dt.date.today().isoformat()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--offline", action="store_true")
    a = ap.parse_args()
    ASSETS.mkdir(exist_ok=True)
    sp = ASSETS / "stats.json"
    S = None
    if not a.offline:
        tok = gh_token()
        if tok:
            S = fetch_stats(tok)
            sp.write_text(json.dumps(S, indent=1))
    if S is None:
        S = json.loads(sp.read_text())
    plates = {"01-identity": identity, "02-focus": focus, "03-stack": stack,
              "04-work-header": lambda T: header(T, "03", "SELECTED WORK"),
              "05-signal": lambda T: signal(T, S),
              "06-channels-header": lambda T: header(T, "05", "CHANNELS"),
              "07-eof": eof}
    for name, fn in plates.items():
        for theme, T in THEMES.items():
            suffix = "" if theme == "dark" else "-light"
            (ASSETS / f"{name}{suffix}.svg").write_text(fn(T))
    print(f"wrote {len(plates) * 2} plates · {S['contributions']} contributions · {len(S['languages'])} languages")


if __name__ == "__main__":
    main()
