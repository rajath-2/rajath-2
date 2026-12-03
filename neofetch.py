# Regenerates neofetch.svg: edit INFO below, then run `python3 neofetch.py`. After pushing, hard-refresh GitHub (Ctrl+Shift+R) to skip its cached copy.
from html import escape
import base64
from PIL import Image

# ink sketch of me (sketch.png, transparent, stored at 2x), embedded so the SVG is self-contained
sketch = Image.open("sketch.png")
SW, SH = sketch.width // 2, sketch.height // 2
SKETCH_B64 = base64.b64encode(open("sketch.png", "rb").read()).decode()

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
info_x = PAD + SW + 50
top = PAD + LH * 2  # leave room for the prompt line
H = top + max(SH, LH * (len(INFO) + 3)) + PAD
W = 950

out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
       f'font-family="JetBrains Mono, Fira Code, SF Mono, Menlo, Consolas, monospace" font-size="{FS}">',
       f'<rect x="0.5" y="0.5" width="{W-1}" height="{H-1}" rx="10" fill="{BG}" stroke="{BORDER}"/>',
       f'<text x="{PAD}" y="{PAD + FS}" xml:space="preserve"><tspan fill="{GREEN}">rajath@fedora</tspan>'
       f'<tspan fill="{FG}">:</tspan><tspan fill="{BLUE}">~</tspan><tspan fill="{FG}">$ neofetch</tspan></text>']
out.append(f'<image x="{PAD + 10}" y="{top}" width="{SW}" height="{SH}" href="data:image/png;base64,{SKETCH_B64}"/>')
label_w = 11 * CW
for i, (label, parts) in enumerate(INFO):
    y = top + (i + 1) * LH + FS
    spans = "".join(f'<tspan fill="{c}">{escape(t)}</tspan>' for t, c in parts)
    if label:
        out.append(f'<text x="{info_x}" y="{y}" fill="{BLUE}" font-weight="bold">{escape(label)}</text>')
    out.append(f'<text x="{info_x + (label_w if label is not None else 0)}" y="{y}" xml:space="preserve">{spans}</text>')
# neofetch-style colour swatches under the info
sy = top + (len(INFO) + 2) * LH
for j, c in enumerate(["#484f58", PINK, GREEN, AMBER, BLUE, "#d2a8ff", "#56d4dd", FG]):
    out.append(f'<rect x="{info_x + j*26}" y="{sy}" width="24" height="14" rx="2" fill="{c}"/>')
out.append("</svg>")
open("neofetch.svg", "w").write("\n".join(out))
