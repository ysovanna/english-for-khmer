# -*- coding: utf-8 -*-
"""Flat 2D object drawings for l0-foundations (English for Khmer). Run: python draw.py"""
import io
import os

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'img')
NAVY, INK, WHITE, LINE = '#1C2A4A', '#23262D', '#FFFFFF', '#C9CED8'
BLUE, GREEN, PURPLE, ORANGE = '#0052A4', '#00A84D', '#996CAC', '#EF7C1C'
YELLOW, RED = '#F5B700', '#D7372B'
SANS = 'Segoe UI, Arial, Helvetica, sans-serif'


def svg(name, body, vb='0 0 160 100'):
    s = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">{body}</svg>\n'
    io.open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n').write(s)


def block(x, y, w, color, label, fs=20, fillc=None):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{w}" rx="6" fill="{color}"/>'
            f'<text x="{x + w / 2:.0f}" y="{y + w / 2 + fs * .35:.0f}" font-family="{SANS}" font-size="{fs}" '
            f'font-weight="800" fill="{fillc or WHITE}" text-anchor="middle">{label}</text>')


os.makedirs(OUT, exist_ok=True)

# c1. alphabet blocks A B + vowel star
svg('c1-blocks.svg',
    block(24, 36, 40, BLUE, 'A') + block(70, 48, 32, GREEN, 'b', 15) +
    f'<path d="M126 30 l5.9 12 13.2 1.9 -9.6 9.3 2.3 13.1 -11.8-6.2 -11.8 6.2 2.3-13.1 -9.6-9.3 13.2-1.9Z" fill="{YELLOW}"/>'
    f'<rect x="14" y="80" width="132" height="5" rx="2.5" fill="{LINE}"/>')

# c2. magic wand over the letter e
svg('c2-wand.svg',
    f'<text x="60" y="72" font-family="{SANS}" font-size="58" font-weight="800" fill="{PURPLE}">e</text>'
    + f'<g transform="translate(104 34) rotate(38)"><rect x="-4" y="-46" width="8" height="52" rx="4" fill="{NAVY}"/>'
    f'<rect x="-4" y="-46" width="8" height="12" rx="4" fill="{WHITE}"/></g>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{YELLOW}"/>' for x, y, r in ((96, 14, 3), (128, 30, 2.4), (112, 58, 2), (86, 26, 1.8))))

# c3. ship vs sheep
svg('c3-boat-sheep.svg',
    f'<path d="M18 66 L70 66 L62 84 L26 84Z" fill="{RED}"/>'
    f'<rect x="36" y="50" width="16" height="16" fill="{WHITE}" stroke="{LINE}" stroke-width="1.5"/>'
    f'<path d="M44 50 V28 L62 42 H44Z" fill="{NAVY}"/>'
    + ''.join(f'<path d="M{8 + i * 14} 92 q7 -6 14 0" stroke="{BLUE}" stroke-width="3" fill="none"/>' for i in range(5))
    + f'<ellipse cx="116" cy="62" rx="24" ry="16" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>'
    + ''.join(f'<circle cx="{cx}" cy="{cy}" r="7" fill="{WHITE}" stroke="{LINE}" stroke-width="1.5"/>' for cx, cy in ((98, 54), (108, 47), (122, 46), (133, 52)))
    + f'<circle cx="136" cy="66" r="8" fill="#E8E4DC" stroke="{LINE}" stroke-width="1.5"/>'
    + f'<circle cx="139" cy="64" r="1.6" fill="{INK}"/>'
    + f'<rect x="102" y="76" width="4" height="12" rx="2" fill="#8A8F9B"/><rect x="126" y="76" width="4" height="12" rx="2" fill="#8A8F9B"/>')

# c4. open mouth, tongue at teeth
svg('c4-tongue.svg',
    f'<path d="M30 50 Q80 14 130 50 Q80 86 30 50Z" fill="{INK}"/>'
    f'<path d="M38 47 Q80 26 122 47 L118 55 Q80 40 42 55Z" fill="{WHITE}"/>'
    f'<path d="M64 58 Q80 92 96 58 Q80 66 64 58Z" fill="#E2665C"/>'
    f'<path d="M30 50 Q80 14 130 50" stroke="{LINE}" stroke-width="2.5" fill="none"/>')

# c5. lower lip touching upper teeth
svg('c5-lips.svg',
    f'<path d="M40 36 Q80 20 120 36 L116 48 Q80 36 44 48Z" fill="{WHITE}" stroke="{LINE}" stroke-width="1.5"/>'
    + ''.join(f'<path d="M{56 + i * 14} 36 V47" stroke="{LINE}" stroke-width="1.5"/>' for i in range(6))
    + f'<path d="M42 50 Q80 78 118 50 Q80 60 42 50Z" fill="#D9736B"/>'
    f'<path d="M52 52 Q80 66 108 52" stroke="#B65650" stroke-width="2.5" fill="none"/>')

# c6. airplane spelling S-O-K-H-A
svg('c6-plane.svg',
    f'<path d="M96 34 L138 26 L146 32 L112 44 Z" fill="{NAVY}"/>'
    f'<ellipse cx="104" cy="36" rx="34" ry="9" transform="rotate(-8 104 36)" fill="#3B4A6E"/>'
    f'<path d="M108 22 L120 8 L127 10 L120 24Z" fill="{NAVY}"/>'
    + ''.join(f'<circle cx="{x}" cy="{y}" r="2.6" fill="{LINE}"/>' for x, y in ((92, 52), (80, 60), (68, 68)))
    + block(14, 62, 22, BLUE, 'R', 13) + block(40, 62, 22, GREEN, 'A', 13) + block(66, 62, 22, PURPLE, 'T', 13)
    + block(92, 62, 22, ORANGE, 'H', 13) + block(118, 62, 22, RED, 'A', 13))

# c7. sh ch th tiles
svg('c7-tiles.svg',
    block(20, 30, 36, BLUE, 'sh', 16) + block(62, 30, 36, GREEN, 'ch', 16) + block(104, 30, 36, ORANGE, 'th', 16)
    + f'<path d="M38 74 Q80 86 122 74" stroke="{LINE}" stroke-width="2.5" fill="none"/>'
    + f'<text x="80" y="94" font-family="{SANS}" font-size="12" fill="#7A8296" text-anchor="middle">= one sound each</text>')

# c8. SVO blocks I | drink | water
svg('c8-svo.svg',
    f'<rect x="14" y="34" width="34" height="32" rx="7" fill="{BLUE}"/>'
    f'<text x="31" y="56" font-family="{SANS}" font-size="16" font-weight="800" fill="{WHITE}" text-anchor="middle">I</text>'
    f'<rect x="60" y="34" width="42" height="32" rx="7" fill="{GREEN}"/>'
    f'<text x="81" y="56" font-family="{SANS}" font-size="13" font-weight="800" fill="{WHITE}" text-anchor="middle">drink</text>'
    f'<rect x="114" y="34" width="36" height="32" rx="7" fill="{PURPLE}"/>'
    f'<text x="132" y="56" font-family="{SANS}" font-size="12" font-weight="800" fill="{WHITE}" text-anchor="middle">water</text>'
    + ''.join(f'<path d="M{49 + i * 53} 50 l7 0 M{52 + i * 53} 46 l4 4 -4 4" stroke="{INK}" stroke-width="2.5" fill="none"/>' for i in (0, 1))
    + f'<text x="80" y="88" font-family="{SANS}" font-size="11" fill="#7A8296" text-anchor="middle">who · does · what</text>')

# c9. bridge of am/is/are over a gap
svg('c9-bridge.svg',
    f'<rect x="8" y="54" width="34" height="38" rx="4" fill="{NAVY}"/>'
    f'<rect x="118" y="54" width="34" height="38" rx="4" fill="{NAVY}"/>'
    + block(46, 40, 22, BLUE, 'am', 9) + block(70, 40, 22, PURPLE, 'is', 9) + block(94, 40, 22, GREEN, 'are', 8.5)
    + f'<rect x="44" y="62" width="74" height="5" rx="2.5" fill="{LINE}"/>'
    + f'<text x="25" y="40" font-family="{SANS}" font-size="13" font-weight="800" fill="{INK}" text-anchor="middle">I</text>'
    + f'<text x="135" y="40" font-family="{SANS}" font-size="12" font-weight="800" fill="{INK}" text-anchor="middle">fine</text>')

# c10. two phones + big s
svg('c10-phones.svg',
    f'<rect x="30" y="14" width="30" height="56" rx="6" fill="{NAVY}"/><rect x="33" y="20" width="24" height="42" rx="2" fill="#EEF0F4"/>'
    f'<rect x="98" y="14" width="30" height="56" rx="6" fill="{NAVY}"/><rect x="101" y="20" width="24" height="42" rx="2" fill="#EEF0F4"/>'
    f'<text x="80" y="58" font-family="{SANS}" font-size="36" font-weight="800" fill="{ORANGE}" text-anchor="middle">+s</text>')

# c11. question mark + Do badge
svg('c11-qmark.svg',
    f'<text x="72" y="84" font-family="{SANS}" font-size="86" font-weight="800" fill="{BLUE}" text-anchor="middle">?</text>'
    f'<rect x="98" y="16" width="44" height="26" rx="13" fill="{ORANGE}"/>'
    f'<text x="120" y="34" font-family="{SANS}" font-size="15" font-weight="800" fill="{WHITE}" text-anchor="middle">Do</text>')

print('drawn:', sorted(os.listdir(OUT)))
