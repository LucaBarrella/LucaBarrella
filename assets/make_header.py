"""Draws the animated profile header. Usage: python3 assets/make_header.py"""
import math
import random
from pathlib import Path

OUT = Path(__file__).parent
BG, INK, SOFT = "#0b1522", "#f2f6fb", "#a9b8c9"
BLUE, GREEN, RED = "#4a90f0", "#34c789", "#c4505a"
FONT = "font-family=\"'IBM Plex Sans','Segoe UI',Helvetica,Arial,sans-serif\""


def text(x, y, body, size=18, color=SOFT, weight=400, anchor="start"):
    return f'<text x="{x:g}" y="{y:g}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{body}</text>'


def save(name, width, height, title, body, style=""):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" role="img" {FONT}>'
        f"<title>{title}</title><style>{style}</style>{''.join(body)}</svg>\n", encoding="utf-8")


def banner():
    random.seed(8)
    cx, cy, ring, lap = 965, 200, 96, 16
    body = [f'<defs><radialGradient id="g" cx="80%" cy="50%" r="70%"><stop offset="0" stop-color="#1b3352"/><stop offset="1" stop-color="{BG}"/></radialGradient>'
            f'<linearGradient id="s" x1="0" x2="0" y1="1" y2="0"><stop offset="0" stop-color="{GREEN}" stop-opacity=".55"/><stop offset="1" stop-color="{GREEN}" stop-opacity="0"/></linearGradient></defs>',
            f'<rect width="1200" height="400" rx="18" fill="url(#g)"/>']
    for _ in range(80):
        body.append(f'<circle cx="{random.uniform(20, 1180):.0f}" cy="{random.uniform(15, 385):.0f}" r="{random.choice((.8, 1, 1.5))}" fill="#fff" opacity="{random.uniform(.15, .6):.2f}"/>')
    body.append(f'<circle cx="{cx}" cy="{cy}" r="{ring + 42}" fill="none" stroke="#6f87a3" stroke-opacity=".35" stroke-dasharray="3 8"/>')
    style = [f".s{{animation-duration:{lap}s;animation-iteration-count:infinite;animation-timing-function:linear}}"
             f".r{{transform-origin:{cx}px {cy}px;animation:o {lap}s linear infinite}}@keyframes o{{to{{transform:rotate(360deg)}}}}"
             f"@media (prefers-reduced-motion:reduce){{.s,.r{{animation:none}}}}"]
    for i in range(8):
        a, b = (math.radians(-90 + 45 * i + d) for d in (4, 41))
        p = [f"{cx + ring * math.cos(t):.1f} {cy + ring * math.sin(t):.1f}" for t in (a, b)]
        on = (i + .5) / 8 * 92 + 2
        style.append(f".s{i}{{animation-name:k{i}}}@keyframes k{i}{{0%,{on:.1f}%{{stroke:{RED}}}{on + 1:.1f}%,98.5%{{stroke:{GREEN}}}100%{{stroke:{RED}}}}}")
        body.append(f'<path class="s s{i}" d="M{p[0]}A{ring} {ring} 0 0 1 {p[1]}" fill="none" stroke="{GREEN if i < 5 else RED}" stroke-width="11" stroke-linecap="round"/>')
    body.append(f'<path d="M{cx-27} {cy+9}l7-27 21-11 24 10 6 25-17 17-28 1z" fill="#8fa3b8"/><path d="M{cx-20} {cy-18}l21-11 24 10-19 11z" fill="#c3d0dd"/>')
    y = cy - ring - 42
    wheels = "".join(f'<rect x="{cx + dx}" y="{y + dy}" width="13" height="8" rx="2.5" fill="#5f7690"/>' for dx in (-22, -6.5, 9) for dy in (-18, 10))
    body.append(f'<g class="r"><path d="M{cx} {y + 12}L{cx - 24} {cy - 32}H{cx + 24}Z" fill="url(#s)"/>{wheels}'
                f'<rect x="{cx - 20}" y="{y - 11}" width="40" height="22" rx="5" fill="#e8eef5"/><circle cx="{cx}" cy="{y + 5}" r="4.5" fill="{BLUE}"/></g>')
    body += [text(60, 112, "COMPUTER SCIENCE  ·  NAPLES, ITALY", 17, GREEN, 700),
             text(57, 188, "Hi, I'm Luca Barrella", 58, INK, 700),
             text(60, 244, "I build software, and lately", 24), text(60, 276, "I teach rovers to explore on their own.", 24)]
    save("header.svg", 1200, 400, "Hi, I'm Luca Barrella. A small rover circles a rock, turning eight sectors green", body, "".join(style))


banner()
