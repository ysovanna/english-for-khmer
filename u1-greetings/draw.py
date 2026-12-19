# -*- coding: utf-8 -*-
"""Flat 2D object drawings for u1-greetings (English for Khmer). Run: python draw.py"""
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


os.makedirs(OUT, exist_ok=True)

# c1. speech bubble "Hi!" with a small sun
svg('c1-bubble.svg',
    f'<circle cx="26" cy="24" r="10" fill="{YELLOW}"/>'
    + ''.join(f'<rect x="24.7" y="6" width="2.6" height="7" rx="1.3" fill="{YELLOW}" transform="rotate({a} 26 24)"/>' for a in range(0, 360, 45))
    + f'<path d="M44 26 H138 A14 14 0 0 1 152 40 V66 A14 14 0 0 1 138 80 H74 L54 96 L58 80 H44 A14 14 0 0 1 30 66 V40 A14 14 0 0 1 44 26Z" fill="{WHITE}" stroke="{LINE}" stroke-width="2.5"/>'
    + f'<text x="91" y="61" font-family="{SANS}" font-size="26" font-weight="800" fill="{BLUE}" text-anchor="middle">Hi!</text>')

# c2. simple smiling face
svg('c2-smile.svg',
    f'<circle cx="80" cy="50" r="34" fill="{YELLOW}" stroke="{LINE}" stroke-width="2"/>'
    f'<circle cx="68" cy="42" r="4" fill="{INK}"/><circle cx="92" cy="42" r="4" fill="{INK}"/>'
    f'<path d="M64 58 Q80 72 96 58" stroke="{INK}" stroke-width="4" fill="none" stroke-linecap="round"/>')

# c3. sun rising over a horizon
svg('c3-sunrise.svg',
    f'<path d="M14 74 H146" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>'
    f'<path d="M50 74 A30 30 0 0 1 110 74Z" fill="{YELLOW}"/>'
    + ''.join(f'<rect x="78.6" y="26" width="2.8" height="9" rx="1.4" fill="{YELLOW}" transform="rotate({a} 80 74)"/>' for a in (-60, -30, 0, 30, 60))
    + f'<path d="M28 56 h16 M118 60 h14" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>')

# c4. name tag sticker
svg('c4-tag.svg',
    f'<rect x="26" y="16" width="108" height="68" rx="8" fill="{WHITE}" stroke="{LINE}" stroke-width="2.5"/>'
    f'<path d="M26 24 A8 8 0 0 1 34 16 H126 A8 8 0 0 1 134 24 V36 H26Z" fill="{RED}"/>'
    f'<text x="80" y="31" font-family="{SANS}" font-size="13" font-weight="800" fill="{WHITE}" text-anchor="middle" letter-spacing="1">HELLO</text>'
    f'<text x="80" y="56" font-family="{SANS}" font-size="11" fill="#7A8296" text-anchor="middle" font-style="italic">my name is</text>'
    f'<path d="M46 70 Q80 62 114 70" stroke="{INK}" stroke-width="3" fill="none" stroke-linecap="round"/>')

# c5. ID card with photo box and lines
svg('c5-card.svg',
    f'<rect x="22" y="18" width="116" height="64" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="2.5"/>'
    f'<rect x="32" y="28" width="30" height="36" rx="4" fill="#EEF0F4" stroke="{LINE}" stroke-width="1.5"/>'
    f'<circle cx="47" cy="40" r="7" fill="#9AA3B2"/><path d="M36 60 Q47 48 58 60Z" fill="#9AA3B2"/>'
    f'<rect x="72" y="30" width="52" height="6" rx="3" fill="{INK}"/>'
    f'<rect x="72" y="42" width="40" height="5" rx="2.5" fill="{LINE}"/>'
    f'<rect x="72" y="52" width="46" height="5" rx="2.5" fill="{LINE}"/>'
    f'<rect x="72" y="64" width="26" height="8" rx="4" fill="{BLUE}"/>')

# c6. handshake pictogram (two flat hands clasped)
svg('c6-handshake.svg',
    f'<path d="M6 30 L40 18 L70 34 L58 48 L30 42 Z" fill="{BLUE}"/>'
    f'<path d="M154 30 L120 18 L90 34 L102 48 L130 42 Z" fill="{GREEN}"/>'
    f'<path d="M56 34 Q80 22 104 34 L104 52 Q92 62 80 58 Q68 62 56 52Z" fill="#E8B98A" stroke="{LINE}" stroke-width="2"/>'
    f'<path d="M66 46 v10 M78 50 v10 M90 50 v10 M100 46 v9" stroke="#C98F5E" stroke-width="3.5" stroke-linecap="round"/>'
    f'<path d="M56 42 L44 56 M104 42 L116 56" stroke="{LINE}" stroke-width="2.5" stroke-linecap="round"/>')

# c7. map pin over a dotted circle
svg('c7-pin.svg',
    f'<ellipse cx="80" cy="80" rx="46" ry="13" fill="none" stroke="{LINE}" stroke-width="2.5" stroke-dasharray="6 7"/>'
    f'<path d="M80 12 C62 12 50 25 50 40 C50 60 80 84 80 84 C80 84 110 60 110 40 C110 25 98 12 80 12Z" fill="{RED}"/>'
    f'<circle cx="80" cy="38" r="11" fill="{WHITE}"/>')

# c8. open door with light rays
svg('c8-door.svg',
    f'<rect x="52" y="8" width="76" height="84" rx="3" fill="#EEF0F4" stroke="{LINE}" stroke-width="2"/>'
    f'<path d="M52 92 L52 14 L18 26 L18 96 Z" fill="{NAVY}"/>'
    f'<circle cx="27" cy="60" r="3.2" fill="{YELLOW}"/>'
    + ''.join(f'<path d="M{70 + i * 14} 30 L{86 + i * 14} {58 + (i % 2) * 8}" stroke="{YELLOW}" stroke-width="4" stroke-linecap="round"/>' for i in range(4))
    + f'<rect x="14" y="92" width="132" height="5" rx="2.5" fill="{LINE}"/>')

# x-be. three word blocks am / is / are
svg('x-be.svg',
    f'<rect x="16" y="30" width="40" height="40" rx="9" fill="{BLUE}"/>'
    f'<rect x="60" y="30" width="40" height="40" rx="9" fill="{PURPLE}"/>'
    f'<rect x="104" y="30" width="40" height="40" rx="9" fill="{GREEN}"/>'
    + ''.join(f'<text x="{x}" y="56" font-family="{SANS}" font-size="15" font-weight="800" fill="{WHITE}" text-anchor="middle">{w}</text>' for x, w in ((36, 'am'), (80, 'is'), (124, 'are'))))

# x-swap. You are -> Are you?  (two arrows swapping)
svg('x-swap.svg',
    f'<rect x="12" y="18" width="56" height="26" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>'
    f'<text x="40" y="36" font-family="{SANS}" font-size="13" font-weight="700" fill="{INK}" text-anchor="middle">You are</text>'
    f'<rect x="92" y="56" width="56" height="26" rx="7" fill="{WHITE}" stroke="{LINE}" stroke-width="2"/>'
    f'<text x="120" y="74" font-family="{SANS}" font-size="13" font-weight="700" fill="{BLUE}" text-anchor="middle">Are you?</text>'
    f'<path d="M68 28 Q96 24 104 52" stroke="{ORANGE}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    f'<path d="M104 52 l-7 -6 M104 52 l1 -9" stroke="{ORANGE}" stroke-width="3.5" stroke-linecap="round"/>'
    f'<path d="M92 72 Q64 76 56 48" stroke="{GREEN}" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
    f'<path d="M56 48 l7 6 M56 48 l-1 9" stroke="{GREEN}" stroke-width="3.5" stroke-linecap="round"/>')

print('drawn:', sorted(os.listdir(OUT)))
