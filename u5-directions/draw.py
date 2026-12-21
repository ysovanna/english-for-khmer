# -*- coding: utf-8 -*-
"""U5 flat SVG art — 8 card images + 4 explain tiles. No photos, no people."""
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

# c1 — street map with pin on corner near market
b = rect(30, 26, 180, 96, "#EDF2F7", 8)
b += '<path d="M30 74 h180 M120 26 v96" stroke="%s" stroke-width="8"/>' % PAPER
b += txt(75, 50, "Street 51", 11, GREY, weight="normal") + txt(165, 100, "Central Market", 10, GREY, weight="normal")
b += '<path d="M120 74 a10 10 0 0 1 -10 -10 q0 -10 10 -18 q10 8 10 18 a10 10 0 0 1 -10 10z" fill="%s"/>' % RED + circ(120, 54, 4, PAPER)
b += txt(120, 138, "on the corner · near Ø", 13, GREY, weight="normal")
svg("c1-map.svg", b)

# c2 — straight arrow + left turn at traffic light
b = '<path d="M40 110 h70 v-56" stroke="%s" stroke-width="8" fill="none"/>' % BLUE + '<path d="M98 44 l12 16 h-24 z" fill="%s"/>' % BLUE
b += rect(150, 30, 22, 56, INK, 6) + circ(161, 44, 7, RED) + circ(161, 60, 7, ORANGE) + circ(161, 76, 7, GREEN)
b += '<path d="M150 96 h-30" stroke="%s" stroke-width="4"/>' % GREY + txt(120, 138, "go straight · turn left at the light", 12, GREY, weight="normal")
svg("c2-directions.svg", b)

# c3 — tuk-tuk + QR phone
b = '<path d="M40 96 a28 26 0 0 1 56 0 z" fill="%s"/>' % ORANGE + circ(52, 104, 9, INK) + circ(84, 104, 9, INK) + rect(56, 74, 24, 12, "#FFB84C", 3)
b += rect(150, 34, 44, 76, INK, 8) + rect(156, 42, 32, 56, PAPER, 3)
for i in range(4):
    for j in range(4):
        if (i + j) % 2 == 0: b += rect(160 + i * 7, 46 + j * 7, 6, 6, INK, 0)
b += txt(120, 138, "take me to BKK1 · by QR", 13, GREY, weight="normal")
svg("c3-tuktuk.svg", b)

# c4 — bus + ticket
b = rect(36, 52, 96, 44, BLUE, 8) + rect(44, 60, 24, 16, "#BDE0FE", 3) + rect(76, 60, 24, 16, "#BDE0FE", 3)
b += circ(56, 100, 9, INK) + circ(112, 100, 9, INK) + txt(84, 88, "bus", 13, PAPER)
b += rect(152, 56, 60, 36, ORANGE, 4) + '<path d="M152 74 h60" stroke="%s" stroke-width="2" stroke-dasharray="4 3"/>' % PAPER
b += circ(182, 56, 5, PAPER) + txt(182, 80, "ticket", 11, "#FFF")
b += txt(120, 138, "a bus ticket to Siem Reap", 13, GREY, weight="normal")
svg("c4-busticket.svg", b)

# c5 — passport + flight ticket + key card
b = rect(36, 44, 52, 68, "#7A1F1F", 6) + circ(62, 68, 12, "#C9A227") + txt(62, 100, "passport", 9, PAPER, weight="normal")
b += rect(104, 52, 76, 30, GREEN, 4) + txt(142, 71, "flight ticket", 10, "#FFF")
b += rect(104, 90, 52, 22, PURPLE, 4) + circ(120, 101, 5, PAPER) + txt(146, 105, "room", 10, GREY, weight="normal")
b += txt(120, 138, "Can I check in?", 13, INK)
svg("c5-checkin.svg", b)

# c6 — calendar 'yesterday' + bus icon
b = rect(44, 30, 76, 76, PAPER, 8) + ('<rect x="44" y="30" width="76" height="20" rx="8" fill="%s"/>' % PURPLE)
b += txt(82, 45, "YESTERDAY", 10, "#FFF") + txt(82, 88, "ម្សិល", 16, INK)
b += rect(146, 60, 60, 30, BLUE, 6) + circ(158, 94, 7, INK) + circ(194, 94, 7, INK) + txt(176, 80, "went", 12, PAPER)
b += txt(120, 138, "I went · I bought · it took", 13, GREY, weight="normal")
svg("c6-yesterday.svg", b)

# c7 — hotel + market stall + noon clock
b = rect(40, 40, 56, 66, GREEN, 4)
for r_ in range(3):
    for c_ in range(2):
        b += rect(50 + c_ * 22, 50 + r_ * 18, 12, 10, "#BDE0FE", 2)
b += '<path d="M130 60 h44 l-6 -12 h-32 z" fill="%s"/>' % RED + rect(134, 60, 36, 30, "#F6E7CB", 3)
b += circ(205, 50, 18, PAPER) + '<circle cx="205" cy="50" r="18" fill="none" stroke="%s" stroke-width="3"/>' % ORANGE + '<path d="M205 50 v-10 M205 50 h7" stroke="%s" stroke-width="2.5"/>' % INK
b += txt(120, 138, "arrived_at · checked_in · stayed", 12, GREY, weight="normal")
svg("c7-trip.svg", b)

# c8 — question bubble + bus + airplane
b = ('<path d="M40 36 h96 a10 10 0 0 1 10 10 v34 a10 10 0 0 1 -10 10 h-58 l-16 14 v-14 h-22 a10 10 0 0 1 -10 -10 v-34 a10 10 0 0 1 10 -10z" fill="%s"/>' % PURPLE +
     txt(88, 68, "Did you…?", 17, "#FFF"))
b += rect(150, 92, 44, 22, BLUE, 5) + circ(160, 118, 5, INK) + circ(186, 118, 5, INK)
b += '<path d="M150 44 l30 -8 8 4 -22 10 24 2 -6 8 h-30 z" fill="%s"/>' % GREY
b += txt(120, 138, "Did you take a flight?", 13, INK)
svg("c8-didq.svg", b)

# tiles — jih split into three lanes
b = (rect(16, 34, 96, 26, ORANGE, 7) + txt(64, 51, "take a tuk-tuk", 11, "#FFF") +
     rect(16, 66, 96, 26, BLUE, 7) + txt(64, 83, "by bus (no 'a')", 11, "#FFF") +
     rect(16, 98, 96, 26, GREEN, 7) + txt(64, 115, "ride a motorbike", 11, "#FFF") +
     txt(170, 60, "ជិះ = ៣ ទម្រង់", 13, INK) + txt(170, 84, "*by a bus ✗", 12, RED) + txt(170, 108, "*ride a taxi ✗", 12, RED))
svg("x-jih.svg", b)

# tiles — -ed three sounds
b = (txt(50, 56, "walked", 15, BLUE) + '<path d="M34 66 l8 8 M42 74 l-8 0" stroke="%s" stroke-width="2.5"/>' % BLUE + txt(50, 92, "tap /t/", 11, GREY, weight="normal") +
     txt(120, 56, "stayed", 15, PURPLE) + '<path d="M104 66 q8 6 16 0" stroke="%s" stroke-width="3.5" fill="none"/>' % PURPLE + txt(120, 92, "buzz /d/", 11, GREY, weight="normal") +
     txt(192, 56, "waited", 15, ORANGE) + rect(178, 64, 28, 12, ORANGE, 4) + txt(192, 92, "2 claps /ɪd/", 10, GREY, weight="normal") +
     txt(120, 126, "-ed: tap · buzz · ២ clap (ក្រោយ t/d)", 12, INK))
svg("x-ed3.svg", b)

# tiles — did steals the past
b = (rect(24, 46, 84, 30, PURPLE, 8) + txt(66, 66, "Did you go?", 13, "#FFF") +
     rect(132, 46, 92, 30, "#EDF2F7", 8) + txt(178, 66, "*Did you went? ✗", 12, RED) +
     circ(110, 60, 12, PURPLE) + txt(110, 65, "-ed", 9, "#FFF") +
     '<path d="M150 96 h44" stroke="%s" stroke-width="3"/>' % GREY + txt(172, 118, "did លេបអតីតកាល", 13, INK))
svg("x-didsteals.svg", b)

# tiles — locked chunks
b = (rect(20, 34, 200, 22, GREEN, 6) + txt(120, 49, "on the corner · at the traffic light", 11, "#FFF") +
     rect(20, 62, 200, 22, BLUE, 6) + txt(120, 77, "near Ø the market · go to the airport", 11, "#FFF") +
     rect(20, 90, 200, 22, ORANGE, 6) + txt(120, 105, "arrive at the hotel · arrive in Siem Reap", 10.5, "#FFF") +
     txt(120, 134, "ខ្មែរ «នៅ» គ្របដណ្ដប់ — អង់គ្លេសជ្រើស at/in/on", 12, INK))
svg("x-chunks.svg", b)

print("drawn:", sorted(os.listdir(OUT)))
