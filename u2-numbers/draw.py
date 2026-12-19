# -*- coding: utf-8 -*-
"""U2 flat SVG art — 8 card images + 4 explain tiles. No photos, no people."""
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")
os.makedirs(OUT, exist_ok=True)

BLUE, ORANGE, GREEN, PURPLE, RED = "#0052A4", "#EF7F1E", "#00A835", "#996CAC", "#D64541"
INK, PAPER, GREY = "#1C2733", "#FFFFFF", "#8A97A5"

def svg(name, body):
    doc = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 150">'
           '<rect width="240" height="150" rx="14" fill="%s"/>%s</svg>' % (PAPER, body))
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as f:
        f.write(doc)

def rect(x, y, w, h, fill, rx=6):
    return '<rect x="%d" y="%d" width="%d" height="%d" rx="%d" fill="%s"/>' % (x, y, w, h, rx, fill)

def circ(cx, cy, r, fill):
    return '<circle cx="%d" cy="%d" r="%d" fill="%s"/>' % (cx, cy, r, fill)

def txt(x, y, s, size=16, fill=INK, anchor="middle", weight="bold"):
    return ('<text x="%d" y="%d" font-family="Arial,Helvetica,sans-serif" font-size="%d" '
            'font-weight="%s" fill="%s" text-anchor="%s">%s</text>' % (x, y, size, weight, fill, anchor, s))

def block(x, y, s, color, label, fs=15):
    return rect(x, y, s, s, color, 6) + txt(x + s // 2, y + s // 2 + fs // 3, label, fs, "#FFF")

# c1 — counting blocks 1..10, last glowing
b = ""
for i in range(10):
    col = ORANGE if i == 9 else (BLUE if i % 2 == 0 else GREEN)
    b += block(14 + i * 22, 58, 20, col, str(i + 1), 12)
b += '<rect x="209" y="55" width="26" height="26" rx="8" fill="none" stroke="%s" stroke-width="3"/>' % RED
b += txt(120, 38, "1 … 10", 20, INK) + txt(120, 118, "keep the ends!", 14, GREY, weight="normal")
svg("c1-count.svg", b)

# c2 — phone with number in three chunks
b = rect(75, 18, 90, 116, INK, 12) + rect(83, 30, 74, 88, PAPER, 6)
for i, chunk in enumerate(["012", "345", "678"]):
    b += rect(90, 42 + i * 24, 60, 18, [BLUE, GREEN, PURPLE][i], 9) + txt(120, 55 + i * 24, chunk, 13, "#FFF")
svg("c2-phone.svg", b)

# c3 — two price tags 13 vs 30
def tag(x, label, color):
    return ('<path d="M%d 45 h56 v60 h-56 l-16 -30 z" fill="%s"/>' % (x, color) +
            circ(x - 4, 75, 4, PAPER) + txt(x + 28, 82, label, 22, "#FFF"))
b = tag(50, "13", BLUE) + tag(150, "30", ORANGE).replace('M150', 'M170') if False else b
b = ('<path d="M64 45 h56 v60 h-56 l-16 -30 z" fill="%s"/>' % BLUE + circ(60, 75, 4, PAPER) + txt(92, 82, "13", 22, "#FFF") +
     '<path d="M176 45 h56 v60 h-56 l-16 -30 z" fill="%s"/>' % ORANGE + circ(172, 75, 4, PAPER) + txt(204, 82, "30", 22, "#FFF") +
     '<line x1="120" y1="30" x2="120" y2="122" stroke="%s" stroke-width="3" stroke-dasharray="6 5"/>' % GREY)
svg("c3-tags.svg", b)

# c4 — clock at 3:30 + digital
b = circ(80, 75, 46, BLUE) + circ(80, 75, 38, PAPER)
b += '<line x1="80" y1="75" x2="98" y2="88" stroke="%s" stroke-width="4"/>' % INK   # hour ~3:30
b += '<line x1="80" y1="75" x2="80" y2="45" stroke="%s" stroke-width="3"/>' % RED    # minute 6 -> half
b += circ(80, 75, 3.5, INK) + txt(80, 132, "half past", 12, GREY, weight="normal")
b += rect(140, 58, 80, 36, INK, 8) + txt(180, 83, "3:30", 22, "#7CE38B")
svg("c4-clock.svg", b)

# c5 — calendar MON + clock 8:00
b = rect(36, 26, 92, 100, PAPER, 8) + rect(36, 26, 92, 26, RED, 8) + txt(82, 45, "MON", 16, "#FFF")
b += txt(82, 100, "ថ្ងៃចន្ទ", 18, INK)
b += circ(172, 92, 34, GREEN) + circ(172, 92, 27, PAPER)
b += '<line x1="172" y1="92" x2="160" y2="78" stroke="%s" stroke-width="4"/>' % INK
b += '<line x1="172" y1="92" x2="172" y2="70" stroke="%s" stroke-width="3"/>' % RED
b += circ(172, 92, 3, INK) + txt(172, 138, "8 o'clock", 13, GREY, weight="normal")
svg("c5-cal.svg", b)

# c6 — $2 bill + coin
b = rect(30, 45, 110, 60, GREEN, 8) + rect(38, 53, 94, 44, PAPER, 4) + txt(85, 84, "$2", 26, GREEN)
b += circ(178, 75, 30, ORANGE) + circ(178, 75, 23, "#FBD38D") + txt(178, 83, "50¢", 16, INK)
svg("c6-usd.svg", b)

# c7 — QR code + riel stack
b = rect(34, 30, 84, 84, PAPER, 6) + '<rect x="34" y="30" width="84" height="84" rx="6" fill="none" stroke="%s" stroke-width="3"/>' % INK
for (qx, qy) in [(42,38),(88,38),(42,84),(94,94),(70,58),(58,70),(100,66),(78,84)]:
    b += rect(qx, qy, 12, 12, INK, 2)
b += txt(76, 132, "KHQR", 13, GREY, weight="normal")
for i in range(3):
    b += rect(140 + i * 5, 48 + i * 9, 76, 30, PURPLE if i == 2 else "#C7AFD6", 4)
b += txt(178, 108, "10,000", 15, PURPLE) + txt(178, 126, "riel", 12, GREY, weight="normal")
svg("c7-qr.svg", b)

# c8 — scale with mangoes + change coins
b = rect(46, 96, 108, 14, INK, 4) + rect(90, 52, 12, 46, GREY, 3) + circ(96, 44, 12, BLUE)
b += '<ellipse cx="76" cy="88" rx="20" ry="12" fill="%s"/>' % ORANGE
b += '<ellipse cx="112" cy="86" rx="18" ry="11" fill="#F5A623"/>' + txt(94, 132, "2 kilos", 14, INK)
for i in range(3):
    b += circ(180 + (i % 2) * 16, 70 + i * 14, 11, "#C9CFD6") + circ(180 + (i % 2) * 16, 70 + i * 14, 6, GREY)
b += txt(192, 132, "change", 12, GREY, weight="normal")
svg("c8-scale.svg", b)

# tiles
b = (rect(20, 34, 90, 34, BLUE, 8) + txt(65, 56, "thir-TEEN", 15, "#FFF") + rect(20, 82, 90, 34, ORANGE, 8) + txt(65, 104, "THIR-tee", 15, "#FFF") +
     '<path d="M128 51 h70" stroke="%s" stroke-width="5"/>' % BLUE + circ(206, 51, 9, BLUE) + txt(224, 57, "n", 16, BLUE) +
     '<path d="M128 99 h52" stroke="%s" stroke-width="3"/>' % ORANGE + txt(196, 105, "no n!", 13, RED))
svg("x-teen.svg", b)

b = (block(24, 44, 40, BLUE, "six", 13) + '<path d="M76 64 h28" stroke="%s" stroke-width="4"/>' % GREY +
     block(112, 50, 26, GREEN, "k", 14) + block(144, 50, 26, GREEN, "s", 14) +
     txt(90, 118, "six ≠ sick", 17, RED))
svg("x-coda.svg", b)

b = (rect(16, 78, 64, 30, GREEN, 6) + txt(48, 98, "10,000", 15, "#FFF") +
     '<path d="M80 92 q40 -60 80 0" stroke="%s" stroke-width="6" fill="none"/>' % PURPLE +
     rect(160, 78, 64, 30, GREEN, 6) + txt(192, 92, "ten", 12, "#FFF") + txt(192, 104, "thousand", 12, "#FFF") +
     txt(120, 40, "មួយម៉ឺន", 16, INK))
svg("x-moen.svg", b)

b = rect(50, 48, 140, 56, INK, 10) + txt(120, 86, "3:30", 34, "#7CE38B") + txt(120, 128, "It's three-thirty.", 14, GREY, weight="normal")
svg("x-clock.svg", b)

print("drawn:", sorted(os.listdir(OUT)))
