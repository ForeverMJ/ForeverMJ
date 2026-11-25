"""Render the animated terminal header of the profile README.

Writes assets/terminal-dark.svg and assets/terminal-light.svg (standard library only):

    python scripts/terminal_svg.py

Commands are typed character by character, their output appears once the command
"finishes", and the cursor keeps blinking on the last prompt. Viewers who prefer
reduced motion get the final frame without animation.
"""

from html import escape
from pathlib import Path

PROMPT = "tao@rikkyo:~$ "
SESSION = [
    ("whoami", ["Tao Zewen · graduate student @ Rikkyo University (AI and Science)"]),
    ("cat focus.txt", ["LLM multi-agent systems · automated program repair"]),
    ("./loop --verify", [
        "generate → verify → search → accumulate",
        "✓ nothing counts as done until the checker agrees.",
    ]),
]

THEMES = {
    "dark": dict(bg="#0d1117", bar="#161b22", border="#30363d", text="#c9d1d9",
                 prompt="#3fb950", cmd="#e6edf3", muted="#8b949e", ok="#3fb950", title="#8b949e"),
    "light": dict(bg="#ffffff", bar="#f6f8fa", border="#d0d7de", text="#1f2328",
                  prompt="#1a7f37", cmd="#1f2328", muted="#59636e", ok="#1a7f37", title="#59636e"),
}

WIDTH = 860
FONT = 15
LINE = 24
PAD_X = 22
TOP = 62          # baseline of the first line (below the title bar)
CHAR_W = FONT * 0.6   # advance of a monospace glyph; prompts are stretched to it with textLength
TYPE_MS = 55      # per typed character
PAUSE_MS = 350    # between the end of a command and its output
GAP_MS = 500      # after the output, before the next prompt


def build(theme: dict) -> str:
    lines, styles = [], []
    t = 400  # ms before the first keystroke
    y = TOP
    n = 0

    def appear(at: int) -> str:
        nonlocal n
        n += 1
        styles.append(f".a{n}{{animation:show 1ms linear {at}ms forwards}}")
        return f"a{n}"

    for cmd, output in SESSION:
        # prompt shows up first, then the command is typed into a growing clip
        cls = appear(t)
        type_ms = TYPE_MS * len(cmd)
        clip_w = len(cmd) * CHAR_W + 4
        styles.append(
            f"#c{n} rect{{width:0;animation:type{n} {type_ms}ms steps({len(cmd)}) {t}ms forwards}}"
            f"@keyframes type{n}{{to{{width:{clip_w + CHAR_W:.1f}px}}}}"
        )
        x_cmd = PAD_X + len(PROMPT) * CHAR_W
        lines.append(
            f'<g class="{cls}"><text x="{PAD_X}" y="{y}" class="p" textLength="{len(PROMPT.rstrip()) * CHAR_W:.1f}" lengthAdjust="spacingAndGlyphs">{escape(PROMPT.rstrip())}</text></g>'
            f'<clipPath id="c{n}"><rect x="{x_cmd:.1f}" y="{y - FONT}" height="{LINE}"/></clipPath>'
            f'<text x="{x_cmd:.1f}" y="{y}" class="c" clip-path="url(#c{n})">{escape(cmd)}</text>'
        )
        t += type_ms + PAUSE_MS
        y += LINE
        for out in output:
            kind = "ok" if out.startswith("✓") else "o"
            lines.append(f'<text x="{PAD_X}" y="{y}" class="{kind} {appear(t)}">{escape(out)}</text>')
            y += LINE
        t += GAP_MS

    # final prompt with a blinking cursor
    cls = appear(t)
    x_cur = PAD_X + len(PROMPT) * CHAR_W
    lines.append(
        f'<g class="{cls}"><text x="{PAD_X}" y="{y}" class="p" textLength="{len(PROMPT.rstrip()) * CHAR_W:.1f}" lengthAdjust="spacingAndGlyphs">{escape(PROMPT.rstrip())}</text>'
        f'<rect class="cur" x="{x_cur:.1f}" y="{y - FONT + 2}" width="{CHAR_W:.1f}" height="{FONT + 2}"/></g>'
    )
    height = y + 22

    css = f"""
text{{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace;font-size:{FONT}px;white-space:pre}}
.p{{fill:{theme['prompt']};font-weight:600}}
.c{{fill:{theme['cmd']}}}
.o{{fill:{theme['text']}}}
.ok{{fill:{theme['ok']}}}
.t{{fill:{theme['title']};font-size:12px}}
.cur{{fill:{theme['text']};animation:blink 1s steps(1) infinite}}
[class*=" a"],[class^="a"]{{opacity:0}}
@keyframes show{{to{{opacity:1}}}}
@keyframes blink{{50%{{opacity:0}}}}
{''.join(styles)}
@media (prefers-reduced-motion:reduce){{
  [class*=" a"],[class^="a"]{{opacity:1;animation:none}}
  clipPath rect{{width:{WIDTH}px!important;animation:none!important}}
  .cur{{animation:none}}
}}"""

    dots = "".join(
        f'<circle cx="{22 + i * 20}" cy="18" r="6" fill="{c}"/>'
        for i, c in enumerate(["#ff5f57", "#febc2e", "#28c840"])
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title">
<title id="title">Tao Zewen: graduate student at Rikkyo University working on LLM multi-agent systems and automated program repair. Nothing counts as done until the checker agrees.</title>
<style>{css}</style>
<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{height - 1}" rx="10" fill="{theme['bg']}" stroke="{theme['border']}"/>
<path d="M0.5 36V10.5a10 10 0 0 1 10-10h{WIDTH - 21}a10 10 0 0 1 10 10V36z" fill="{theme['bar']}"/>
<line x1="0.5" y1="36" x2="{WIDTH - 0.5}" y2="36" stroke="{theme['border']}"/>
{dots}
<text x="{WIDTH / 2}" y="22" text-anchor="middle" class="t">tao@rikkyo: ~</text>
{''.join(lines)}
</svg>
"""


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "assets"
    out.mkdir(exist_ok=True)
    for name, theme in THEMES.items():
        (out / f"terminal-{name}.svg").write_text(build(theme), encoding="utf-8")
        print(f"wrote assets/terminal-{name}.svg")
