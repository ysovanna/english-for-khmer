# -*- coding: utf-8 -*-
"""U3 flat SVG art — 8 card images + 4 explain tiles. No photos, no people."""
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

def cup(x, color):  # simple takeaway cup centered at x
    return ('<path d="M%d 45 h44 l-6 80 h-32 z" fill="%s"/>' % (x, color) +
            rect(x - 3, 38, 50, 10, INK, 3))

# c1 — iced coffee with milk swirl
b = cup(95, "#6F4E37") + '<rect x="102" y="55" width="30" height="26" rx="4" fill="#C8A27A"/>'
for i in range(3):
    b += rect(105 + i * 9, 58 + (i % 2) * 7, 7, 7, "#FFF", 2)
b += '<path d="M112 96 q8 8 16 0" stroke="%s" stroke-width="3" fill="none"/>' % PAPER
b += rect(115, 20, 6, 24, BLUE, 3) + txt(120, 138, "iced coffee · កាហ្វេទឹកកក", 13, GREY, weight="normal")
svg("c1-coffee.svg", b)

# c2 — less sugar, less ice, to go lid
b = cup(60, "#C8A27A") + rect(57, 34, 50, 8, GREEN, 3)
b += txt(82, 132, "less", 14, GREEN)
for i in range(2):
    b += rect(96 + i * 12, 60 - i * 4, 8, 8, "#BDE0FE", 2)
b += '<path d="M150 75 h44" stroke="%s" stroke-width="4"/>' % ORANGE + '<path d="M186 65 l14 10 -14 10 z" fill="%s"/>' % ORANGE
b += rect(152, 96, 44, 26, ORANGE, 4) + txt(174, 113, "to go", 13, "#FFF")
svg("c2-mods.svg", b)

# c3 — bowl of noodles + water bottle
b = '<path d="M40 80 a45 30 0 0 0 90 0 z" fill="%s"/>' % GREEN + rect(36, 72, 98, 10, "#007626", 5)
for i in range(4):
    b += '<path d="M%d 74 q6 -14 12 0" stroke="#F2C94C" stroke-width="3" fill="none"/>' % (52 + i * 18)
b += rect(170, 40, 26, 76, "#BDE0FE", 6) + rect(176, 30, 14, 12, BLUE, 3) + txt(183, 132, "a bottle of water", 11, GREY, weight="normal")
b += txt(85, 132, "a bowl of rice noodles", 11, GREY, weight="normal")
svg("c3-bowl.svg", b)

# c4 — plate: rice, fish, salad
b = circ(90, 82, 46, "#EDF2F7") + circ(90, 82, 38, PAPER)
b += '<ellipse cx="75" cy="72" rx="16" ry="10" fill="%s"/>' % INK.replace("#1C2733", "#E9ECEF")
b += '<path d="M64 92 q16 -12 34 0 q-8 10 -17 10 q-9 0 -17 -10z" fill="%s"/>' % BLUE + circ(92, 90, 2.5, PAPER)
b += circ(112, 70, 9, GREEN) + circ(104, 64, 6, "#F5A623")
b += txt(180, 60, "rice", 13, GREY, weight="normal") + txt(180, 80, "fresh fish", 13, GREY, weight="normal") + txt(180, 100, "salad", 13, GREY, weight="normal")
b += '<path d="M152 76 h-14" stroke="%s" stroke-width="2"/>' % GREY
svg("c4-plate.svg", b)

# c5 — ripe mangoes + check
for i, mx in enumerate([70, 110, 150]):
    b += '<ellipse cx="%d" cy="%d" rx="26" ry="20" fill="%s"/>' % (mx, 80 - (i == 1) * 14, ["#F5A623", ORANGE, "#FFB84C"][i])
b += '<path d="M96 40 q6 -10 14 -6" stroke="%s" stroke-width="3" fill="none"/>' % GREEN
b += circ(196, 46, 18, GREEN) + '<path d="M188 46 l6 6 10 -12" stroke="%s" stroke-width="4" fill="none"/>' % PAPER
b += txt(120, 132, "ripe and sweet? ទុំ និងផ្អែម?", 13, GREY, weight="normal")
svg("c5-mango.svg", b)

# c6 — bag of mangoes + 10,000 note
b = '<path d="M52 60 h64 l-8 70 h-48 z" fill="%s"/>' % ORANGE + '<path d="M66 60 a16 14 0 0 1 36 0" stroke="%s" stroke-width="4" fill="none"/>' % INK
b += circ(72, 88, 10, "#FFB84C") + circ(94, 92, 10, "#F5A623") + circ(82, 108, 9, ORANGE)
for i in range(2):
    b += rect(140 + i * 6, 56 + i * 10, 76, 34, PURPLE if i == 1 else "#C7AFD6", 4)
b += txt(180, 92, "10,000", 15, PAPER if True else INK) + txt(180, 126, "= មួយម៉ឺន", 13, PURPLE)
svg("c6-bundle.svg", b)

# c7 — chili + flame
b = '<path d="M96 40 q-6 34 -30 52 q-8 6 -2 12 q6 6 14 0 q28 -20 34 -56 z" fill="%s"/>' % RED
b += '<path d="M96 40 q4 -10 14 -8" stroke="%s" stroke-width="5" fill="none"/>' % GREEN
b += '<path d="M160 62 q-14 16 -6 30 q4 8 14 8 q12 0 14 -12 q2 -10 -8 -18 q-2 8 -8 8 q-6 0 -6 -16z" fill="%s"/>' % ORANGE
b += txt(170, 130, "ហិរ = spicy", 14, RED) + txt(75, 130, "Do you like…?", 12, GREY, weight="normal")
svg("c7-chili.svg", b)

# c8 — tea cup + ice cream scoop
b = '<path d="M60 70 h48 l-6 40 h-36 z" fill="%s"/>' % GREEN + '<path d="M108 76 a12 12 0 0 1 0 22" stroke="%s" stroke-width="5" fill="none"/>' % GREEN
b += rect(56, 64, 56, 8, "#007626", 3) + txt(84, 132, "some tea?", 13, GREY, weight="normal")
b += circ(168, 92, 26, "#FBD38D") + '<path d="M150 96 q9 -14 18 0 q9 -14 18 0" stroke="%s" stroke-width="3" fill="none"/>' % PAPER
b += rect(152, 112, 32, 16, "#C8A27A", 3) + txt(168, 138, "ICE cream", 12, INK)
svg("c8-offer.svg", b)

# tiles
b = ('<path d="M40 34 h160 a12 12 0 0 1 12 12 v44 a12 12 0 0 1 -12 12 h-96 l-20 18 v-18 h-44 a12 12 0 0 1 -12 -12 v-44 a12 12 0 0 1 12 -12 z" fill="%s"/>' % BLUE +
     txt(120, 72, "Can I have …, please?", 18, "#FFF") + txt(120, 130, "*I want / *Give me ✗", 14, RED))
svg("x-frame.svg", b)

b = (rect(24, 40, 96, 30, ORANGE, 8) + txt(72, 60, "ទឹកកក + កាហ្វេ", 14, "#FFF") +
     rect(120, 40, 96, 30, BLUE, 8) + txt(168, 60, "iced + coffee", 14, "#FFF") +
     '<path d="M72 78 v20 M168 78 v-14" stroke="%s" stroke-width="3"/>' % GREY +
     '<path d="M72 98 h96" stroke="%s" stroke-width="3" stroke-dasharray="5 4"/>' % GREY +
     '<path d="M160 92 l12 6 -12 6 z" fill="%s"/>' % GREY + txt(120, 132, "ខ្មែរតាមក្រោយ · អង់គ្លេសនាំមុខ", 13, INK))
svg("x-flip.svg", b)

b = ('<path d="M40 76 a32 22 0 0 0 64 0 z" fill="%s"/>' % GREEN + rect(38, 70, 68, 8, "#007626", 4) +
     rect(150, 44, 24, 66, "#BDE0FE", 6) + rect(156, 34, 12, 12, BLUE, 3) +
     txt(72, 122, "a bowl of", 13, INK) + txt(162, 128, "a bottle of", 12, INK) +
     txt(120, 40, "*an water ✗", 15, RED))
svg("x-bowl.svg", b)

b = ('<path d="M76 36 q-5 28 -25 42 q-7 5 -2 10 q5 5 12 0 q23 -16 28 -46 z" fill="%s"/>' % RED +
     txt(70, 122, "spicy ហិរ", 14, RED) +
     rect(150, 40, 16, 66, "#EDF2F7", 8) + circ(158, 106, 12, RED) + '<path d="M172 52 h-10 M172 68 h-10 M172 84 h-10" stroke="%s" stroke-width="2"/>' % GREY +
     txt(158, 132, "hot ក្ដៅ", 14, INK))
svg("x-spicy.svg", b)

print("drawn:", sorted(os.listdir(OUT)))
