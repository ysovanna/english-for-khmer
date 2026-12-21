# MISSION — Part 1B frontier deep-research (U5 Directions & Transport + U6 Work Basics)

You are a frontier research instrument for the English-for-Khmer studybook (adult Cambodian learners, native Khmer L1, CEFR A1→A2 after four shipped units). Your job: answer EVERY research question in **docs/part1b-research-brief.md** — read that file fully first; it is the spec. It covers two units:

- **U5 Directions & Transport** (lessons 30 Transportation · 37 On the street · 11 Places · 40 More places · 60 At the airport · 67 On an airplane · 68 At a hotel; grammar payload: past -ed) — questions R1-U5, R1-U5b, R2-U5, R3-U5, R4-U5, R5-U5.
- **U6 Work Basics** (lessons 55 In the office · 88 My job · 85 Computers · 80 Stationery · 76 At the bank · 83 At the post office; grammar payload: will/going to + service-counter politeness) — questions R1-U6, R2-U6, R3-U6, R4-U6, R5-U6.

## Hard rules

1. **READ-ONLY except ONE output file.** Write your complete research to `docs/part1b-agy-raw.md` (single file; two clearly delimited parts: `PART U5` then `PART U6`). Modify no other file. Execute NO git commands. Do not touch unit.json, index.html, or anything else.
2. **Cite every claim** with a real source you actually consulted (author/year + venue, or dictionary s.v., or repo path). Mark anything you could not verify as `UNVERIFIED` — do NOT pad, do NOT invent statistics, error-rate percentages, market shares, or corpus figures. If no published Cambodian A1/A2 interlanguage data exists for a class, say so and reason structurally instead.
3. **You are invited to REJECT false premises in the brief itself** — verify claims against the live repo files before building on them. The COO will gate your output item-by-item; corrections you make to the brief's premises are valued (the U4 round rewarded exactly that).
4. **Register model (gated, unchanged):** one friendly peer/adult lane (`អ្នក` in Khmer lines); kinship vocatives BANNED in English lines; instructions in Khmer, study target English.
5. **Vocab pruning rule:** 22–24 high-frequency situational heads per unit, NO large co-hyponym sets (no airport-equipment dumps, no stationery dumps). Frequency-filter for Phnom Penh adult reality: tuk-tuk/Grab, domestic flights (Phnom Penh→Siem Reap), KHQR/ABA banking, Telegram workplace messaging. ≥2 spiral hooks per unit into U2 (numbers/money/time) and U3/U4 (politeness/routines).

## COO corrections & live-file facts you must incorporate (verified this round against the repo)

- **Jobs inventory — the brief's R2-U6 premise is WRONG.** It says "jobs extension WITHOUT overlap vs U1's 7 + U4's 5 heads". Live reality per unit.json files: U1 teaches NO job vocab heads at all (curriculum-map: "family 4, jobs 7, feelings 17 moved to U4 — U1 stays greetings-only"); `teacher` appears only inside a U1 trap Q&A ("Can I say 'I am teacher'…?") and `office worker` only in a why-note. U4's live vocab heads include exactly three job words: `office worker`, `driver`, `nurse` (plus `cook` as an action verb, not a job head). So the true live jobs inventory ≈ 3–4 items. Verify this yourself against u1-greetings/unit.json + u4-routines/unit.json, report what you find, and propose U6 job extension heads that overlap NONE of: teacher, office worker, driver, nurse (and avoid cook-as-job unless justified).
- **U3 REJECTED `*I'd like` as productive output** — phonological collapse with `*I like` for this L1 (contracted /daɪt/ → /laɪk/ confusion). Do NOT re-introduce `I'd like` anywhere in U6 recommendations. The brief asks you to gate explicitly: does that verdict extend, or does the full form `Could I …?` survive as the polite ladder rung above U3's `Can I have … please?`? Research what evidence exists (production studies of modal politeness markers at A1/A2, phonological similarity effects for Khmer L1) and give a verdict with confidence level.
- **Past -ed barrier:** this L1 weakens codas to [h] and has no final clusters — the SAME audibility barrier that U4's 3sg -s faced. The accepted U4 kit was: snake hiss /s/, bee buzz /z/, extra-clap /ɪz/ + liaison bridges (teach -s before vowel-initial chunks so it resyllabifies). R1-U5b/R4-U5 ask what physical cue works for past-tense /t/ (and /d/, /ɪd/), and whether irregular past sits BEFORE or AFTER regular -ed in acquisition (Processability Theory + frequency evidence, e.g. Tinkham's acquisition-order work, Nation 2000 frequency lists). Do not assume the U4 kit transfers — research it.
- **110 prior vocab heads are LIVE** (L0 16 / U1 22 / U2 24 / U3 24 / U4 24). Your proposed U5 and U6 head lists must have ZERO exact-head overlaps AND zero word-token overlaps with these, and with each other where the brief requires disjointness. Check programmatically against the unit.json files (vocab[].items[].ko) — do not trust memory:
  - L0: letter, vowel, consonant, sound, spell, word, think, this, ship, sheep, very, water, again, slowly, repeat, mean
  - U1: hello, hi, good morning, good afternoon, goodbye, see you later, name, I, you, my, friend, coworker, I am, she is, you are, from, yes, thank you, sorry, please, you're welcome, nice to meet you
  - U2: number, zero, thirteen, thirty, hundred, thousand, time, o'clock, minute, morning, today, Monday, how much, how many, buy, pay, cost, expensive, money, dollar, riel, cash, change, kilo
  - U3: iced coffee, tea, milk, sugar, ice, ice cream, rice, noodles, soup, bread, fish, salad, mango, eat, drink, like, some, bottle, to go, fresh, ripe, spicy, sweet, delicious
  - U4: wake up, breakfast, come home, cook, clean, wash, always, usually, family, mother, father, wife, husband, sister, brother, work, finish, office worker, driver, nurse, tired, busy, happy, sick

## Repo orientation (read-only)

- `docs/part1b-research-brief.md` — THE SPEC (your mission statement).
- `docs/curriculum-map.md` — gated scope; U5/U6 lesson lists + pruning rule.
- `docs/u2-research.md`, `docs/u3-research.md`, `docs/u4-research.md` — COO-gated precedent reports. Their ACCEPTED findings are settled — build on them, do not re-litigate. Their quarantine sections tell you what NOT to rely on (e.g. U4's rejected TTS-prosody claim, EVP per-item bands).
- `l0-foundations/`, `u1-greetings/`, `u2-numbers/`, `u3-food/`, `u4-routines/` — live units; each `unit.json` holds sections/cards/qa/vocab (vocab heads = `vocab[].items[].ko`).

## Output format for docs/part1b-agy-raw.md

Mirror the gated-report structure of docs/u4-research.md so COO gating is mechanical:

- Per finding, a tuple line or bolded paragraph: `claim | source(s) | confidence H/M/L (as you judge it) | apply-to (traps|vocab|dialogs|pron|sequence)`.
- PART U5: sections R1-U5 (ranked error catalog), R1-U5b (past -ed teaching order + irregular set), R2-U5 (24-head vocab table with Khmer glosses, groups, spiral hooks — check disjointness against the 110 heads above AND live files), R3-U5 (dialogue scenarios, Phnom Penh 2026), R4-U5 (pronunciation targets, physical cues only, zero Khmer respellings), R5-U5 (sequencing + card placement of spirals).
- PART U6: sections R1-U6 … R5-U6 as per brief.
- Each part ends with: **top-10 build levers** + **proposed 8-card outline** (sections with Khmer names + one line per card, following the u4-research.md outline style).
- End of EACH part: a `REJECTED / UNVERIFIED` quarantine table — every claim you could not verify, every premise you rejected, with one-line reasons. Zero invented statistics anywhere; quantitative gaps stay marked UNVERIFIED.

Khmer dictionary work: Headley (1997 Khmer-English/English-Khmer) and Bounchan & Moore 2010 (Khmer Learner English teacher's guide, LEiA) are the priority references; Wiktionary s.v. acceptable for single-word glosses with the entry quoted. CEFR Companion Volume (2020) scales cited BY NAME only — no page numbers anywhere.

Begin by reading docs/part1b-research-brief.md and the four live unit.json vocab sections, then work through every R question.