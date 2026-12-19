# U2 Research — Numbers, Time & Money (`u2-numbers`) · COO-GATED

**Status: GATED.** Produced by Antigravity (gemini-4-carbon-high, Orca session `a11fecb2-f06b-42aa-bb7a-4a8854a5ec7a`, 2026-12-19), then independently verified item-by-item by COO against dictionaries (Headley/Wiktionary/khmercorpus), reference grammars and phonology sources (Huffman 1970; Bounchan & Moore 2010 full text; Kirby 2014; Wikipedia Khmer script/phonology), NBC/VOA reporting, and the actual `l0-foundations/unit.json` + `u1-greetings/unit.json`. Accepted findings only below. Rejected / UNVERIFIED items are isolated at the end — **do not build on them.**
The ungated draft was overwritten in place by this gated version (no editor history survived); every claim it contained is either accepted above or itemized in the REJECTED/UNVERIFIED table at the end, and the full triage thread lives on kanban card `t_b7619cb1`.

Tuple format: `claim | source | confidence (as gated) | apply-to`.

---

## R1 · Khmer→English error catalog (ranked by severity for this unit)

> Ranking basis (gated): verified L1 structural absence + transactional severity in Cambodian market/transport encounters. No published Pre-A1/A1 spoken-corpus percentage table exists — ranks are ordered judgment, not corpus frequencies.

**E1 — Word-final coda deletion in numerals/currency (`six`→"sick", `five`→"fie", `twelve`, plural `-s` on `dollars/kilos/minutes`).** Khmer codas: stops are unreleased `[p̚ t̚ k̚]`; final -ស surfaces as [h], never [s]; voiced fricative codas (/v, ð, z/) do not exist in Khmer. Bounchan & Moore (2010, LEiA 1(1):112–123) explicitly: learners drop final /t,d/ and need final-consonant practice; they list Θ/ð substitution and recommend final-position pronunciation activities. Gated wording: delete the overstatement "bans ALL fricative codas" — [h] is a permitted coda; the pedagogical point stands. | Huffman 1970; Bounchan & Moore 2010 (verified full text); Wikipedia *Khmer script* ("ស when final is pronounced /h/"); Ebihara et al. 1999 transliteration note ("word-final s … pronounced [h]") | **H** | traps, pron

**E1b — Nasal coda in `ten`/`-teen`: weaker contrast than E1.** Single alveolar /-n/ IS a permitted Khmer coda (ន), so total deletion of /-n/ is less expected than fricative/cluster loss; the risk is reduction to nasalized vowel in fast speech, collapsing `thirteen`→`thirty`. Isolated deletion rate: UNVERIFIED (no corpus). | Huffman 1970; Wayland & Jongman 2003 (J. Phonetics 31:181–201, real); B&M 2010 | **M** | traps, pron

**E2 — `thirteen`/`thirty` and `fourteen`/`forty` merger.** Multi-cue analysis accepted in full:
- Khmer lacks contrastive word-level stress (B&M 2010 verified verbatim: "Khmer does not have stress within individual words").
- Root vowels of `fourteen`/`forty` are phonemically identical /fɔːr-/ — the whole contrast lives in syllable 2. (Standard; Wells 2008, CELCE-MURCIA et al. 2010.)
- GenAm detail: `-teen` = aspirated [tʰ] + long [iː] + nasal [n]; `thirty/forty` `-ty` = flap [ɾ] + short [i], no [n]; `fifty/sixty` keep unaspirated [t] after /f, s/. Verified against standard GenAm descriptions.
- Rhythm Rule: attributive `"THIR-teen DOL-lars"` retracts stress → stress alone is NOT a reliable cue; learners must anchor `[tʰiːn]` vs `[ɾi/ti]` + coda [n]. (Documented in Gilbert *Clear Speech* / Celce-Murcia line.)
| B&M 2010; Haiman 2011; Celce-Murcia/Brinton/Goodwin 2010; Gilbert 2012; Wells 2008 | **H** (the "2.3×–2.85× error rate" figure: REJECTED, see end) | traps, pron, vocab

**E3 — `How much` vs `How many` + uncountable `money`.** Khmer uses one invariant interrogative ប៉ុន្មាន for both count and mass (verified: លុយប៉ុន្មាន? / ប៉ុន្មានគីឡូ?), and one quantifier ច្រើន for much/many, with no obligatory plural marking (B&M 2010 verified verbatim incl. "*Give me some waters" class errors and the "*small small money" transfer). Predicted outputs: *How many money, *much people, *two moneys. | Haiman 2011 ch.5; B&M 2010; Swan 2016 PRELU §163/§346 | **H** | traps, vocab, dialogs

**E4 — Dual-currency reality + `ម៉ឺន` (10,000) base-mismatch.** Accepted:
- NBC May 2020 phase-out of $1/$2/$5 notes from bank circulation — verified verbatim (VOA Khmer 2020-06-01; Phnom Penh Post 2020-06-25; The Diplomat 2020-12). Consequence for U2: sub-$ amounts are riel/KHQR territory; "worn small bills scarce" is directionally supported (PP Post: $1/$5 notes "old and worn, often creating disputes about acceptance").
- Street benchmark ≈4,000–4,100៛/$ — consistent with The Diplomat ("normally trades around 4,000"); treat as approximate.
- Khmer lexicalizes 10⁴ as ម៉ឺន (verified: Wikipedia *Khmer numerals* decimal/biquinary structure; មួយម៉ឺន = 10,000) → 10× translation slip risk (*one thousand for មួយម៉ឺន); English counts 10³-multiples; `thousand` invariant after numerals (*ten thousands ✗ — Swan §385).
- Subjectless Khmer price clauses (ពីរដុល្លារ។) → dummy-*It* omission (*Is two dollars). B&M's documented copula-drop supports the mechanism.
| VOA 2020; PP Post 2020; Diplomat 2020; Odajima/Aiba/Khou 2017 (JICA, real); Haiman 2011; Swan 2016 §385 | **H** | traps, vocab, dialogs

**E5 — Time-preposition collapse (`at/on/in` vs Khmer នៅ/Ø).** Khmer juxtaposes time nouns with no preposition (ជួបគ្នាថ្ងៃចន្ទ "meet Monday") or uses general នៅ across clock/day/part-of-day; English splits at+clock / on+day / in+part-of-day, Ø before today/tomorrow. B&M 2010 verified: preposition-transfer errors documented class ("*stay on bed", "*married with"); they flag prepositions as a persistent struggle. Predicted: *I start work 8 o'clock, *in Monday, *on the morning. | Huffman 1970; Ehrman & Sos 1972 (FSI, real); B&M 2010; Swan 2016 §80 | **H** (the ">80% interlingual transfer" statistic: REJECTED — unsourced) | traps, vocab, dialogs

**E6 — Khmer day-cycle vs binary a.m./p.m. + `past/to` mirror order.** Accepted with COO verification:
- Period system verified against Basic Khmer (MSU OpenBooks §4.3), LingQ Khmer grammar, Koilingua: ព្រឹក morning · រសៀល afternoon · ថ្ងៃត្រង់ noon · ល្ងាច evening/dusk · យប់ night; boundaries approximate and boundary-crossing (1 a.m. = ម៉ោង ១ យប់ "night"; 5 p.m. = ល្ងាច but English "afternoon") — real interference source for scheduling.
- Pre-dawn marker ទៀបភ្លឺ/ភ្លឺ accepted at **M** (Huffman-sourced via Antigravity; COO could not independently re-verify the entry, though it is standard).
- Minutes: Khmer = Hour+Minute (ម៉ោង ៣ និង ១៥ នាទី), half = កន្លះ, "to" = ខ្វះ "lacking" (ម៉ោង ៤ ខ្វះ ១០ = 3:50) — verified verbatim vs LingQ. English analog `ten to four` inverts → word-order reversal risk (*four to ten). Digital order (three fifty) maps 1:1 onto Khmer.
- **`ទើប…នោះ` is NOT an a.m./p.m. marker** — Antigravity correctly self-flagged this brief premise as UNVERIFIED; dictionaries give ទើប = "just/only recently". Do not teach it in U2 time content.
| Huffman 1970; Smyth 2013 *Colloquial Cambodian* (2nd ed., real); Headley et al. 1997 s.v. ទើប/ខ្វះ; LingQ + MSU Basic Khmer (COO-verified online) | **H** (ទៀបភ្លឺ detail M) | traps, dialogs, sequence

**E7 — `three` /θr/ cluster.** Accepted: Khmer lacks /θ/ (B&M verbatim: Θ absent; learners substitute); PP colloquial Cr- *r*-loss verified verbatim vs Kirby 2014 (J. Phonetics 43:69–85 — /r/ lost in onset, replaced by aspiration/breathy voice/low or falling-rising F0). Transfer path /θr/→[tr]/[tʰr]/[sr], plus L1 habit risking r-drop in `three`. | B&M 2010; Kirby 2014 (verified); Sim & Hum 2021 (CJER — plausible, not independently retrieved; supporting only) | **H** | pron, traps

**E8 — `seven`/`five` /v/ substitution.** Khmer វ is a frictionless approximant [ʋ~w] (independent sources confirm "Khmer v pronounced like English xv"-style approximant description), not turbulent [v]; intervocalic substitution → "sewen"/"seben"; coda /v/ dropped ("fie"). B&M list /ð/-type gaps and recommend the missing-sound drill set. | Huffman 1970; B&M 2010; Kirby 2014; Seom 2021 (CJER — supporting only, not retrieved) | **H** | pron, vocab

**E9 — `hundred`: coda + cluster + determiner.** Voiced stop codas neutralize ([d]→[t̚]/Ø), /ndr/ reduction; English needs `one/a hundred` and bans `*five hundreds` (Swan §385). The colloquial ម៉ារយ reduction detail: UNVERIFIED (see end) — the pedagogy does not depend on it. | Huffman 1970; Haiman 2011; B&M 2010; Swan 2016 §385 | **H** (ម៉ារយ aside excluded) | pron, traps, vocab

**E10 — WH-in-situ + copula/aux drop in price/time/phone questions.** Khmer keeps declarative order with clause-final ប៉ុន្មាន/អ្វី and no copula (នេះថ្លៃប៉ុន្មាន?; ឥឡូវម៉ោងប៉ុន្មាន?) → *This how much?, *Your phone number what?. B&M verified verbatim: auxiliary/copula drop in questions ("*What that?", "*How you use this word?") and question-word-order errors. | Haiman 2011 ch.9; B&M 2010 | **H** | traps, dialogs

---

## R2 · Vocabulary (24 items, 4 groups) — gated table

Gating notes: all Khmer glosses checked against Wiktionary/khmercorpus/Headley-line sources or verified corpora; orthography is standard (ទូរសព្ទ, ថ្ងៃចន្ទ, បង់ប្រាក់ ✓). Pruning rationale accepted directionally: teaching all co-hyponyms at once (28 number stems + 7 days + 12 months) triggers semantic clustering interference — Tinkham 1993/1997 and Nation 2000 are real and say this; the specific "30–50%" figure is dropped (see end).

| # | Group | English | Gloss · collocation | Spiral link (verified against unit.json) |
|---|-------|---------|---------------------|------------------------------------------|
| 1 | Numbers & Phone | number | n. លេខ · my phone number | L0 has phone/spell content ✓ |
| 2 | Numbers & Phone | zero | num. សូន្យ (phone digits also read `oh`) | Cambodian mobile prefix anchor |
| 3 | Numbers & Phone | thirteen | num. ដប់បី · thirteen dollars | recycles L0 /θ/ + /iː/ + coda rule ✓ |
| 4 | Numbers & Phone | thirty | num. សាមសិប · thirty minutes | minimal pair w/ #3 |
| 5 | Numbers & Phone | hundred | num. រយ (no -s after number) · five hundred riel | coda /d/ + invariant multiplier |
| 6 | Numbers & Phone | thousand | num. ពាន់ (១ ម៉ឺន = ten thousand) · ten thousand riel | bridges ម៉ឺន gap |
| 7 | Clock & Time | time | n. ម៉ោង / ពេលវេលា · What time is it? | recycles U1 question frames ✓ |
| 8 | Clock & Time | o'clock | adv. គត់ (exact hour only) · at eight o'clock | COO-verified: Wiktionary ម៉ោងប្រាំបួនគត់ "9 o'clock sharp" ✓ |
| 9 | Clock & Time | minute | n. នាទី (plural -s) · ten minutes | recycles L0 plural rule ✓ |
| 10 | Clock & Time | morning | n. ពេលព្រឹក · at eight in the morning | U1 "Good morning" ✓ (6 hits) |
| 11 | Clock & Time | today | adv./n. ថ្ងៃនេះ (no on/at before it) · open today | U1 `today` ✓ (2 hits) |
| 12 | Clock & Time | Monday | n. ថ្ងៃចន្ទ · on Monday morning | light calendar + `on` anchor |
| 13 | Money verbs | how much | ថ្លៃប៉ុន្មាន / ប៉ុន្មាន (money, uncountables) · How much is this? | recycles L0 `this` ✓ + U1 `is` ✓ |
| 14 | Money verbs | how many | ប៉ុន្មាន (countable plurals) · How many kilos? | count/mass contrast |
| 15 | Money verbs | buy | v. ទិញ · buy fruit at the market | SVO rule ✓ |
| 16 | Money verbs | pay | v. បង់ប្រាក់ · pay by QR / pay in cash | PP 2026 payment verb ✓ |
| 17 | Money verbs | cost | v. មានតម្លៃ / ថ្លៃ · How much does it cost? | prepares `does` chunk |
| 18 | Money verbs | expensive | adj. ថ្លៃ · too expensive | BE+adj ✓ (note: ថ្លៃ = both "price" and "expensive" — good teaching hook) |
| 19 | Currency nouns | money | n. លុយ / ប្រាក់ (uncountable, no -s) · much money | uncountable trap |
| 20 | Currency nouns | dollar | n. ដុល្លារ (dollars plural) · two dollars fifty ($2.50) | plural -s ✓ |
| 21 | Currency nouns | riel | n. រៀល · four thousand riel | M-confidence usage note: plain `riel` after numerals is the common English pattern; teach as fixed chunk, not a hard rule |
| 22 | Currency nouns | cash | n. សាច់ប្រាក់ (uncountable) · pay in cash | recycles L0 `sh` ✓ |
| 23 | Currency nouns | change | n. លុយអាប់ · Here is your change | COO-verified Wiktionary "change (money back after a transaction)" ✓; recycles L0 `ch` ✓ |
| 24 | Currency nouns | kilo | n. គីឡូ (kilos plural) · two kilos, please | U1 `please` ✓ |

**Excluded from U2 (accepted):** penny/nickel/dime/quarter/cent/pound/pence, cheque/checkbook, fortnight, British quarter past/to as productive pattern, temperate-season words — mismatched to Cambodian cash/KHQR reality and Pre-A1 utility.

**Spiral-review Q&As (≥2 required) — corrected citations:**
1. Name+spelling+phone: "What is your name, and how do you spell it?" → "My name is Ratha — R-A-T-H-A. My phone number is 012 345 678." (recycles L0 spelling cards + U1 `My name is` ✓)
2. Work+start time: "What do you do, and what time do you start?" → "I work at a cafe in BKK1. I start at seven-thirty." — **COO correction:** U1 qa[2].items[1] is actually *"What do you do?"* (answer "I work at a cafe in BKK1"), not "Where do you work?"; also spirals U1 Trap 4 `I work` vs `*I am work` ✓. Builder: use "What do you do" to match U1 verbatim, or teach "Where do you work?" as new-in-U2 explicitly.

---

## R3 · Dialogue scenarios (Phnom Penh 2026) — accepted with notes

**Register model (accepted, H):** spoken address = kinship/solidarity terms (បង/ពូ/មីង/អូន) or neutral អ្នក among adult peers/strangers; polite លោក / អ្នកស្រី at offices/banks; compound លោកអ្នក = written/public/formal-collective only (signage, receipts, broadcasts), never 1-on-1 street speech. English encodes the politeness via *Excuse me / please / Can I…?* — and kinship calques (*Excuse me, uncle*) must be prohibited. Consistent with Haiman 2011 ch.7, Ehrman & Sos 1972, B&M 2010 (Mr.+first-name transfer documented), and this project's earlier gated register work.

**Four scenarios accepted:**
1. **Street tuk-tuk fare + mixed-currency change** (Central Market `ផ្សារធំថ្មី` — correct proper name ✓, not ផ្សារកណ្ដាល): quote $3 → settle 10,000៛ ($2.50) → `$5` bill → 10,000៛ change; models `មួយម៉ឺន = ten thousand` and `Here is your change`. Register: friendly អ្នក/ពូ.
2. **BKK1 café bill**: $3.50 ≈ 14,000–14,350៛ on slip; "three dollars fifty — or fourteen thousand riel"; `Cash or QR?`; KHQR/ABA payment; លោកអ្នក only on printed receipt text ✓ (consistent with register finding). Drills fourteen vs forty.
3. **Wet-market kilo exchange**: mangoes 6,000៛/kilo, bundle pricing (2 kilos for 10,000៛); drills `six` coda + How much vs How many kilos; register មីង friendly. Opens with ជម្រាបសួរ (formal greeting — matches the renamed U1 formal-greeting decision from t_5435080d ✓).
4. **HR onboarding**: phone number digit-chunks (012 345 678 — valid Cambodian 9-digit format ✓), start time `at eight o'clock on Monday morning`, salary $350/month payday the 30th. Register polite លោក/អ្នកស្រី. ⚠️ Builder note: this introduces ordinal *thirtieth* — either teach it as a fixed chunk or rephrase ("at the end of the month"); U2 does not otherwise cover ordinals.

**Pricing figures** (tuk-tuk $2–4 / PassApp 6,000–12,000៛ / café $1.75–3.50): plausible street-level estimates consistent with the dollarization sources; no exact published source → treat as **M-confidence scenario scaffolding**, adjust freely for realism.

---

## R4 · Pronunciation matrix — accepted (6 targets)

All six targets verified against B&M 2010 (missing-sound list, final-consonant recommendation), Kirby 2014 (PP r-loss), Wikipedia/Ebihara (final -ស = [h]; វ approximant; unreleased stop codas), standard GenAm descriptions:

1. `-teen` vs `-ty`: three cues on syllable 2 — `[tʰ]+[iː]+hum [n]` vs punch-syllable-1 + tiny `-dee/-tee`, no `-n`; **flag**: stress-only teaching fails under `"THIR-teen DOL-lars"` retraction. Safe Khmer anchor: `ថ` [tʰ] + `អ៊ី` + final `ន` if fully closed.
2. `/θr/` onset (`three` vs `tree/tea/free`): tongue-tip-between-teeth airflow → bunched [ɹʷ]. **Flagged crutches**: ថ/ត/ស substitutions; and ត្រ-/ទ្រ- is doubly unsafe (stop closure + PP r-loss per Kirby).
3. `six` coda /ks/: two end sounds k+hiss. Safe anchor: onset ស- [s]. **Flagged crutch**: Khmer final -ស = [h], never [s] — verified verbatim.
4. Voiced /v/ (`seven`, `five`): top-teeth-on-lip buzz; don't release early (*fie), don't stop it up (*seben/fine). **Flagged crutches**: វ [ʋ~w] (no friction) and ប [ɓ].
5. Final /n/ in `ten`/teens: tongue-tip full closure on ridge; safe anchor Khmer -ន provided closure is completed, not nasalized reduction.
6. `hundred` coda + `dollars` plural [z]: keep voice buzzing through n-d-r, voiced final -d (not [t̚]); add bee-buzz [z] on plurals — Khmer has no /z/ coda.

**Meta-finding accepted (H):** perceptual high-variability training before production on functional-load pairs (thirteen/thirty, six/sick, three/tree, five/fine) — Munro & Derwing 2006, Thomson 2018, Flege & Bohn 2021 all real. **Khmer-script phonetic transcription of English fossilizes errors** (can't mark stress, forces [h] codas, triggers r-loss, lacks /θ v/) — keep pronunciation cues physical/English, not Khmer respellings.

---

## R5 · Sequencing: numbers-first — ACCEPTED

Verdict upheld: **numbers → phone digits → teens/tens → digital clock + light days (at/on) → dual-currency money/market quantities.**
- Numbers are the lexical prerequisite of every time/price/date utterance; teaching time first stacks novel syntax (dummy *It's*, at/on/in, a.m./p.m.) on top of unretrieved number forms. | Nation 2013; CEFR CV 2020 Pre-A1 can-dos (section names accepted; exact page cites = UNVERIFIED-M)
- Cognitive-load/WM argument accepted: automatize numerals as chunks before adding clock + currency-conversion element interactivity. | Sweller 2011 (real); Barrouillet et al. 2004 JEP:General 133:83–100 (real)
- Processability accepted: isolated numerals/phone digits = Stage-1 chunks slotting into U1's `My [X] is [Y]` frame; quantified plurals = Stage-2 marking; `It's three-thirty` + adjunct selection = higher assembly; analog `ten to four` inversion deferred past A1 in favor of digital order. | Pienemann 1998/2005 (real)
- Bridge accepted: phone numbers extend U1 identity schema; money/market close hands off to U3 food/market week per docs/curriculum-map.md ✓.
- Minor demotion: Brysbaert/Fias/Noël 1998 is a numerical-Stroop paper, not L2 transcoding — supporting only.

---

## Top-10 build levers (gated)

1. Multi-cue `-teen` vs `-ty` ([tʰiːn]+n vs [ɾi/ti]) — never teach stress alone. *(Cards 3,6; Trap)*
2. Final-consonant + plural -s/-z retention: six≠sick, five≠fie, audible dollars/kilos/minutes. *(Cards 1,6,8)*
3. `ម៉ឺន`→`ten thousand` conversion anchor (10,000៛ ≈ $2.50; invariant `thousand riel`). *(Card 7)*
4. `How much` vs `How many` split against invariant ប៉ុន្មាន/ច្រើន from day one. *(Cards 6,8)*
5. Digital-first clock (`It's three-thirty`) + mandatory dummy `It's`; defer analog past/to. *(Card 4)*
6. Khmer period-cycle → a.m./p.m. boundary map incl. crossings (1 a.m.=យប់; 5 p.m.=ល្ងាច/"afternoon"). *(Card 5)*
7. at/on/Ø preposition rule vs នៅ/Ø. *(Card 5)*
8. Authentic payment pragmatics: "two dollars fifty", "Cash or QR?", USD-bill→riel change. *(Cards 6–8)*
9. Ban Khmer-script respellings; physical mouth cues instead (-ស=[h], វ≈w, PP r-loss). *(Card 1; Pron)*
10. J+7 spiral: spell-R-A-T-H-A + phone; `What do you do` (corrected) + start time; `See you on Monday`. *(Cards 2,5; Real Q&A)*

---

## Proposed 8-card outline for `u2-numbers` (gated — approved as-is with the two notes below)

Sections: `nums` · `teens` · `time` · `money`, matching U1's 8-card schema.
1. **Card 1 (`nums`) Numbers 1–10 + tricky codas** — count 1–10 with /θr/ in *three*, /v/ in *five/seven*, full /ks/ in *six*.
2. **Card 2 (`nums`) Cambodian phone numbers, zero/oh** — give a 9-digit number in 3-chunks; spirals U1 `What's your…?`.
3. **Card 3 (`teens`) 13 vs 30 up to 100** — long nasal `-teen` [tʰiːn] vs short `-ty`; invariant `one hundred`.
4. **Card 4 (`time`) Asking/telling digital time** — dummy `It's` + Hour+Minute order (*"It's three-thirty."*).
5. **Card 5 (`time`) Schedules with at/on/morning** — *"See you at eight o'clock on Monday morning."*; spirals U1 `See you…`.
6. **Card 6 (`money`) USD prices, How much is…?** — fractional totals + plural dollars (*"It's two dollars fifty."*).
7. **Card 7 (`money`) Riel thousands, ម៉ឺន-bridge, QR/cash** — *"Ten thousand riel, please. You can pay by QR or cash."*
8. **Card 8 (`money`) Market quantities + change** — *"How many kilos? — Two kilos, please. Here is your change."*; bridges U3.

Builder notes: (a) Card 5 must carry the at/on/Ø rule explicitly; (b) if Scenario 4's payday line is used anywhere, handle *thirtieth* as fixed chunk or rephrase.

---

## REJECTED / UNVERIFIED — do NOT rely on these

| Item | Verdict | Reason |
|------|---------|--------|
| "2.3×–2.85× price/quantity errors" for 13/30 confusion (appeared twice) | **REJECTED** | No source; fabricated-looking precision. Severity is real; the multiplier is not. |
| ">80% interlingual transfer in prepositional collocations" (Rank 5) | **REJECTED** | Statistic carried no citation; COO found none. Class of error itself verified via B&M. |
| "semantic interference slows acquisition by 30–50%" | **REJECTED (numbers only)** | Tinkham/Nation effect is real and accepted directionally; the percentage range not verifiable in the cited papers as summarized. |
| `ទើប…នោះ` as a.m./p.m. cycle marker (brief's own hypothesis) | **REJECTED** | Dictionaries: ទើប = "just/only". Antigravity self-flagged; COO concurs. Not taught in U2. |
| "Khmer bans ALL fricative/voiced codas incl. /s/" | **SOFTENED** | Final -ស → [h] is a permitted coda (Wikipedia/Ebihara verified). Pedagogical point (no English-style final /s, /v/, /z/) stands. |
| "CCCVC max syllable" as justification | **DROPPED** | Oversimplified sesquisyllable description; not load-bearing for any U2 item. |
| Colloquial ម៉ារយ < មួយរយ reduction detail (Rank 9) | **UNVERIFIED** | Plausible; no dictionary entry retrieved. `one/a hundred` requirement stands on Swan §385 alone. |
| Sim & Hum 2021 and Seom 2021 (CJER articles) | **UNVERIFIED (supporting only)** | CJER is a real journal; exact articles not independently retrieved. Every claim they support is also covered by B&M/Huffman/Kirby, which were verified. |
| CEFR Companion Volume exact page numbers (pp. 80–84 etc.) | **UNVERIFIED-M** | Section names/plausible; pages not checked against the print CV. Cite sections, not pages. |
| Brysbaert/Fias/Noël 1998 as L2 transcoding evidence | **DEMOTED** | Real paper (Cognition 66:51–76) but numerical-Stroop, not L2 number transcoding. Supporting only. |
| PassApp/tuk-tuk/café price bands | **M-confidence scaffolding** | Plausible street estimates consistent with dollarization literature; no exact published source. Adjust freely. |
| Spiral citation "U1 qa[2].items[1] = Where do you work?" | **CORRECTED** | Actual U1 item is *"What do you do?"* — verified against unit.json. Fixed in R2 above. |
