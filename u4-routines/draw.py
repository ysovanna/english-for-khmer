# -*- coding: utf-8 -*-
"""U4 flat SVG art — 8 card images + 4 explain tiles. No photos, no people."""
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

def clock(cx, cy, r, hh, mm, color=BLUE):
    hands = ""
    ha = (hh % 12 + mm / 60) * 30 - 90
    ma = mm * 6 - 90
    import math
    hx = cx + (r * 0.5) * math.cos(math.radians(ha)); hy = cy + (r * 0.5) * math.sin(math.radians(ha))
    mx = cx + (r * 0.72) * math.cos(math.radians(ma)); my = cy + (r * 0.72) * math.sin(math.radians(ma))
    hands += '<path d="M%d %d L%.1f %.1f" stroke="%s" stroke-width="4"/>' % (cx, cy, hx, hy, INK)
    hands += '<path d="M%d %d L%.1f %.1f" stroke="%s" stroke-width="2.5"/>' % (cx, cy, mx, my, RED)
    return circ(cx, cy, r, PAPER) + ('<circle cx="%d" cy="%d" r="%d" fill="none" stroke="%s" stroke-width="4"/>' % (cx, cy, r, color)) + hands

# c1 — alarm clock 6:30 + rising sun
b = clock(85, 78, 34, 6, 30) + rect(62, 112, 12, 10, INK, 2) + rect(96, 112, 12, 10, INK, 2)
b += circ(175, 55, 20, ORANGE) + '<path d="M148 78 h54" stroke="%s" stroke-width="3"/>' % ORANGE
for i in range(3):
    b += '<path d="M%d 30 l6 -10 M%d 30 l0 -12 M%d 30 l-6 -10" stroke="%s" stroke-width="2.5"/>' % (175 + (i - 1) * 22, 175 + (i - 1) * 22, 175 + (i - 1) * 22, ORANGE)
b += txt(120, 138, "wake UP · 6:30", 14, GREY, weight="normal")
svg("c1-wake.svg", b)

# c2 — breakfast plate + to-go coffee + clock 7:30
b = circ(58, 84, 26, "#EDF2F7") + circ(58, 84, 19, PAPER) + rect(48, 78, 20, 10, ORANGE, 3)
b += '<path d="M110 40 h36 l-5 52 h-26 z" fill="%s"/>' % "#6F4E37" + rect(107, 34, 42, 8, BLUE, 3)
b += clock(190, 70, 26, 7, 30, ORANGE)
b += txt(120, 136, "eat breakfast · BREAK-fast", 12, GREY, weight="normal")
svg("c2-leaving.svg", b)

# c3 — office building with 8→5 badge
b = rect(70, 34, 60, 92, BLUE, 4)
for r_ in range(4):
    for c_ in range(3):
        b += rect(78 + c_ * 18, 44 + r_ * 20, 10, 10, "#BDE0FE", 2)
b += rect(92, 108, 16, 18, INK, 2)
b += circ(170, 62, 30, ORANGE) + txt(170, 58, "8→5", 16, "#FFF") + txt(170, 74, "Mon–Fri", 9, "#FFF", weight="normal")
b += txt(120, 140, "from eight to five", 13, GREY, weight="normal")
svg("c3-hours.svg", b)

# c4 — medical cross + stethoscope (no person)
b = rect(60, 50, 48, 48, GREEN, 8) + rect(76, 58, 16, 32, PAPER, 2) + rect(68, 66, 32, 16, PAPER, 2)
b += '<path d="M140 40 v28 a22 22 0 0 0 44 0 v-28" stroke="%s" stroke-width="5" fill="none"/>' % INK
b += circ(140, 38, 6, GREY) + circ(184, 38, 6, GREY) + circ(184, 92, 10, BLUE)
b += txt(150, 132, "a nurse · she works", 13, GREEN, weight="normal")
svg("c4-nurse.svg", b)

# c5 — tuk-tuk + shop awning
b = '<path d="M40 96 a28 26 0 0 1 56 0 z" fill="%s"/>' % ORANGE + circ(52, 104, 9, INK) + circ(84, 104, 9, INK) + rect(56, 74, 24, 12, "#FFB84C", 3)
b += '<path d="M140 52 h70 l-8 -14 h-54 z" fill="%s"/>' % RED
for i in range(4):
    b += rect(142 + i * 17, 52, 9, 8, PAPER if i % 2 else RED, 0)
b += rect(146, 62, 58, 44, "#F6E7CB", 3) + rect(166, 78, 18, 28, INK, 2)
b += txt(120, 138, "my mother's shop · he drives", 12, GREY, weight="normal")
svg("c5-family.svg", b)

# c6 — cooked fish + stacked clean dishes
b = '<path d="M46 78 q22 -18 44 0 q-10 14 -22 14 q-12 0 -22 -14z" fill="%s"/>' % BLUE + circ(58, 76, 2.5, PAPER)
b += '<path d="M90 78 l12 -8 v16 z" fill="%s"/>' % BLUE
b += rect(36, 96, 64, 8, "#EDF2F7", 3) + txt(68, 130, "cooks rice and fish", 11, GREY, weight="normal")
for i in range(3):
    b += circ(165, 52 + i * 20, 24 - i * 2, "#EDF2F7") + circ(165, 52 + i * 20, 14 - i * 2, PAPER)
b += '<path d="M198 40 q6 8 0 14 M206 36 q8 10 0 20" stroke="%s" stroke-width="2.5" fill="none"/>' % BLUE
b += txt(170, 130, "washes the dishes", 11, GREY, weight="normal")
svg("c6-dishes.svg", b)

# c7 — broom + Sunday calendar
b = rect(48, 34, 52, 56, PAPER, 6) + ('<rect x="48" y="34" width="52" height="16" rx="6" fill="%s"/>' % PURPLE)
b += txt(74, 46, "SUN", 12, "#FFF") + txt(74, 76, "អា", 18, INK)
b += '<path d="M150 34 v52" stroke="%s" stroke-width="5"/>' % "#C8A27A"
b += '<path d="M132 86 h36 l-6 30 h-24 z" fill="%s"/>' % ORANGE
for i in range(4):
    b += '<path d="M%d 92 v20" stroke="%s" stroke-width="2"/>' % (138 + i * 7, "#C8A27A")
b += txt(120, 138, "Does she clean…? — Yes, she does!", 11, GREY, weight="normal")
svg("c7-sunday.svg", b)

# c8 — phone chat bubble + thermometer
b = rect(56, 30, 92, 92, "#EDF2F7", 10) + rect(64, 40, 76, 26, GREEN, 6)
b += txt(102, 57, "I'm sick today", 11, "#FFF") + rect(64, 74, 60, 20, PAPER, 6)
b += '<path d="M84 94 h32 l-8 12 z" fill="%s"/>' % GREEN
b += rect(176, 44, 10, 56, "#EDF2F7", 5) + circ(181, 104, 10, RED) + rect(179, 60, 4, 38, RED, 2)
b += txt(120, 138, "sick ≠ six · ឈឺ", 13, RED, weight="normal")
svg("c8-sick.svg", b)

# tiles — two lanes BE vs action
b = (rect(20, 34, 96, 34, BLUE, 8) + txt(68, 55, "I'm tired · She's a nurse", 11, "#FFF") +
     rect(20, 78, 96, 34, GREEN, 8) + txt(68, 99, "I go to work", 12, "#FFF") +
     txt(175, 46, "អារម្មណ៍/វិជ្ជាជីវៈ", 13, BLUE) + txt(175, 92, "កិរិយា → គ្មាន be", 13, GREEN) +
     '<path d="M68 68 v10" stroke="%s" stroke-width="3"/>' % GREY + txt(120, 134, "ជួរពីរ — am/is/are vs NO be", 12, INK))
svg("x-belane.svg", b)

# tiles — three -s sounds
b = (txt(50, 60, "works", 17, RED) + '<path d="M34 72 q8 6 16 0 q8 6 16 0" stroke="%s" stroke-width="2.5" fill="none"/>' % RED + txt(50, 92, "hiss", 11, GREY, weight="normal") +
     txt(120, 60, "comes", 17, PURPLE) + '<path d="M104 72 q8 6 16 0 q8 6 16 0" stroke="%s" stroke-width="3.5" fill="none"/>' % PURPLE + txt(120, 92, "buzz", 11, GREY, weight="normal") +
     txt(192, 60, "washes", 17, ORANGE) + rect(178, 68, 28, 12, ORANGE, 4) + txt(192, 92, "+1 clap", 11, GREY, weight="normal") +
     txt(120, 130, "-s ៣ សំឡេង · -s លោតទៅពាក្យក្រោយ: works_at wakes_up", 13, INK))
svg("x-s3.svg", b)

# tiles — does steals the -s
b = (rect(24, 46, 84, 30, ORANGE, 8) + txt(66, 66, "Does she work?", 13, "#FFF") +
     rect(132, 46, 92, 30, "#EDF2F7", 8) + txt(178, 66, "*Does she works? ✗", 12, RED) +
     '<path d="M150 96 h44" stroke="%s" stroke-width="3"/>' % GREY + txt(172, 118, "does យក -s ទៅអស់", 13, INK) +
     circ(110, 60, 12, ORANGE) + txt(110, 65, "-s", 11, "#FFF"))
svg("x-steals.svg", b)

# tiles — adverb placement
b = (rect(20, 38, 130, 26, GREEN, 6) + txt(85, 55, "I usually wake up", 12, "#FFF") +
     rect(20, 74, 130, 26, BLUE, 6) + txt(85, 91, "I'm always busy", 12, "#FFF") +
     '<path d="M70 30 v-8 M100 30 v-8" stroke="%s" stroke-width="0"/>' % GREY +
     txt(175, 50, "→ នាំមុខកិរិយា", 12, GREEN) + txt(175, 90, "→ តាមក្រោយ am", 12, BLUE) +
     txt(120, 130, "every day ដាក់នៅចុងប្រយោគ", 13, INK))
svg("x-adverb.svg", b)

print("drawn:", sorted(os.listdir(OUT)))
