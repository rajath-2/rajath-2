# Regenerates neofetch.svg and the README header SVGs in assets/: edit INFO below, then run `python3 neofetch.py`. After pushing, hard-refresh GitHub (Ctrl+Shift+R) to skip its cached copy.
import os
from html import escape
from PIL import Image

# 51x51 pixel avatar (avatar.png), drawn as one rect per horizontal run of same-colour pixels
avatar = Image.open("avatar.png").convert("RGB")
PX = 7  # on-screen size of one avatar pixel (51px avatar → 357px)

BG, BORDER, FG, DIM = "#0d1117", "#30363d", "#c9d1d9", "#8b949e"
BLUE, GREEN, AMBER, PINK = "#51a2da", "#7ee787", "#e3b341", "#ff7b72"

# each row: (label, [(text, color), ...]); label None = header line
INFO = [
    (None, [("rajath", GREEN), ("@", FG), ("github", GREEN)]),
    (None, [("-" * 13, DIM)]),
    ("Name",      [("Rajath Aswatha", FG), (" · Bangalore, India", DIM)]),
    ("Studying",  [("B.E. CSE", FG), (" @ ", DIM), ("DSCE", AMBER), (" · 2024–28", DIM)]),
    ("Interning", [("IISc", AMBER), (" (TANUH)", DIM), (" — medical-imaging ML", FG)]),
    ("",          [("Studio ILIOS", AMBER), (" — health & fitness app dev", FG)]),
    ("Projects",  [("kosh", GREEN), (" on-device LLM budget app", FG)]),
    ("",          [("DevMatrix", GREEN), (" hackathon, ", FG), ("1st place", AMBER)]),
    ("",          [("PlantCare AI", GREEN), (" · ", DIM), ("Alumni Connect", GREEN)]),
    ("", []),
    ("Langs",     [("Python · TypeScript · JavaScript · Java · C++ · SQL", FG)]),
    ("ML",        [("PyTorch · CNNs · transfer learning · multimodal fusion", FG)]),
    ("LLMs",      [("llama.rn · Gemma · LangGraph · Groq · RAG", FG)]),
    ("Mobile",    [("React Native · Expo · WatermelonDB", FG)]),
    ("Web",       [("Next.js · React · Node/Express · FastAPI", FG)]),
    ("Data",      [("Supabase · MongoDB", FG)]),
    ("Shell",     [("zsh on Fedora, ", FG), ("GNOME riced by hand", PINK)]),
    ("Contact",   [("rajath25.a@gmail.com", BLUE)]),
]

FS, LH, CW, PAD = 14, 20, 8.4, 24  # font size, line height, approx char width, padding
info_x = PAD + avatar.width * PX + 40
top = PAD + LH * 2  # leave room for the prompt line
bottom = top + max(avatar.height * PX, LH * (len(INFO) + 3))
H = bottom + LH + FS + PAD  # room for the closing prompt
W = 1010

# plays once on load: command types out, avatar scans in, rows print, then the cursor blinks
STYLE = ('<style>.a{opacity:0;fill-opacity:0;animation:on .12s ease-out forwards}'
         '@keyframes on{to{opacity:1;fill-opacity:1}}@keyframes off{to{opacity:0;fill-opacity:0}}'
         '@keyframes blink{50%{opacity:0;fill-opacity:0}}'
         '@media (prefers-reduced-motion:reduce){.a{animation:none!important;opacity:1;fill-opacity:1}}</style>')

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="JetBrains Mono, Fira Code, SF Mono, Menlo, Consolas, monospace" font-size="{FS}">',
       STYLE,
       f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{BG}" stroke="{BORDER}"/>']

def a(t, off=None, blink=False):  # appear at t s after load; optionally blink, and vanish at `off`
    anims = [f"on .12s ease-out {t:.2f}s forwards"]
    if blink: anims.append(f"blink 1.1s steps(1) {t:.2f}s infinite")
    if off: anims.append(f"off .01s {off:.2f}s forwards")
    return f'class="a" style="animation:{', '.join(anims)}"'

def prompt(y, tail):
    return (f'<text x="{PAD}" y="{y}" xml:space="preserve"><tspan fill="{GREEN}">rajath@fedora</tspan>'
            f'<tspan fill="{FG}">:</tspan><tspan fill="{BLUE}">~</tspan><tspan fill="{FG}">$ </tspan>{tail}</text>')

out.append(prompt(PAD + FS, "".join(f'<tspan fill="{FG}" {a(0.3 + i*0.08)}>{ch}</tspan>' for i, ch in enumerate("neofetch"))))
out.append(f'<clipPath id="av"><rect x="{PAD}" y="{top}" width="{avatar.width*PX}" height="{avatar.height*PX}" rx="8"/></clipPath>')
out.append('<g clip-path="url(#av)" shape-rendering="crispEdges">')
for y in range(avatar.height):
    out.append(f'<g {a(1.1 + y*0.02)}>')
    x = 0
    while x < avatar.width:
        c = avatar.getpixel((x, y)); run = 1
        while x + run < avatar.width and avatar.getpixel((x + run, y)) == c: run += 1
        out.append(f'<rect x="{PAD + x*PX}" y="{top + y*PX}" width="{run*PX}" height="{PX}" fill="#{c[0]:02x}{c[1]:02x}{c[2]:02x}"/>')
        x += run
    out.append('</g>')
out.append("</g>")
label_w = 11 * CW
for i, (label, parts) in enumerate(INFO):
    y = top + (i + 1) * LH + FS
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    out.append(f'<g {a(1.3 + i*0.08)}>')
    if label:
        out.append(f'<text x="{info_x}" y="{y}" fill="{BLUE}" font-weight="bold">{escape(label)}</text>')
    out.append(f'<text x="{info_x + (label_w if label is not None else 0)}" y="{y}" xml:space="preserve">{spans}</text>')
    out.append('</g>')
# neofetch-style colour swatches under the info
sy = top + (len(INFO) + 2) * LH
t_end = 1.3 + len(INFO) * 0.08
for j, c in enumerate(["#484f58", PINK, GREEN, AMBER, BLUE, "#d2a8ff", "#56d4dd", FG]):
    out.append(f'<rect x="{info_x + j*26}" y="{sy}" width="24" height="14" rx="2" fill="{c}" {a(t_end + j*0.05)}/>')
# One timeline across the card and the README headers: each header types out only after the
# previous one finishes, and the cursor "moves down" (old one vanishes as the next starts).
HEADERS = {"now": "cat now.md", "built": "ls ~/built", "config": "ls ~/.config", "contact": "./reach-me.sh"}
card_cur = t_end + 0.6
starts, t = [], card_cur + 0.8
for cmd in HEADERS.values():
    starts.append(t); t += 0.3 + len(cmd) * 0.07 + 0.8

# fresh prompt with a blinking block cursor
out.append(f'<g {a(card_cur)}>' + prompt(bottom + LH, f'<tspan fill="{FG}" {a(card_cur, off=starts[0], blink=True)}>█</tspan>') + '</g>')
out.append("</svg>")
open("neofetch.svg", "w").write("\n".join(out))

os.makedirs("assets", exist_ok=True)
for k, (name, cmd) in enumerate(HEADERS.items()):
    S = starts[k]; nxt = starts[k + 1] if k + 1 < len(starts) else None
    hw, hh = int(PAD + (len("rajath@fedora:~$ ") + len(cmd) + 2) * 9 + PAD), 44
    typed = "".join(f'<tspan fill="{FG}" {a(S + 0.3 + i*0.07)}>{escape(ch)}</tspan>' for i, ch in enumerate(cmd))
    cur = f'<tspan fill="{FG}" {a(S + 0.3 + len(cmd)*0.07, off=nxt, blink=True)}>█</tspan>'
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{hw}" height="{hh}" viewBox="0 0 {hw} {hh}" '
           f'font-family="JetBrains Mono, Fira Code, SF Mono, Menlo, Consolas, monospace" font-size="15">'
           + STYLE + f'<g {a(S)}>'
           f'<rect x="0.5" y="0.5" width="{hw-1}" height="{hh-1}" rx="8" fill="{BG}" stroke="{BORDER}"/>'
           f'<text x="{PAD - 8}" y="27" xml:space="preserve"><tspan fill="{GREEN}">rajath@fedora</tspan>'
           f'<tspan fill="{FG}">:</tspan><tspan fill="{BLUE}">~</tspan><tspan fill="{FG}">$ </tspan>{typed}{cur}</text></g></svg>')
    open(f"assets/{name}.svg", "w").write(svg)
