"""Generate the "release pipeline" SVGs used by the profile README.

Run by hand after changing the design (python scripts/build_pipeline_assets.py);
it is not part of any workflow. Output goes to assets/pipeline/.

Rules every SVG here follows, because GitHub serves README images with
"Content-Security-Policy: default-src 'none'; style-src 'unsafe-inline'; sandbox":
  * no scripts, no external fonts, images or stylesheets; system fonts only;
  * animation only through inline CSS;
  * every element's base style is its finished state, so a viewer that does not
    run the animation (reduced motion, or a renderer without CSS animation) sees a
    complete, readable picture rather than a blank first frame.
"""

from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets" / "pipeline"

STAGES = ["whoami", "build", "test", "evaluate", "ship", "next"]
TYPED_LINES = [  # carried over from the typing animation the README used before
    "> evaluating LLM outputs...",
    "> auditing training labels...",
    "> shipping full-stack apps...",
    "> building Windows tools that never lose a file...",
    "> status: building in public",
]
EMAIL = "ivanedens55@gmail.com"
LINKEDIN = "linkedin.com/in/ivan-Kipkoech"

GOLD, GOLD_HI, GOLD_LO = "#F5B700", "#ffd84d", "#d98e00"
NAVY0, NAVY1, PANEL = "#0d0b24", "#1b1647", "#0f0c29"
INK, MUTED, DIM, GREEN = "#ece9ff", "#b4afe0", "#8f89c9", "#2ea043"
SANS = "'Segoe UI',-apple-system,'Helvetica Neue',Arial,sans-serif"
MONO = "'JetBrains Mono','Fira Code',Consolas,'Courier New',monospace"
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def pct(seconds, total):
    return f"{seconds / total * 100:.2f}%"


def frame(w, h, extra_defs=""):
    """Shared background card: navy gradient, dot grid, faint gold border."""
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{NAVY0}"/><stop offset="1" stop-color="{NAVY1}"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GOLD_HI}"/><stop offset="1" stop-color="{GOLD_LO}"/></linearGradient>
<pattern id="dots" width="22" height="22" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.1" fill="#fff" fill-opacity=".05"/></pattern>
<clipPath id="card"><rect width="{w}" height="{h}" rx="16"/></clipPath>{extra_defs}
</defs>
<g clip-path="url(#card)"><rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#dots)"/></g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="15.25" fill="none" stroke="{GOLD}" stroke-opacity=".22" stroke-width="1.5"/>'''


def svg(w, h, label, css, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{escape(label)}">\n<title>{escape(label)}</title>\n'
            f'<style>{css}{REDUCED}</style>\n{body}\n</svg>\n')


def hero():
    w, h, total = 820, 270, 9.0
    xs = [95 + i * 126 for i in range(len(STAGES))]
    y = 182
    arrive = [0.4 + i * 1.0 for i in range(len(STAGES))]
    reset = 8.2
    span = xs[-1] - xs[0]
    css = [
        # Pulse: hidden by default (static view shows the finished pipeline).
        f".pulse{{opacity:0;animation:pulse {total}s linear infinite}}"
        f"@keyframes pulse{{0%{{transform:translateX(0);opacity:0}}{pct(.3, total)}{{opacity:1}}"
        f"{pct(arrive[-1], total)}{{transform:translateX({span}px);opacity:1}}"
        f"{pct(arrive[-1] + .3, total)},100%{{transform:translateX({span}px);opacity:0}}}}",
        f".trail{{stroke-dasharray:{span};stroke-dashoffset:0;animation:trail {total}s linear infinite}}"
        f"@keyframes trail{{0%{{stroke-dashoffset:{span}}}{pct(arrive[-1], total)},{pct(reset, total)}{{stroke-dashoffset:0;opacity:1}}"
        f"{pct(reset + .3, total)},100%{{stroke-dashoffset:0;opacity:0}}}}",
        f".done{{animation:done {total}s infinite}}"
        f"@keyframes done{{0%,{pct(arrive[-1] + .3, total)}{{opacity:0}}{pct(arrive[-1] + .6, total)},{pct(reset, total)}{{opacity:1}}"
        f"{pct(reset + .3, total)},100%{{opacity:0}}}}",
        ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{0%,50%{opacity:1}51%,100%{opacity:0}}",
    ]
    nodes = []
    for i, (x, name) in enumerate(zip(xs, STAGES)):
        a = arrive[i]
        css.append(
            f".n{i}{{animation:n{i} {total}s infinite}}"
            f"@keyframes n{i}{{0%,{pct(a - .01, total)}{{fill:#1c1a3d;stroke:#3b3577}}"
            f"{pct(a + .15, total)},{pct(reset, total)}{{fill:#2a2306;stroke:{GOLD}}}"
            f"{pct(reset + .3, total)},100%{{fill:#1c1a3d;stroke:#3b3577}}}}"
            f".c{i}{{transform-box:fill-box;transform-origin:center;animation:c{i} {total}s infinite}}"
            f"@keyframes c{i}{{0%,{pct(a, total)}{{opacity:0;transform:scale(.4)}}"
            f"{pct(a + .25, total)},{pct(reset, total)}{{opacity:1;transform:scale(1)}}"
            f"{pct(reset + .3, total)},100%{{opacity:0}}}}")
        nodes.append(
            f'<circle class="n{i}" cx="{x}" cy="{y}" r="17" fill="#2a2306" stroke="{GOLD}" stroke-width="2.5"/>'
            f'<path class="c{i}" d="M{x - 7} {y} l5 5 l9 -10" fill="none" stroke="{GOLD}" stroke-width="3" '
            f'stroke-linecap="round" stroke-linejoin="round"/>'
            f'<text x="{x}" y="{y + 42}" text-anchor="middle" font-family="{MONO}" font-size="14" fill="{MUTED}">{name}</text>')
    defs = (f'<linearGradient id="tr" x1="0" x2="1"><stop offset="0" stop-color="{GOLD}" stop-opacity=".15"/>'
            f'<stop offset="1" stop-color="{GOLD}"/></linearGradient>'
            f'<radialGradient id="pg"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{GOLD}"/>'
            f'<stop offset="1" stop-color="{GOLD}" stop-opacity="0"/></radialGradient>')
    body = f'''{frame(w, h, defs)}
<text x="40" y="74" font-family="{SANS}" font-size="46" font-weight="800" letter-spacing="4" fill="url(#gold)">NEXUS KNOX</text>
<text x="42" y="108" font-family="{SANS}" font-size="20" fill="#d6d3f0">Nothing I build ships until it has earned it.</text>
<text x="766" y="52" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DIM}">$ git push origin main</text>
<rect class="cur" x="770" y="41" width="8" height="14" fill="{GOLD}"/>
<text class="done" x="780" y="108" text-anchor="end" font-family="{MONO}" font-size="14" font-weight="700" fill="{GREEN}">✓ pipeline complete</text>
<line x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="#2c2860" stroke-width="3"/>
<line class="trail" x1="{xs[0]}" y1="{y}" x2="{xs[-1]}" y2="{y}" stroke="url(#tr)" stroke-width="3"/>
{"".join(nodes)}
<circle class="pulse" cx="{xs[0]}" cy="{y}" r="11" fill="url(#pg)"/>'''
    label = "Nexus Knox. Nothing I build ships until it has earned it. A pipeline runs through six stages: " + ", ".join(STAGES) + "."
    return svg(w, h, label, "".join(css), body)


def whoami():
    w, fs, lh = 820, 22, 38
    top = 118
    h = top + lh * len(TYPED_LINES) + 34
    char_w = fs * 0.62          # generous monospace advance, so covers always hide the whole line
    start, per_char, gap, hold = 0.6, 0.045, 0.35, 3.0
    times, t = [], start
    for line in TYPED_LINES:
        times.append((t, t + len(line) * per_char)); t += len(line) * per_char + gap
    total = t + hold
    css = [".cur{animation:blink 1s steps(1) infinite}@keyframes blink{0%,50%{opacity:1}51%,100%{opacity:0}}"]
    rows = []
    for i, (line, (a, b)) in enumerate(zip(TYPED_LINES, times)):
        y = top + i * lh
        width = len(line) * char_w + 24
        # A panel-coloured cover slides right off the text in character-sized steps.
        # Base transform = slid away, so with no animation every line is visible.
        css.append(
            f".k{i}{{transform:translateX({width:.0f}px);animation:k{i} {total:.2f}s infinite}}"
            f"@keyframes k{i}{{0%,{pct(a, total)}{{transform:translateX(0);animation-timing-function:steps({len(line)},end)}}"
            f"{pct(b, total)},{pct(total - .45, total)}{{transform:translateX({width:.0f}px)}}"
            f"{pct(total - .2, total)},100%{{transform:translateX(0)}}}}")
        color = GOLD if line.startswith("> status") else INK
        rows.append(f'<text x="56" y="{y}" font-family="{MONO}" font-size="{fs}" fill="{color}" xml:space="preserve">{escape(line)}</text>'
                    f'<rect class="k{i}" x="50" y="{y - fs - 2}" width="{width:.0f}" height="{lh - 2}" fill="{PANEL}"/>')
    last_y = top + (len(TYPED_LINES) - 1) * lh
    body = f'''<defs><clipPath id="win"><rect x="24" y="16" width="{w - 48}" height="{h - 32}" rx="12"/></clipPath></defs>
<rect x="24" y="16" width="{w - 48}" height="{h - 32}" rx="12" fill="{PANEL}" stroke="{GOLD}" stroke-opacity=".22" stroke-width="1.5"/>
<circle cx="48" cy="38" r="6" fill="#ff5f56"/><circle cx="68" cy="38" r="6" fill="#ffbd2e"/><circle cx="88" cy="38" r="6" fill="#27c93f"/>
<text x="410" y="43" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{DIM}">nexus@knox: ~</text>
<text x="56" y="74" font-family="{MONO}" font-size="{fs}" fill="{DIM}">$ whoami --verbose</text>
<g clip-path="url(#win)">{"".join(rows)}</g>
<rect class="cur" x="{56 + len(TYPED_LINES[-1]) * fs * 0.6 + 4:.0f}" y="{last_y - fs + 2}" width="10" height="{fs + 2}" fill="{GOLD}"/>'''
    label = "Terminal: whoami. " + " ".join(l.lstrip("> ") for l in TYPED_LINES)
    return svg(w, h, label, "".join(css), body)


def stage(n):
    w, h = 820, 96
    name = STAGES[n - 1]
    seg_w, seg_gap, x0 = 44, 8, 780 - 6 * 44 - 5 * 8
    segs = []
    for i in range(6):
        done = i < n
        cls = ' class="sh"' if i == n - 1 else ""
        segs.append(f'<rect{cls} x="{x0 + i * (seg_w + seg_gap)}" y="40" width="{seg_w}" height="14" rx="4" '
                    f'fill="{GOLD if done else "#2c2860"}" fill-opacity="{1 if done else .9}"/>')
    css = ".sh{animation:sh 2.4s ease-in-out infinite}@keyframes sh{0%,100%{fill-opacity:1}50%{fill-opacity:.45}}"
    body = f'''{frame(w, h)}
<text x="34" y="64" font-family="{MONO}" font-size="40" font-weight="800" fill="url(#gold)">{n:02d}</text>
<text x="104" y="63" font-family="{SANS}" font-size="36" font-weight="700" fill="{INK}">{name}</text>
{"".join(segs)}
<text x="780" y="80" text-anchor="end" font-family="{MONO}" font-size="13" fill="{DIM}">stage {n} of 6</text>'''
    return svg(w, h, f"Stage {n} of 6: {name}", css, body)


def contact(kind):
    title, value = ("EMAIL", EMAIL) if kind == "email" else ("LINKEDIN", LINKEDIN)
    # Size the button to its text (monospace advance <= 0.62em) so nothing is clipped.
    # Both buttons share one width (the longer text decides) so they scale identically on phones.
    w, h = int(128 + max(len(EMAIL), len(LINKEDIN)) * 16 * 0.62 + 24), 64
    body = f'''{frame(w, h)}
<rect x="12" y="12" width="98" height="40" rx="9" fill="{GOLD}"/>
<text x="61" y="38" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="800" letter-spacing="1" fill="{PANEL}">{title}</text>
<text x="128" y="39" font-family="{MONO}" font-size="16" fill="{INK}">{escape(value)}</text>'''
    label = f"Email Nexus Knox at {EMAIL}" if kind == "email" else f"Nexus Knox on LinkedIn: {LINKEDIN}"
    return svg(w, h, label, "", body)


def footer():
    w, h = 820, 110
    body = f'''{frame(w, h)}
<text x="40" y="48" font-family="{MONO}" font-size="16" fill="{DIM}">$ ./profile --run</text>
<text x="40" y="80" font-family="{MONO}" font-size="20" font-weight="700" fill="{GREEN}">pipeline complete · exit 0</text>
<text x="764" y="80" text-anchor="end" font-family="{MONO}" font-size="15" fill="{GOLD}">back to top ↑</text>
<rect class="cur" x="769" y="67" width="9" height="16" fill="{GOLD}"/>'''
    css = ".cur{animation:blink 1s steps(1) infinite}@keyframes blink{0%,50%{opacity:1}51%,100%{opacity:0}}"
    return svg(w, h, "Pipeline complete, exit 0. Back to the top of the profile.", css, body)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    files = {"hero.svg": hero(), "whoami.svg": whoami(), "footer.svg": footer(),
             "contact-email.svg": contact("email"), "contact-linkedin.svg": contact("linkedin")}
    files.update({f"stage-{n}.svg": stage(n) for n in range(1, 7)})
    for name, content in files.items():
        (OUT / name).write_text(content, encoding="utf-8")
    print(f"wrote {len(files)} files to {OUT}")


if __name__ == "__main__":
    main()
