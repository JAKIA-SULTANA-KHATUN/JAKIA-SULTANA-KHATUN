# -*- coding: utf-8 -*-
"""Generates the profile banner SVGs.

Visual language: an engineering plate. Hairline rules, registration ticks at the
corners, monospace annotations, and diagrams drawn from Jakia's own work -- a
Toffoli gate, an agent DAG, a convex objective, a regression fit.
"""
import pathlib

BG, BG2   = "#09090F", "#0E0D18"
INK       = "#F6F4FF"
INK2      = "#BDB7D4"
INK3      = "#6F6991"
RULE      = "#262138"
VIOLET    = "#A78BFA"
TEAL      = "#2DD4BF"
PINK      = "#F472B6"
AMBER     = "#FBBF24"

SANS = "Segoe UI, Helvetica Neue, Helvetica, Arial, sans-serif"
MONO = "SFMono-Regular, Consolas, Liberation Mono, Menlo, monospace"

out = pathlib.Path("assets"); out.mkdir(exist_ok=True)

def head(w, h, label, grad=True):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{label}">
  <defs>
    <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="{BG2}"/>
    </linearGradient>
    <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse">
      <circle cx="1.5" cy="1.5" r="1" fill="#FFFFFF" fill-opacity="0.05"/>
    </pattern>
  </defs>
  <rect width="{w}" height="{h}" rx="16" fill="url(#g)"/>
  <rect width="{w}" height="{h}" rx="16" fill="url(#dots)"/>
  <rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="16" fill="none" stroke="{RULE}"/>'''

def ticks(w, h, m=22, L=13, c=None):
    c = c or RULE
    g = f'<g stroke="{c}" stroke-width="1.4" fill="none">'
    for (x, y, dx, dy) in ((m,m,1,1), (w-m,m,-1,1), (m,h-m,1,-1), (w-m,h-m,-1,-1)):
        g += f'<path d="M{x} {y+dy*L} L{x} {y} L{x+dx*L} {y}"/>'
    return g + "</g>"

def mono(x, y, t, size=12, fill=INK3, ls=2.4, anchor="start", weight="500"):
    return (f'<text x="{x}" y="{y}" font-family="{MONO}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" letter-spacing="{ls}" text-anchor="{anchor}">{t}</text>')

def sans(x, y, t, size=16, fill=INK2, weight="400", anchor="start", ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{SANS}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" letter-spacing="{ls}" text-anchor="{anchor}">{t}</text>')

# ---------------------------------------------------------------- hero
def toffoli(ox, oy, accent=VIOLET):
    """Reversible CCNOT gate -- the circuit family from the IIEST internship."""
    w1, w2, w3 = oy, oy + 52, oy + 104
    cx = ox + 150
    s = [f'<g stroke="{RULE}" stroke-width="1.6">']
    for y in (w1, w2, w3):
        s.append(f'<path d="M{ox} {y} H{ox+300}"/>')
    s.append("</g>")
    s.append(f'<path d="M{cx} {w1} V{w3}" stroke="{accent}" stroke-width="2"/>')
    s.append(f'<circle cx="{cx}" cy="{w1}" r="7.5" fill="{accent}"/>')
    s.append(f'<circle cx="{cx}" cy="{w2}" r="7.5" fill="{accent}"/>')
    s.append(f'<circle cx="{cx}" cy="{w3}" r="15" fill="none" stroke="{accent}" stroke-width="2.4"/>')
    s.append(f'<path d="M{cx-15} {w3} H{cx+15} M{cx} {w3-15} V{w3+15}" stroke="{accent}" stroke-width="2.4"/>')
    for i, lab in enumerate(("a", "b", "c")):
        s.append(mono(ox - 18, (w1, w2, w3)[i] + 4, lab, 13, INK3, 0))
    s.append(mono(ox + 312, w1 + 4, "a", 13, INK3, 0))
    s.append(mono(ox + 312, w2 + 4, "b", 13, INK3, 0))
    s.append(mono(ox + 312, w3 + 4, "ab&#8853;c", 13, INK2, 0))
    s.append(mono(ox + 92, w3 + 48, "TOFFOLI &#183; CCNOT", 10.5, INK3, 2.6))
    return "".join(s)

W, H = 1200, 392
p = [head(W, H, "Jakia Sultana Khatun. M.Tech IT at IIEST Shibpur. Data science, machine learning and agentic AI systems."),
     ticks(W, H)]
p.append(mono(64, 76, "M.TECH (IT) &#183; IIEST SHIBPUR &#183; KOLKATA, INDIA", 12, INK3))
p.append(sans(64, 152, "Jakia Sultana Khatun", 60, INK, "700", ls="-0.5"))
p.append(f'<path d="M64 182 H{W-64}" stroke="{RULE}"/>')
p.append(f'<path d="M64 182 H236" stroke="{VIOLET}" stroke-width="2.5"/>')
p.append(sans(64, 222, "Data science &#183; Machine learning &#183; Agentic AI systems", 21, INK2))
p.append(sans(64, 252, "I build and validate models end to end &#8212; solvers, agents and the pipelines around them.", 15, INK3))
pills = [("Python &#183; SQL", VIOLET), ("PyTorch &#183; scikit-learn", TEAL), ("CrewAI &#183; LangGraph &#183; RAG", PINK)]
x = 64
for t, c in pills:
    plain = t.replace("&#183;", "-")
    wpx = int(len(plain) * 7.2) + 34
    p.append(f'<rect x="{x}" y="276" width="{wpx}" height="34" rx="6" fill="{c}" fill-opacity="0.10" stroke="{c}" stroke-opacity="0.45"/>')
    p.append(sans(x + wpx / 2, 298, t, 14, c, "600", anchor="middle"))
    x += wpx + 12
p.append(f'<path d="M64 338 H{W-64}" stroke="{RULE}" stroke-dasharray="2 5"/>')
p.append(mono(64, 364, "OPEN TO DATA SCIENCE, ML AND AI ENGINEERING ROLES &#183; 2027", 11.5, INK3))
p.append(toffoli(830, 118))
(out / "hero.svg").write_text("\n".join(p) + "\n</svg>\n", encoding="utf-8")
print("hero.svg")

# ---------------------------------------------------------------- focus
def dg_convex(ox, oy, c):
    """Convex objective with its minimum marked."""
    return (f'<path d="M{ox} {oy} Q{ox+34} {oy+56} {ox+68} {oy+10}" fill="none" stroke="{c}" stroke-width="2.2"/>'
            f'<path d="M{ox+34} {oy+42} V{oy+56}" stroke="{c}" stroke-opacity="0.5" stroke-dasharray="2 3"/>'
            f'<circle cx="{ox+34}" cy="{oy+42}" r="4.5" fill="{c}"/>'
            f'<path d="M{ox-4} {oy+56} H{ox+72}" stroke="{RULE}"/>')

def dg_dag(ox, oy, c):
    """Manager delegating to three agents."""
    s = [f'<g stroke="{c}" stroke-width="1.6" fill="none" stroke-opacity="0.75">']
    for tx in (ox, ox + 34, ox + 68):
        s.append(f'<path d="M{ox+34} {oy+12} L{tx} {oy+50}"/>')
    s.append("</g>")
    s.append(f'<circle cx="{ox+34}" cy="{oy+8}" r="7" fill="{c}"/>')
    for tx in (ox, ox + 34, ox + 68):
        s.append(f'<circle cx="{tx}" cy="{oy+54}" r="5" fill="none" stroke="{c}" stroke-width="2"/>')
    return "".join(s)

def dg_fit(ox, oy, c):
    """Scatter with a regression line."""
    pts = [(0, 48), (13, 39), (24, 34), (36, 23), (48, 19), (62, 8)]
    s = [f'<path d="M{ox-2} {oy+54} L{ox+72} {oy+6}" stroke="{c}" stroke-width="2.2" stroke-opacity="0.85"/>']
    for dx, dy in pts:
        s.append(f'<circle cx="{ox+dx}" cy="{oy+dy+4}" r="3.4" fill="{INK2}"/>')
    s.append(f'<path d="M{ox-4} {oy+58} H{ox+72}" stroke="{RULE}"/>')
    return "".join(s)

def dg_gate(ox, oy, c):
    """Two-wire controlled-NOT, the building block of the reversible design."""
    y1, y2 = oy + 14, oy + 48
    return (f'<path d="M{ox-4} {y1} H{ox+72} M{ox-4} {y2} H{ox+72}" stroke="{RULE}" stroke-width="1.6"/>'
            f'<path d="M{ox+34} {y1} V{y2}" stroke="{c}" stroke-width="2"/>'
            f'<circle cx="{ox+34}" cy="{y1}" r="6" fill="{c}"/>'
            f'<circle cx="{ox+34}" cy="{y2}" r="11" fill="none" stroke="{c}" stroke-width="2.2"/>'
            f'<path d="M{ox+23} {y2} H{ox+45} M{ox+34} {y2-11} V{y2+11}" stroke="{c}" stroke-width="2.2"/>')

W, H = 1200, 340
p = [head(W, H, "What I work on: optimisation, agentic AI, applied machine learning and reversible circuit research."),
     ticks(W, H)]
p.append(mono(64, 62, "01 &#8212; WHAT I WORK ON", 12, INK3))
p.append(f'<path d="M64 80 H{W-64}" stroke="{RULE}"/>')

cols = [
    (VIOLET, dg_convex, "Optimisation", ["Convex and combinatorial", "solvers under hard", "interference constraints"], "CVXPY &#183; SciPy"),
    (TEAL,   dg_dag,    "Agentic AI",   ["Multi-agent crews, MCP", "tool servers, RAG and", "human-in-the-loop gates"], "CrewAI &#183; LangGraph"),
    (PINK,   dg_fit,    "Applied ML",   ["Regression, CNNs, NLP", "and recommenders &#8212; built,", "validated and served"], "PyTorch &#183; sklearn"),
    (AMBER,  dg_gate,   "Research",     ["Reversible logic and", "NTT-based multipliers", "at the gate level"], "TOFFOLI GATES"),
]
x0, colw = 64, 268
for i, (c, glyph, title, lines, foot) in enumerate(cols):
    x = x0 + i * colw
    if i:
        p.append(f'<path d="M{x-18} 104 V300" stroke="{RULE}"/>')
    p.append(glyph(x, 112, c))
    p.append(sans(x, 212, title, 19, INK, "700"))
    p.append(f'<path d="M{x} 224 H{x+30}" stroke="{c}" stroke-width="2"/>')
    for j, ln in enumerate(lines):
        p.append(sans(x, 250 + j * 21, ln, 14, INK2))
    p.append(mono(x, 314, foot, 10.5, INK3, 2))
(out / "focus.svg").write_text("\n".join(p) + "\n</svg>\n", encoding="utf-8")
print("focus.svg")

# ---------------------------------------------------------------- stack
rows = [
    ("LANGUAGES", VIOLET, ["Python", "SQL", "C++", "Java"]),
    ("ML &amp; DEEP LEARNING", TEAL, ["PyTorch", "TensorFlow", "Keras", "scikit-learn", "CNNs", "NLP"]),
    ("GEN AI", PINK, ["CrewAI", "LangGraph", "MCP", "RAG", "ChromaDB", "Ollama"]),
    ("OPTIMISATION", AMBER, ["NumPy", "SciPy", "CVXPY", "Convex", "Combinatorial"]),
    ("DATA", VIOLET, ["Pandas", "Matplotlib", "Seaborn", "Tableau", "EDA", "Hypothesis testing"]),
    ("TOOLS", TEAL, ["MySQL", "SQLite", "Git", "Docker", "Flask", "OpenCV", "AWS"]),
]
LABX, PILLX, ROWH = 64, 268, 52
W = 1200
H = 108 + len(rows) * ROWH + 20
p = [head(W, H, "Toolbox: Python, SQL, C++, Java, PyTorch, TensorFlow, Keras, scikit-learn, CrewAI, LangGraph, MCP, RAG, ChromaDB, Ollama, NumPy, SciPy, CVXPY, Pandas, Matplotlib, Seaborn, Tableau, MySQL, SQLite, Git, Docker, Flask, OpenCV."),
     ticks(W, H)]
p.append(mono(64, 62, "02 &#8212; TOOLBOX", 12, INK3))
p.append(f'<path d="M64 80 H{W-64}" stroke="{RULE}"/>')
y = 124
for label, c, items in rows:
    p.append(mono(LABX, y + 5, label, 11, INK3, 1.8))
    x = PILLX
    for it in items:
        wpx = int(len(it.replace("&amp;", "&")) * 7.5) + 26
        p.append(f'<rect x="{x}" y="{y-16}" width="{wpx}" height="30" rx="5" fill="{c}" fill-opacity="0.085" stroke="{c}" stroke-opacity="0.34"/>')
        p.append(sans(x + wpx / 2, y + 4, it, 13.5, INK2, "500", anchor="middle"))
        x += wpx + 9
    y += ROWH
    if label != rows[-1][0]:
        p.append(f'<path d="M{LABX} {y-26} H{W-64}" stroke="{RULE}" stroke-opacity="0.55"/>')
(out / "stack.svg").write_text("\n".join(p) + "\n</svg>\n", encoding="utf-8")
print("stack.svg")

# ---------------------------------------------------------------- results
W, H = 1200, 330
p = [head(W, H, "Measured results: 13.5 percent fewer gates, 174,366 test cases with zero mismatches, R-squared 0.89, 97 percent accuracy, a 0.08 second solver within 2.1 percent of optimum, CGPA 8.64 of 10, and 350 or more problems solved."),
     ticks(W, H)]
p.append(mono(64, 62, "03 &#8212; MEASURED RESULTS", 12, INK3))
p.append(f'<path d="M64 80 H{W-64}" stroke="{RULE}"/>')
p.append(sans(64, 104, "Every figure below comes from work I ran and verified myself.", 14, INK3))

cells = [
    ("13.5%",   "fewer gates vs. baseline",        VIOLET),
    ("174,366", "test vectors, 0 mismatches",      TEAL),
    ("0.89",    "R&#178;, air quality model",      PINK),
    ("97%",     "face recognition accuracy",       AMBER),
    ("0.08 s",  "per-epoch solver, 2.1% of opt.",  TEAL),
    ("8.64/10", "B.E. CGPA, UIT Burdwan",          VIOLET),
    ("350+",    "problems on LC / CC / HR",        PINK),
    ("26.3%",   "gain over the no-RIS baseline",   AMBER),
]
x0, cw, gap = 64, 262, 20
for i, (num, lab, c) in enumerate(cells):
    col, row = i % 4, i // 4
    x = x0 + col * (cw + gap)
    y = 142 + row * 96
    p.append(f'<path d="M{x} {y} H{x+cw}" stroke="{RULE}"/>')
    p.append(f'<path d="M{x} {y} H{x+34}" stroke="{c}" stroke-width="2.5"/>')
    p.append(sans(x, y + 48, num, 38, INK, "700", ls="-0.5"))
    p.append(sans(x, y + 72, lab, 13, INK3))
(out / "stats.svg").write_text("\n".join(p) + "\n</svg>\n", encoding="utf-8")
print("stats.svg")

# ---------------------------------------------------------------- connect
W, H = 1200, 196
p = [head(W, H, "Let's work together. Open to data science, machine learning and AI engineering roles from 2027, and to research collaborations."),
     ticks(W, H)]
p.append(f'<path d="M64 52 H{W-64}" stroke="{RULE}" stroke-dasharray="2 5"/>')
p.append(sans(W/2, 100, "Let&#8217;s work together", 31, INK, "700", anchor="middle"))
p.append(sans(W/2, 132, "Open to data science, ML and AI engineering roles from 2027 &#8212; and to research collaborations.", 16, INK2, anchor="middle"))
p.append(mono(W/2, 164, "ECE.20202060@GMAIL.COM", 12, VIOLET, 2.4, anchor="middle"))
(out / "connect.svg").write_text("\n".join(p) + "\n</svg>\n", encoding="utf-8")
print("connect.svg")

# ---------------------------------------------------------------- link cards
for name, c, kicker, value in (
    ("github",   VIOLET, "GITHUB",   "JAKIA-SULTANA-KHATUN"),
    ("linkedin", TEAL,   "LINKEDIN", "in/jakia-sultana-khatun"),
    ("email",    PINK,   "EMAIL",    "ece.20202060@gmail.com"),
):
    w, h = 380, 92
    s = [head(w, h, f"{kicker.title()}: {value}")]
    s.append(f'<path d="M24 24 H{w-24}" stroke="{c}" stroke-width="2.5"/>')
    s.append(mono(24, 52, kicker, 11, c, 2.4))
    s.append(sans(24, 76, value, 15.5, INK, "500"))
    (out / f"link-{name}.svg").write_text("\n".join(s) + "\n</svg>\n", encoding="utf-8")
print("link cards")
