# english-for-khmer · project state

**What:** English course for native Khmer speakers (CEFR Pre-A1→A2), built from the owner's
4-week EFL curriculum prompt. Study language `en`, support language `ខ្មែរ` — see `site.json`.
Voice: `en-US-AndrewNeural` (edge-tts).

**Status (2026-12-19):** Unit 1 built and verified locally. **Owner review pending — do NOT push
to GitHub until approved.** Planned repo when approved: `ysovanna/english-for-khmer`, public,
Pages from `main` root (see studybook skill reference 01).

## Built
- `l0-foundations/` — Letters & Sounds BEFORE speaking: 11 cards (letters vs sounds, silent e,
  ship/sheep, th, v, spell-your-name, sh/ch/th, the 4 rules), traps, grammar drills, spelling Q&A,
  survival lines, 16 vocab incl. minimal pairs; 11 flat SVGs (draw.py), 48 audio clips. Published
  2026-12-18 so it is station 01 on the hub line. Audited: no overflow @390/desktop, imgs load,
  audio 200s.
- `u1-greetings/` — Greetings & Identity: 8 cards, Traps/Grammar(am·is·are)/Real questions/Survival
  blocks, 22 vocab (`English | POS · Khmer · collocation` format), 10 flat SVGs (draw.py),
  51 audio clips. Audited: no overflow @390px/desktop, all imgs load, audio 200s, tabs+hash work,
  focus mode + hide toggles work, Noto Sans Khmer renders.

## Not yet built (curriculum themes)
Week 2 Numbers/Time/Money · Daily Routines · Week 3 Shopping & Food · Directions & Transport ·
Week 4 Work Basics. One unit per theme; traps block = Khmer L1 interference for that theme.
Source-lesson coverage map: `docs/curriculum-map.md` (from the 90-lesson beginner workbook PDF).

## Local preview
```
cd C:/HermesOS/Workspace/learning/english-for-khmer && python -m http.server 8791
# → http://127.0.0.1:8791/u1-greetings/
```

## Rebuild commands (from site root)
```
python u1-greetings/draw.py        # redraw SVGs
python tools/gen_audio.py <slug>   # fill missing audio (keeps existing)
python tools/render_unit.py <slug> # regenerate <slug>/index.html from unit.json
python tools/build_stations.py && python tools/build_feed.py && python tools/build_images.py
```
