"""Draws the animated project cards. Usage: python3 assets/make_cards.py"""
from pathlib import Path

OUT = Path(__file__).parent
BG, INK, SOFT, LINE = "#0b1522", "#f2f6fb", "#a9b8c9", "#2b4260"
BLUE, GREEN, RED, AMBER = "#4a90f0", "#34c789", "#e0606a", "#f0b04a"
FONT = "font-family=\"'IBM Plex Sans','Segoe UI',Helvetica,Arial,sans-serif\""
STILL = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def text(x, y, body, size, color, weight=400, anchor="start"):
    return f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{body}</text>'


def save(name, title, body, style):
    (OUT / name).write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 220" role="img" {FONT}><title>{title}</title>'
        f'<style>{style}{STILL}</style><rect width="600" height="220" rx="16" fill="{BG}"/>{"".join(body)}</svg>\n', encoding="utf-8")


def can_guard():
    y, gate = 142, 330
    style = (".f{animation:go 6s linear infinite}.b{animation:stop 6s linear infinite}.h{animation:hit 6s linear infinite}"
             f"@keyframes go{{0%{{transform:translateX(-60px)}}100%{{transform:translateX(660px)}}}}"
             f"@keyframes stop{{0%{{transform:translateX(-60px);opacity:1}}50%{{transform:translateX({gate - 62}px);opacity:1}}58%,100%{{transform:translateX({gate - 62}px);opacity:0}}}}"
             f"@keyframes hit{{0%,48%,66%,100%{{stroke:{GREEN}}}52%,60%{{stroke:{RED}}}}}")
    body = [text(32, 52, "CAN-Guard", 30, INK, 700), text(32, 80, "spots forged messages on a car's internal network", 17, SOFT),
            f'<path d="M0 {y - 12}H600M0 {y + 12}H600" stroke="{LINE}" stroke-width="4"/>']
    frame = lambda cls, delay, color: (f'<g class="{cls}" style="animation-delay:{delay}s"><rect y="{y - 9}" width="46" height="18" rx="4" fill="{color}"/>'
                                       f'<path d="M9 {y}h7m5 0h3m5 0h9" stroke="{BG}" stroke-width="3"/></g>')
    body += [frame("f", d, BLUE) for d in (-5, -3.8, -1.4, -.4)] + [frame("b", 0, RED)]
    body += [f'<path class="h" d="M{gate} {y - 46}l34 12v30c0 22-15 38-34 48-19-10-34-26-34-48v-30z" fill="{BG}" fill-opacity=".94" stroke="{GREEN}" stroke-width="5"/>',
             f'<path d="M{gate - 13} {y - 1}l10 11 18-21" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>']
    save("can-guard.svg", "CAN-Guard: a shield lets valid car network messages through and catches a forged one", body, style)


def zero_waste():
    style = "@keyframes r{from{stroke-dashoffset:0}to{stroke-dashoffset:201}}@keyframes t{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
    body = [text(32, 52, "0Sprechi", 30, INK, 700), text(32, 80, "knows what's in your fridge, and what to eat first", 17, SOFT)]
    foods = (("🥛", "tonight", RED, 6), ("🥬", "2 days", AMBER, 10), ("🍅", "4 days", AMBER, 14), ("🧀", "9 days", GREEN, 22), ("🥚", "12 days", GREEN, 28))
    for i, (food, left, color, secs) in enumerate(foods):
        x = 76 + 112 * i
        style += f".c{i}{{animation:r {secs}s linear infinite}}.e{i}{{animation:t 3s ease-in-out {i * .3:.1f}s infinite}}"
        body += [f'<circle cx="{x}" cy="136" r="32" fill="#12233a" stroke="{LINE}" stroke-width="6"/>',
                 f'<circle class="c{i}" cx="{x}" cy="136" r="32" fill="none" stroke="{color}" stroke-width="6" stroke-linecap="round" stroke-dasharray="201" stroke-dashoffset="{40 + 25 * (4 - i)}" transform="rotate(-90 {x} 136)"/>',
                 f'<g class="e{i}">{text(x, 146, food, 28, INK, 400, "middle")}</g>', text(x, 196, left, 16, SOFT, 600, "middle")]
    save("0sprechi.svg", "0Sprechi: foods with a ring that runs down as their expiry date approaches", body, style)


can_guard()
zero_waste()
