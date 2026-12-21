# -*- coding: utf-8 -*-
"""U6 flat SVG art — 8 card images + 4 explain tiles. No photos, no people."""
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

# c1 — desk + computer + role badges
b = rect(30, 84, 120, 10, "#B0793C", 3) + rect(46, 94, 10, 30, "#8A5F30", 2) + rect(124, 94, 10, 30, "#8A5F30", 2)
b += rect(56, 48, 68, 40, INK, 4) + rect(62, 54, 56, 28, "#BDE0FE", 2) + rect(82, 88, 16, 6, GREY, 1)
b += rect(166, 34, 52, 20, BLUE, 5) + txt(192, 48, "manager", 9.5, "#FFF")
b += rect(166, 60, 52, 20, GREEN, 5) + txt(192, 74, "engineer", 9.5, "#FFF")
b += rect(166, 86, 52, 20, ORANGE, 5) + txt(192, 100, "salesperson", 8.5, "#FFF")
b += txt(120, 138, "an engineer · on my desk", 13, GREY, weight="normal")
svg("c1-office.svg", b)

# c2 — printer + document + paper stack
b = rect(40, 60, 76, 34, INK, 5) + rect(52, 48, 52, 12, GREY, 2) + rect(56, 94, 44, 20, PAPER, 2)
b += '<path d="M56 94 h44" stroke="%s" stroke-width="2"/>' % GREY + circ(104, 70, 4, GREEN)
b += rect(146, 44, 56, 40, "#FFF", 3) + ('<rect x="146" y="44" width="56" height="40" rx="3" fill="none" stroke="%s" stroke-width="2"/>' % BLUE)
b += '<path d="M154 56 h40 M154 64 h40 M154 72 h28" stroke="%s" stroke-width="2.5"/>' % GREY + txt(174, 98, "document", 11, BLUE)
b += rect(150, 108, 48, 10, "#F6E7CB", 2) + rect(152, 104, 48, 10, "#EFE0C0", 2) + txt(174, 132, "some paper", 11, GREY, weight="normal")
b += txt(78, 138, "Could you print…?", 13, INK)
svg("c2-print.svg", b)

# c3 — envelope + chat bubble + clock at two
b = rect(34, 50, 64, 44, PURPLE, 5) + '<path d="M34 54 l32 24 32 -24" stroke="%s" stroke-width="3" fill="none"/>' % PAPER
b += ('<path d="M120 36 h76 a8 8 0 0 1 8 8 v28 a8 8 0 0 1 -8 8 h-48 l-14 12 v-12 h-14 a8 8 0 0 1 -8 -8 v-28 a8 8 0 0 1 8 -8z" fill="%s"/>' % BLUE +
      txt(158, 62, "in a meeting", 11, "#FFF"))
b += circ(70, 122, 18, PAPER) + '<circle cx="70" cy="122" r="18" fill="none" stroke="%s" stroke-width="3"/>' % ORANGE + '<path d="M70 122 v-10 M70 122 h8" stroke="%s" stroke-width="2.5"/>' % INK
b += txt(160, 122, "call you back at two", 12, GREY, weight="normal")
svg("c3-email.svg", b)

# c4 — chat 'Hi Sophea!' + calendar tomorrow + check yesterday
b = ('<path d="M30 34 h96 a10 10 0 0 1 10 10 v30 a10 10 0 0 1 -10 10 h-58 l-16 14 v-14 h-22 a10 10 0 0 1 -10 -10 v-30 a10 10 0 0 1 10 -10z" fill="%s"/>' % PURPLE +
     txt(78, 64, "Hi Sophea!", 15, "#FFF"))
b += rect(152, 34, 60, 60, PAPER, 6) + ('<rect x="152" y="34" width="60" height="18" rx="6" fill="%s"/>' % ORANGE)
b += txt(182, 47, "TOMORROW", 9, "#FFF") + txt(182, 78, "ថ្ងៃស្អែក", 13, INK)
b += circ(60, 118, 14, GREEN) + '<path d="M53 118 l5 5 9 -10" stroke="%s" stroke-width="3" fill="none"/>' % PAPER + txt(120, 122, "checked yesterday", 12, GREY, weight="normal")
b += txt(160, 122, "going to meet", 12, BLUE)
svg("c4-chat.svg", b)

# c5 — bank building + passport + pen signing form
b = '<path d="M36 62 l34 -20 34 20 z" fill="%s"/>' % GREEN + rect(42, 62, 56, 8, "#CDE8D5", 1)
for i in range(3): b += rect(48 + i * 18, 72, 8, 26, "#CDE8D5", 1)
b += rect(36, 98, 68, 8, GREEN, 2) + txt(70, 122, "bank", 12, INK)
b += rect(130, 40, 40, 52, "#7A1F1F", 4) + circ(150, 60, 9, "#C9A227") + txt(150, 84, "passport", 8.5, PAPER, weight="normal")
b += rect(182, 44, 44, 56, "#FFF", 3) + ('<rect x="182" y="44" width="44" height="56" rx="3" fill="none" stroke="%s" stroke-width="2"/>' % GREY)
b += '<path d="M190 60 h28 M190 70 h28 M190 80 h18" stroke="%s" stroke-width="2"/>' % GREY + '<path d="M196 92 q8 -8 16 -4" stroke="%s" stroke-width="2.5" fill="none"/>' % BLUE
b += txt(204, 116, "sign here", 10.5, BLUE) + txt(120, 138, "Could I open an account?", 13, INK)
svg("c5-bank.svg", b)

# c6 — dollar bill <-> riel note + QR
b = rect(34, 46, 66, 34, GREEN, 4) + circ(67, 63, 10, "#CDE8D5") + txt(67, 68, "$", 12, INK)
b += rect(140, 46, 66, 34, BLUE, 4) + circ(173, 63, 10, "#BDE0FE") + txt(173, 68, "៛", 12, INK)
b += '<path d="M104 56 h32 M136 56 l-6 -5 m6 5 l-6 5" stroke="%s" stroke-width="2.5"/>' % ORANGE + '<path d="M136 74 h-32 M104 74 l6 -5 m-6 5 l6 5" stroke="%s" stroke-width="2.5"/>' % ORANGE
b += rect(96, 96, 48, 48, INK, 4) + rect(102, 102, 36, 36, PAPER, 2)
for i in range(4):
    for j in range(4):
        if (i + j) % 2 == 0: b += rect(105 + i * 8, 105 + j * 8, 7, 7, INK, 0)
b += txt(60, 122, "exchange", 13, GREEN) + txt(184, 122, "riel", 13, BLUE)
svg("c6-exchange.svg", b)

# c7 — parcel box + stamp + address lines + scale
b = rect(36, 56, 60, 48, "#C9A227", 4) + '<path d="M36 72 h60 M66 56 v48" stroke="%s" stroke-width="3"/>' % "#8A6F1F"
b += rect(112, 44, 40, 30, RED, 3) + circ(132, 59, 8, PAPER) + txt(132, 90, "stamp", 11, RED)
b += rect(166, 44, 56, 44, "#FFF", 3) + ('<rect x="166" y="44" width="56" height="44" rx="3" fill="none" stroke="%s" stroke-width="2"/>' % GREY)
b += '<path d="M174 58 h40 M174 68 h40 M174 78 h26" stroke="%s" stroke-width="2.5"/>' % GREY + txt(194, 102, "address", 11, GREY, weight="normal")
b += rect(40, 112, 52, 12, INK, 3) + circ(66, 112, 8, GREY) + txt(120, 138, "send a parcel · two kilos", 13, INK)
svg("c7-parcel.svg", b)

# c8 — question bubble 'When will…?' + van + calendar tomorrow
b = ('<path d="M34 32 h100 a10 10 0 0 1 10 10 v30 a10 10 0 0 1 -10 10 h-60 l-16 14 v-14 h-24 a10 10 0 0 1 -10 -10 v-30 a10 10 0 0 1 10 -10z" fill="%s"/>' % ORANGE +
     txt(84, 62, "When will…?", 15, "#FFF"))
b += rect(150, 92, 56, 26, BLUE, 4) + '<path d="M206 100 h14 l8 10 v8 h-22 z" fill="%s"/>' % GREY + circ(164, 122, 7, INK) + circ(200, 122, 7, INK)
b += rect(36, 96, 56, 40, PAPER, 5) + ('<rect x="36" y="96" width="56" height="14" rx="5" fill="%s"/>' % RED)
b += txt(64, 107, "TOMORROW", 8, "#FFF") + txt(64, 128, "ថ្ងៃស្អែក", 11, INK)
b += txt(150, 60, "won't arrive late", 13, GREEN)
svg("c8-whenq.svg", b)

# tiles — will invariant
b = (rect(20, 34, 200, 24, BLUE, 7) + txt(120, 50, "will + bare V · no to · no -s · no am", 11.5, "#FFF") +
     rect(20, 64, 96, 24, GREEN, 7) + txt(68, 80, "I'll send it", 12, "#FFF") +
     rect(124, 64, 96, 24, RED, 7) + txt(172, 80, "*I will to ✗", 12, "#FFF") +
     txt(120, 112, "នឹងខ្មែរ = will មិនប្ដូរតាមបុគ្គល", 13, INK) + txt(120, 134, "won't = negative · She'll call you back", 12, GREY, weight="normal"))
svg("x-will.svg", b)

# tiles — mass vs count
b = (rect(16, 34, 100, 26, GREEN, 7) + txt(66, 51, "some paper (mass)", 11.5, "#FFF") +
     rect(16, 66, 100, 26, RED, 7) + txt(66, 83, "*a paper ✗", 12, "#FFF") +
     rect(124, 34, 100, 26, BLUE, 7) + txt(174, 51, "a document ✓", 12, "#FFF") +
     rect(124, 66, 100, 26, RED, 7) + txt(174, 83, "*an information ✗", 10.5, "#FFF") +
     txt(120, 116, "ក្រដាស/ព័ត៌មាន = mass · ឯកសារ = countable", 12.5, INK) +
     txt(120, 138, "some information · a piece of paper", 12, GREY, weight="normal"))
svg("x-masscount.svg", b)

# tiles — /p/ puff test
b = (txt(56, 52, "PEN", 15, ORANGE) + '<path d="M40 60 q-8 -4 -14 0 M40 66 q-10 -2 -16 4" stroke="%s" stroke-width="2.5" fill="none"/>' % GREY +
     txt(120, 52, "PAR-cel", 15, ORANGE) + '<path d="M104 60 q-8 -4 -14 0 M104 66 q-10 -2 -16 4" stroke="%s" stroke-width="2.5" fill="none"/>' % GREY +
     txt(190, 52, "stamp", 15, BLUE) + '<path d="M176 62 h28" stroke="%s" stroke-width="3"/>' % BLUE +
     txt(120, 96, "ផ្លុំខ្យល់មុន p ស្ដើង! · stamp = s-hiss បន្ទាប់មកបបូរមាត់ស្ងប់", 12.5, INK) +
     txt(120, 122, "តែម ចប់ -m គ្មាន -p — កុំបន្ថែម /p/!", 13, RED))
svg("x-puff.svg", b)

# tiles — address guardrail
b = (rect(16, 34, 100, 26, PURPLE, 7) + txt(66, 51, "Hi Sophea!", 12.5, "#FFF") +
     rect(124, 34, 100, 26, BLUE, 7) + txt(174, 51, "Dear Ms. Sok,", 12, "#FFF") +
     rect(16, 66, 208, 24, RED, 7) + txt(120, 82, "*Dear Mr. Sophea ✗ (title + first name)", 11.5, "#FFF") +
     txt(120, 112, "សហការី = ឈ្មោះសុទ្ធ · ខាងក្រៅ = តំណែង + នាមត្រកូល", 12.5, INK) +
     txt(120, 136, "Thank you, / Best regards,", 12, GREY, weight="normal"))
svg("x-address.svg", b)

print("drawn:", sorted(os.listdir(OUT)))
