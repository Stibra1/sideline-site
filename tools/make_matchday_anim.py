#!/usr/bin/env python3
"""Writes assets/img/matchday-{attack,defend}-{nb,en}.svg: the two moves from the Matchday demo, animated.

    python3 tools/make_matchday_anim.py

The positions, steps, lines and notes are the ones in Stibra1/matchday lib/src/demo/demo_tactics.dart
(«Når vi angriper» and «Når vi forsvarer oss», DemoTactics.attack/defend) and demo_data.dart (the step notes, the demo players' names).
Positions are fractions of the pitch: x from our left (0) to our right (1), y from our goal line (0)
to theirs (1). We attack upwards, as on the board. Plain SVG with CSS keyframes, no script; with
reduced motion it shows the board at step 3.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

W, H, M = 680, 1050, 24           # pitch in tenths of a metre, margin
HEAD = 84                         # the step caption sits above the pitch
VW, VH = W + 2 * M, H + 2 * M + HEAD
STEP = 2.6                        # seconds per step
MOVE_AT, MOVE_END = 1.0, 2.1      # within a step: lines first, then the move
TOTAL = 5 * STEP + 1.4            # a short hold on the shot, then again

BLUE, RED, KEEPER, BALL_LINE = "#1d4ed8", "#dc2626", "#7c3aed", "#facc15"

# Us, 4-3-3 (key: position, number, name, x, y).
HOME = {
    "gk": ("1", "Aksel", 0.50, 0.04), "lb": ("5", "Henrik", 0.12, 0.30), "lcb": ("3", "Emil", 0.36, 0.20),
    "rcb": ("4", "Filip", 0.64, 0.20), "rb": ("2", "Elias", 0.86, 0.30), "dm": ("8", "Jakob", 0.50, 0.36),
    "lcm": ("6", "Isak", 0.32, 0.48), "rcm": ("10", "Kasper", 0.68, 0.46), "lw": ("11", "Magnus", 0.10, 0.62),
    "rw": ("7", "Liam", 0.90, 0.60), "st": ("9", "Lukas", 0.50, 0.68),
}
# Them, a 4-4-2 block around halfway.
AWAY = {
    "ogk": ("K", 0.50, 0.96), "orb": ("2", 0.20, 0.80), "orcb": ("4", 0.40, 0.82), "olcb": ("5", 0.60, 0.82),
    "olb": ("3", 0.80, 0.80), "orm": ("7", 0.20, 0.63), "orcm": ("8", 0.40, 0.60), "olcm": ("6", 0.60, 0.60),
    "olm": ("11", 0.78, 0.63), "os1": ("9", 0.42, 0.42), "os2": ("10", 0.58, 0.42),
}
BALL0 = (0.66, 0.22)

NOTES = {
    "nb": ["Backen går høyt", "Midtbane faller ned", "Inn i halvrommet", "Løp bak forsvaret", "Cutback til spiss"],
    "en": ["Full back goes high", "Midfielder drops", "Into the half-space", "Run in behind", "Cut-back to the striker"],
}
TITLE = {"nb": "Matchday: når vi angriper, steg for steg", "en": "Matchday: when we attack, step by step"}

# Each step: lines (kind, from, to) and the moves that follow.
STEPS = [
    ([("run", "rb", (0.92, 0.64))],
     {"rb": (0.92, 0.64), "olm": (0.88, 0.66), "olb": (0.84, 0.76)}),
    ([("run", "rcm", (0.64, 0.33)), ("pass", (0.66, 0.22), (0.64, 0.33))],
     {"rcm": (0.64, 0.33), "ball": (0.65, 0.35), "os2": (0.60, 0.38)}),
    ([("run", "rw", (0.72, 0.70)), ("pass", (0.65, 0.35), (0.72, 0.70))],
     {"rw": (0.72, 0.70), "ball": (0.73, 0.71), "olcb": (0.68, 0.76), "olcm": (0.66, 0.64)}),
    ([("run", "rb", (0.88, 0.90)), ("pass", (0.73, 0.71), (0.88, 0.90)), ("run", "st", (0.52, 0.86)), ("run", "lw", (0.32, 0.88))],
     {"rb": (0.88, 0.90), "ball": (0.89, 0.91), "st": (0.52, 0.86), "lw": (0.32, 0.88), "olb": (0.86, 0.86),
      "orcb": (0.44, 0.90), "orb": (0.26, 0.90)}),
    ([("pass", (0.89, 0.91), (0.54, 0.85)), ("shot", (0.54, 0.85), (0.50, 0.995))],
     {"ball": (0.54, 0.85)}),
]
SHOT = True
ATTACK = dict(HOME=HOME, AWAY=AWAY, BALL0=BALL0, NOTES=NOTES, TITLE=TITLE, STEPS=STEPS, SHOT=True)

# Defending: compact, press on the pass to their full back, slide across, the trap on the touchline.
DEFEND = dict(
    HOME={
        "gk": ("1", "Aksel", 0.50, 0.04), "lb": ("5", "Henrik", 0.20, 0.24), "lcb": ("3", "Emil", 0.40, 0.21),
        "rcb": ("4", "Filip", 0.60, 0.21), "rb": ("2", "Elias", 0.80, 0.24), "lcm": ("6", "Isak", 0.32, 0.36),
        "dm": ("8", "Jakob", 0.50, 0.33), "rcm": ("10", "Kasper", 0.68, 0.36), "lw": ("11", "Magnus", 0.26, 0.48),
        "st": ("9", "Lukas", 0.50, 0.50), "rw": ("7", "Liam", 0.74, 0.48),
    },
    AWAY={
        "ogk": ("K", 0.50, 0.95), "orcb": ("4", 0.40, 0.72), "olcb": ("5", 0.60, 0.72), "orb": ("2", 0.12, 0.62),
        "olb": ("3", 0.88, 0.62), "ocm1": ("8", 0.38, 0.56), "ocm2": ("6", 0.62, 0.56), "orw": ("7", 0.10, 0.38),
        "olw": ("11", 0.90, 0.38), "ost": ("9", 0.50, 0.30),
    },
    BALL0=(0.41, 0.70),
    NOTES={
        "nb": ["Kompakt lag", "Press på ballfører", "Alle skyver over", "Pressfelle mot linja", "Ballen er vunnet"],
        "en": ["Compact team", "Press the ball", "Everyone slides across", "Trap on the touchline", "Ball won"],
    },
    TITLE={"nb": "Matchday: når vi forsvarer oss, steg for steg", "en": "Matchday: when we defend, step by step"},
    STEPS=[
        ([("pass", (0.41, 0.70), (0.13, 0.60))], {"ball": (0.14, 0.59)}),
        ([("run", "lw", (0.17, 0.56)), ("run", "lcm", (0.24, 0.46)), ("run", "st", (0.36, 0.60))],
         {"lw": (0.17, 0.56), "lcm": (0.24, 0.46), "st": (0.36, 0.60), "ocm1": (0.34, 0.52)}),
        ([("run", "lb", (0.12, 0.32)), ("run", "rb", (0.62, 0.24)), ("run", "dm", (0.38, 0.38))],
         {"lb": (0.12, 0.32), "lcb": (0.30, 0.23), "rcb": (0.48, 0.21), "rb": (0.62, 0.24), "dm": (0.38, 0.38),
          "rcm": (0.54, 0.40), "rw": (0.60, 0.52)}),
        ([("pass", (0.14, 0.59), (0.08, 0.40)), ("run", "lb", (0.08, 0.38)), ("run", "lcm", (0.12, 0.44))],
         {"ball": (0.09, 0.39), "orw": (0.07, 0.41), "lb": (0.09, 0.37), "lcm": (0.12, 0.43)}),
        ([], {}),
    ],
    SHOT=False,
)


def use(play: dict) -> None:
    """The functions below read the current play from these module names."""
    globals().update(play)


def px(x: float, y: float) -> tuple[float, float]:
    return round(M + x * W, 1), round(HEAD + M + (1 - y) * H, 1)


def pct(t: float) -> str:
    return f"{max(0.0, min(100.0, t / TOTAL * 100)):.2f}%"


def positions() -> dict[str, list[tuple[float, float]]]:
    """Where everyone stands after each step (index 0: the start)."""
    now = {k: (v[2], v[3]) for k, v in HOME.items()} | {k: (v[1], v[2]) for k, v in AWAY.items()} | {"ball": BALL0}
    out = {k: [p] for k, p in now.items()}
    for _, moves in STEPS:
        now = now | moves
        for k in out:
            out[k].append(now[k])
    return out


def keyframes(name: str, path: list[tuple[float, float]], last_shot: bool = False) -> str:
    """Translate along the steps: still while the lines show, moving in each step's move window."""
    frames: list[tuple[float, tuple[float, float]]] = [(0.0, path[0])]
    for i in range(5):
        t0 = i * STEP
        frames.append((t0 + MOVE_AT, path[i]))
        frames.append((t0 + MOVE_END, path[i + 1]))
    if last_shot and SHOT:  # the ball goes on into the goal after the cut-back
        frames.append((4 * STEP + MOVE_END + 0.25, path[5]))
        frames.append((4 * STEP + MOVE_END + 0.75, (0.50, 0.995)))
    frames.append((TOTAL - 0.45, frames[-1][1]))
    frames.append((TOTAL, path[0]))
    body = " ".join(f"{pct(t)}{{transform:translate({px(*p)[0]}px,{px(*p)[1]}px)}}" for t, p in frames)
    return f"@keyframes {name}{{{body}}}"


def show_between(name: str, start: float, end: float) -> str:
    a, b, c, d = start, start + 0.25, end - 0.25, end
    return (f"@keyframes {name}{{0%{{opacity:0}}{pct(a)}{{opacity:0}}{pct(b)}{{opacity:1}}"
            f"{pct(c)}{{opacity:1}}{pct(d)}{{opacity:0}}100%{{opacity:0}}}}")


def arrow(kind: str, a: tuple[float, float], b: tuple[float, float]) -> str:
    (x1, y1), (x2, y2) = px(*a), px(*b)
    if kind == "run":
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fff" stroke-width="5" stroke-dasharray="14 10" stroke-linecap="round" marker-end="url(#head-run)" opacity=".95"/>'
    width = 7 if kind == "shot" else 5
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{BALL_LINE}" stroke-width="{width}" stroke-linecap="round" marker-end="url(#head-pass)"/>'


def pitch() -> str:
    stripes = "".join(f'<rect x="{M}" y="{HEAD + M + i * H / 14:.1f}" width="{W}" height="{H / 14:.1f}" fill="{"#2f8a3e" if i % 2 else "#358f43"}"/>' for i in range(14))
    l = 'fill="none" stroke="#fff" stroke-width="4" opacity=".9"'
    cx, top, bot = M + W / 2, HEAD + M, HEAD + M + H
    box_w, box_h, six_w, six_h = 403, 165, 183, 55
    return f"""<rect x="0" y="0" width="{VW}" height="{VH}" rx="28" fill="#2a7d38"/><rect x="0" y="0" width="{VW}" height="{HEAD + 6}" rx="28" fill="#1f5f2b"/><rect x="0" y="{HEAD - 22}" width="{VW}" height="28" fill="#1f5f2b"/>{stripes}
<rect x="{M}" y="{top}" width="{W}" height="{H}" {l}/>
<line x1="{M}" y1="{top + H / 2}" x2="{M + W}" y2="{top + H / 2}" {l}/>
<circle cx="{cx}" cy="{top + H / 2}" r="91.5" {l}/><circle cx="{cx}" cy="{top + H / 2}" r="5" fill="#fff"/>
<rect x="{cx - box_w / 2}" y="{top}" width="{box_w}" height="{box_h}" {l}/><rect x="{cx - six_w / 2}" y="{top}" width="{six_w}" height="{six_h}" {l}/>
<rect x="{cx - box_w / 2}" y="{bot - box_h}" width="{box_w}" height="{box_h}" {l}/><rect x="{cx - six_w / 2}" y="{bot - six_h}" width="{six_w}" height="{six_h}" {l}/>
<path d="M{cx - 73} {top + box_h} A91.5 91.5 0 0 0 {cx + 73} {top + box_h}" {l}/>
<path d="M{cx - 73} {bot - box_h} A91.5 91.5 0 0 1 {cx + 73} {bot - box_h}" {l}/>
<rect x="{cx - 37}" y="{top - 10}" width="74" height="10" fill="#fff" opacity=".9"/><rect x="{cx - 37}" y="{bot}" width="74" height="10" fill="#fff" opacity=".9"/>"""


def svg(lang: str) -> str:
    pos = positions()
    css = [
        ".m{animation:var(--a) %.1fs linear infinite}" % TOTAL,
        ".n{font:800 17px -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;fill:#fff;text-anchor:middle;dominant-baseline:central}",
        ".l{font:700 14px -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;fill:#fff;text-anchor:middle;dominant-baseline:central}",
        ".c{font:700 24px -apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif;fill:#fff;text-anchor:middle;dominant-baseline:central}",
    ]
    for k, path in pos.items():
        css.append(keyframes(f"k-{k}", path, last_shot=(k == "ball")))
    for i in range(5):
        css.append(show_between(f"s{i}", i * STEP + 0.05, (i + 1) * STEP if i < 4 else TOTAL - 0.4))
    # Reduced motion: the board at step 3 with its lines, nothing moves.
    still = "".join(f"#{k}{{transform:translate({px(*p[2])[0]}px,{px(*p[2])[1]}px)}}" for k, p in pos.items())
    css.append("@media (prefers-reduced-motion: reduce){.m{animation:none}" + still + "#s2{opacity:1}}")

    steps = []
    for i, (lines, _) in enumerate(STEPS):
        drawn = []
        for kind, a, b in lines:
            start = pos[a][i] if isinstance(a, str) else a
            drawn.append(arrow(kind, start, b))
        label = f"{i + 1} · {NOTES[lang][i]}"
        width = 34 + 13.5 * len(label)
        drawn.append(f'<g transform="translate({VW / 2},{HEAD / 2 + 6})"><rect x="{-width / 2}" y="-26" width="{width}" height="52" rx="26" fill="#111827" opacity=".88"/><text class="c">{label}</text></g>')
        steps.append(f'<g id="s{i}" class="m" style="--a:s{i};opacity:0">{"".join(drawn)}</g>')

    players = []
    for k, (num, name, _, _) in HOME.items():
        fill = KEEPER if k == "gk" else BLUE
        players.append(f'<g id="{k}" class="m" style="--a:k-{k}"><circle r="22" fill="{fill}" stroke="#fff" stroke-width="3"/>'
                       f'<text class="n">{num}</text><rect x="-34" y="27" width="68" height="22" rx="6" fill="#111827" opacity=".85"/><text class="l" y="38">{name}</text></g>')
    for k, (num, _, _) in AWAY.items():
        fill = "#111827" if k == "ogk" else RED
        players.append(f'<g id="{k}" class="m" style="--a:k-{k}"><circle r="20" fill="{fill}" stroke="#fff" stroke-width="3"/><text class="n">{num}</text></g>')
    ball = ('<g id="ball" class="m" style="--a:k-ball"><circle r="11" fill="#fff" stroke="#111827" stroke-width="2.5"/>'
            '<circle r="4" fill="#111827"/></g>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {VW} {VH}" role="img" aria-label="{TITLE[lang]}">
<title>{TITLE[lang]}</title>
<style>{''.join(css)}</style>
<defs>
<marker id="head-run" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 10 5 0 10z" fill="#fff"/></marker>
<marker id="head-pass" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" markerHeight="4" orient="auto"><path d="M0 0 10 5 0 10z" fill="{BALL_LINE}"/></marker>
</defs>
{pitch()}
{''.join(steps)}
{''.join(players)}
{ball}
</svg>
"""


def main():
    for name, play in (("attack", ATTACK), ("defend", DEFEND)):
        use(play)
        for lang in ("nb", "en"):
            (ROOT / "assets" / "img" / f"matchday-{name}-{lang}.svg").write_text(svg(lang))
    print("Matchday animations written.")


if __name__ == "__main__":
    main()
