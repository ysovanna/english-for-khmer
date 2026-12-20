# U3 Research — Cafe, Market & Food (`u3-food`) · COO-GATED

**Status: GATED.** Produced by Antigravity (gemini-4-carbon-high, Orca structured session `55fa0615-9659-450f-a4de-151f6d383dc7`, 2026-12-20), then independently verified item-by-item by COO against: Bounchan & Moore 2010 full text (retrieved verbatim), Headley 1997 entries via SEALC Mon-Khmer DB (`គ្រឿង` C:2334, `ហឹរ` C:15489, `ក្តៅ` C:1063), km.wiktionary/Headley-line entry for `បាយ`, Wiktionary/khmercorpus (`ទុំ`, `ឆ្ងាញ់`, `សាឡាត់`, `ស៊ុប`), Wikipedia *Num banhchok*, MSU Intermediate Khmer Ch.5 (bill script), restaurant-phrase corpora (`គិតលុយ`), the gated register model (`docs/agy-report-raw.md`, t_5435080d/t_b7619cb1), and programmatic verification against `l0-foundations/unit.json`, `u1-greetings/unit.json`, `u2-numbers/unit.json`. Accepted findings only below; REJECTED/UNVERIFIED isolated at the end — **do not build on them.** Full triage thread: kanban card `t_4b8157d0`. Raw draft preserved outside repo (no editor history survives in-place overwrite).

**Every unit.json path cited by Antigravity was checked against the live files and is exact** (U1 `qa[2].items[0,1]`, U1 `cards[2]`, U2 `cards[5..7]`, U2 `qa[1].items[2]`, `qa[2].items[0,2]`, L0 `cards[7]`, `cards[10]`, `vocab[1].items[4–5]`) — no citation corrections required this round.

Tuple format: `claim | source | confidence (as gated) | apply-to`.

---

## R1 · Khmer→English Error Catalog for Food & Ordering (ranked)

> Ranking basis (gated): verified L1 structural divergence + transactional/pragmatic severity in café/stall/market encounters. **No published Cambodian Pre-A1/A1 spoken service-encounter corpus exists — zero percentages are quoted anywhere in this report; ranks are ordered judgment.**

**E1 — Count/mass & classifier transfer (`*an water`, `*one bread`, `*much foods`, `*some waters`, `*two breads`) — extends U2's `money` split into a 3-way consumable partition.** Khmer quantifies all consumables via `Noun + Numeral + Classifier` (`ទឹកមួយដប`, `នំប៉័ងពីរដើម`, `បាយមួយចាន`, `កាហ្វេមួយកែវ`) with no morphological plural and no a/an; dropping the classifier maps `មួយ` onto `a/an` before mass nouns. B&M 2010 documents the class verbatim (`*Give me some waters, please.` ex.5). U3 must partition food/drink into three operational buckets: (1) strict uncountables (`water, rice, bread, soup, fish-as-food, milk, sugar, ice, food` → `some` / container units `a bottle of water`, `a bowl of soup`, `two kilos of…`), (2) regular countables (`a mango / two mangoes`), (3) café portion-coerced drinks (`an iced coffee / two iced coffees`; substance `coffee` stays uncountable). | B&M 2010 (verified full text); Haiman 2011 Ch.5; Huffman 1970; Swan §PERU countability §§ | **H** | traps, vocab, dialogs

**E2 — Directness transfer (`*I want X`, `*Give me X`) from `ខ្ញុំចង់បាន… / យក… / សុំ…`; teach `Can I have [X], please?` as THE primary U3 production frame.** In Khmer service encounters these bare verbs are pragmatically adequate (deference carried by particles `ផង/ណា៎` + kinship vocatives); calqued without mitigation they surface as unmitigated Want-Statements/imperatives in English-request terms (CCSARP taxonomy — Blum-Kulka/House/Kasper 1989, real). **Gating note honored: B&M does NOT document this rudeness transfer** — correctly grounded in pragmatics literature, not misattributed. Pedagogical choice verified:
1. `Can I have [X], please?` = primary frame (slot-and-frame chunk, Pienemann Stage 1→2; works at counter, stall, table; extends to `Can I have the bill, please?`).
2. `I'd like…` NOT primary production: contracted `/aɪd laɪk/` requires final /d/ before lateral — B&M/Huffman verify Khmer learners drop/unrelease final stops → predicted collapse into `*I like iced coffee`, colliding with U3's own preference statement. (Collapse is a verified-mechanism prediction, not corpus-observed.) Teach receptively via `Would you like…?`.
3. Elliptical `[NP], please` secondary (`Less sugar, please`; already modeled by U2 Card 8 `Two kilos, please`). `I'll take…` optional/receptive only (post-price selection). | Blum-Kulka/House/Kasper 1989; Félix-Brasdefer 2015 (real, CUP); B&M 2010 (final-stop deletion, verified); Huffman 1970 | **H** | traps, dialogs, pron, sequence

**E3 — Mirror NP order (`*coffee ice`, `*rice fried`, `*mango ripe`).** Khmer NPs are head-initial: `Noun + Adj + Num + CLF + Dem` (`កាហ្វេទឹកកកពីរកែវនេះ`; `បាយឆា` = rice-fried; `ត្រីស្រស់` = fish-fresh). B&M 2010 verified verbatim: "Adjectives are used directly after nouns" (ex.34–35, `*The tree so tall`). Drill flipped order as a standing explain-tile. | B&M 2010 (verbatim); Haiman 2011 Ch.5; Huffman 1970 | **H** | traps, vocab, dialogs

**E4 — `Do you like…?` without do-support (`*You like coffee?`), verb-echo answers (`*Yes, I like`), generic vs specific NP (`*I like mango`).** (a) Khmer polar questions = SVO + final `ទេ/អត់`, no auxiliary fronting — B&M verify aux/copula drop verbatim (`*What that?`, `*Why she not come?`); extends L0 Card 11 (`move BE first or add Do`) and U1 `qa[0].items[4]` (both verified live). (b) Khmer confirms by echoing the main verb (`ចូលចិត្ត`) → `*Yes, I like`; English needs auxiliary echo `Yes, I do / No, I don't`. (c) Generic preference requires bare plural for countables (`I like mangoes` ✗ `*I like mango`, `*I like a mango`) and bare mass (`I like rice` ✗ `*I like the coffee`); article fluctuation in article-less L1s is documented (Ionin et al. 2004, supporting). | B&M 2010 (verbatim); Haiman 2011 Ch.9; Swan §150/§119 | **H** (verb-echo detail M-H) | traps, dialogs, sequence

**E5 — `some`/`any` polarity in offers & requests + `Would you like…?` vs `Do you like…?` conflation.** Khmer has no some/any alternation (offers: bare noun + particle — `ញ៉ាំតែទេ?`, `សុំទឹកផង`; `ខ្លះ` optional post-nominal per B&M's post-nominal-quantifier pattern). Over-applying "any = question" yields `*Would you like any tea?`, `*Can I have any water?`. English rule (standard, Swan): **some** in positive-expectation offers and requests; `no`/`any` in negatives/rejections (`no sugar`, `I don't want any sugar`); `any` in open availability checks (`Do you have any ripe mangoes?`). Answer-key contrast is a build requirement: offer → `Yes, please / No, thank you`; preference → `Yes, I do / No, I don't`. Related verified transfer: B&M document Khmer `បាទ/ចាស`-yes covering agreement ("responding yes when meaning no") — extra reason offers need drilled fixed responses. | Swan §161-class rule (standard); B&M 2010 (verbatim on yes-transfer and post-nominal quantifiers) | **H** | traps, vocab, dialogs

**E6 — `ហិរ` vs `ក្ដៅ` (`spicy` vs thermal `hot`), copula drop with taste adjectives, `too`(ពេក) vs `very`(ណាស់).**
1. Lexical asymmetry verified against Headley 1997 directly: `ហឹរ/ហិរ` = "to be hot, spicy, peppery, sharp, piquant (of food)" (C:15489); `ក្តៅ` = "hot/warm/burning/fiery" (C:1063); Headley's own English-entry *hot* maps **hot curry → ដែលហឹរ** vs **hot fire → ក្ដៅ**. Teach productive `spicy`; flag receptively that English also says `hot` = ហិរ.
2. Copula drop: B&M verbatim — Khmer "does not use … copula verbs to link nouns with adjectives" (`*The tree so tall`); Wiktionary classifies `ឆ្ងាញ់` as a verb ("to be tasty") and `ទុំ` likewise stative → predicted `*This mango sweet`, `*These mangoes ripe`. Extends U1 Trap 2 (`*I fine`).
3. `too` = `ពេក` (undesirable excess — recycles U2 `too expensive`) vs `very` = `ណាស់` (praise — recycles L0 `very good`): `*It's too delicious!` ✗ → `It's very delicious!`; `too spicy / too sweet` ✓. | Headley 1997 (verified via SEALC); B&M 2010 (verbatim); Wiktionary (`ឆ្ងាញ់`, `ទុំ`); Swan *too* vs *very* rule (standard) | **H** | traps, vocab, dialogs

---

## R2 · Vocabulary (24 items, 4 groups) — gated table

Gating: **disjointness claim programmatically verified** — all 24 heads absent from L0(16)/U1(22)/U2(24) vocab lists; all 15 claimed recycle anchors (`water, very, this, please, thank you, how much, how many, buy, pay, expensive, dollar, riel, cash, change, kilo`) confirmed present in prior units. All glosses dictionary-checked (✓ = verified this gate: Headley/Wiktionary/khmercorpus/direct sources). Pruning rationale (Tinkham 1993/1997; Nation 2000 — real) accepted directionally as in U2; no percentage quoted.

| # | Group | English | Khmer Gloss · Countability · Collocation | Hook |
|---|-------|---------|------------------------------------------|------|
| 1 | Café & Drinks (6) | `iced coffee` | n. កាហ្វេទឹកកក ✓ (portion: `an iced coffee`) · *an iced coffee, please* | mirror-NP trap E3 |
| 2 | Café & Drinks | `tea` | n. តែ ✓ (uncountable) | uncountable anchor |
| 3 | Café & Drinks | `milk` | n. ទឹកដោះគោ ✓ (uncountable) · *with milk* | /lk/ coda |
| 4 | Café & Drinks | `sugar` | n. ស្ករ ✓ (uncountable) · *less sugar / no sugar* | onset /ʃ/ (`sh`, not `s`) |
| 5 | Café & Drinks | `ice` | n. ទឹកកក ✓ (uncountable) · *less ice, please* | /s/ coda (ice ≠ eye) |
| 6 | Café & Drinks | `ice cream` | n. ការ៉េម ✓ (uncountable) | compound stress **ICE cream** |
| 7 | Staples (7) | `rice` | n. បាយ(ឆ្អិន)/អង្ករ(ឆៅ) ✓✓ (uncountable) · *fried rice បាយឆា* ✓ | /s/ coda; F2.2-1 split |
| 8 | Staples | `noodles` | n.pl. មី / គុយទាវ ✓ / នំបញ្ចុក ✓✓ · *a bowl of rice noodles* | voiced [z] plural coda |
| 9 | Staples | `soup` | n. ស៊ុប ✓ (from Fr. soupe) — gloss `សម្ល` as Khmer curry/stew in a note, NOT as `soup` (see REJECTED-2) · *hot noodle soup* | /suːp/ vs soap |
| 10 | Staples | `bread` | n. នំប៉័ង ✓ (uncountable; `*two breads` ✗) | voiced /d/ coda |
| 11 | Staples | `fish` | n. ត្រី ✓ (as food uncountable) · *fresh fish and rice* | /ʃ/ coda |
| 12 | Staples | `salad` | n. សាឡាត់ ✓ /saːˈlaːt/ < Fr. | /ˈsæləd/ contrast F4.2 |
| 13 | Staples | `mango` | n. ផ្លែស្វាយ ✓ (`mangoes`) · *two kilos of ripe mangoes* | spirals U2 Card 8 (c8-scale.svg literally shows 2 kg mangoes ✓) |
| 14 | Ordering & Likes (6) | `eat` | v. ញ៉ាំ / ហូប (polite: ពិសា) ✓✓ hierarchy verified · *eat breakfast* | no `am` before eat |
| 15 | Ordering & Likes | `drink` | v. ផឹក ✓ (common register, liquids only — see F2.2-5 corrected) · *drink iced coffee* | blocks `*eat coffee`; spirals L0 Card 8 `I drink water` ✓ |
| 16 | Ordering & Likes | `like` | v. ចូលចិត្ត ✓ · *Do you like spicy food?* | contrasts offer frame E5 |
| 17 | Ordering & Likes | `some` | det. (offers/requests; no single gloss — `ខ្លះ` is NOT a translation, see F2.2 note) · *Would you like some tea?* | polarity rule E5 |
| 18 | Ordering & Likes | `bottle` | n. ដប ✓ · *a bottle of water* | fixes `*an water`; L0 `water` example is already `a glass of water` ✓ — align |
| 19 | Ordering & Likes | `to go` | phrase ខ្ចប់យកទៅ ✓ (ខ្ចប់ = wrap) · *to go, please* | takeaway script |
| 20 | Tastes & Quality (5) | `fresh` | adj. ស្រស់ ✓ | /ʃ/ coda |
| 21 | Tastes & Quality | `ripe` | adj. ទុំ ✓✓ (Wiktionary + khmercorpus: ផ្លែឈើទុំ) · *ripe mangoes* | BE + adj (`Are they ripe?`) |
| 22 | Tastes & Quality | `spicy` | adj. ហិរ ✓✓ (Headley C:15489) · *too spicy* | disambiguates from thermal hot |
| 23 | Tastes & Quality | `sweet` | adj. ផ្អែម ✓ · *less sweet / very sweet* | café customization ផ្អែមតិច |
| 24 | Tastes & Quality | `delicious` | adj./v. ឆ្ងាញ់ ✓✓ (Wiktionary: verb "to be tasty") | pairs with `very`, never `*too`; copula drill |

**F2.2 — Khmer lexemes with NO clean English equivalent, gated handling:**
1. **`បាយ` / `អង្ករ` vs `rice`:** verified (km.wiktionary Headley-line entry + multiple sources): `បាយ` = cooked rice AND metonymic "a meal" (`ញ៉ាំបាយហើយឬនៅ?` = *Have you eaten yet?* — a greeting even when eating noodles); `អង្ករ` = milled raw grain; `ស្រូវ` = paddy. English `rice` covers បាយ+អង្ករ but NEVER means "a meal". **A1 handling:** gloss `rice` as `បាយ (ឆ្អិន) / អង្ករ (ឆៅ)`; teach `eat / eat breakfast` for generic `ញ៉ាំបាយ`; warn against calquing the greeting into English. | H
2. **`គ្រឿង`:** Headley verbatim (C:2334): "equipment, tool, implement; mechanism; component; thing; ingredient, supplies/parts; spice, seasoning" + classifier for machines. It does **NOT** mean "meal" — the brief's `បាយ = meal? គ្រឿង?` question resolves: yes for បាយ (metonymy), no for គ្រឿង. English loan *kroeung* = Khmer herb paste. **A1 handling:** don't teach spice lists; keep *kroeung* as cultural proper noun ("Khmer herb paste") if needed; customization runs through `spicy/sugar/milk`. | H
3. **`សម្ល` vs `ស៊ុប`:** `សម្ល` = indigenous curry/stew gravy eaten with rice (`សម្លម្ជូរ`, `សម្លកកូរ`, `សម្លប្រហើរ` — real dishes ✓); `ស៊ុប` < Fr. *soupe* = clear/Western broth. **A1 handling:** gloss `soup → ស៊ុប`; add one cultural line: Khmer soups/curries are eaten with rice (and Khmer uses the eat-verb for them). Do not present `សម្ល` as "soup". | M-H
4. **`នំ`:** broad cover — bread (`នំប៉័ង`), cakes/pastries/snacks (`នំខេក`, `នំអន់`), and fermented rice noodles (`នំបញ្ចុក`). Warn `នំ ≠ "cake"`. **A1 handling:** map `នំប៉័ង → bread`, `នំបញ្ចុក → rice noodles ("Khmer rice noodles with fish soup")` — Wikipedia-verified breakfast dish, no clean equivalent. | H
5. **`ញ៉ាំ` vs `ផឹក` (CORRECTED from draft):** verified hierarchy: ពិសា/formal > ហូប/neutral > ញ៉ាំ/informal-common; `ផឹក` = the standard COMMON verb for drinking, strictly liquids (draft's "more formal/literal" was wrong — see REJECTED-1); `ញ៉ាំ` colloquially extends to drinks (`ញ៉ាំទឹក`, trendy drinks) but is primarily eat. `ផឹកស៊ី` carries eating-and-drinking/alcohol connotation ✓. **A1 handling unchanged:** warn `ញ៉ាំកាហ្វេ/ញ៉ាំទឹک` must become `drink/have`, never `*eat coffee`. | H (corrected wording)

**F2.3 — Spiral hooks, ALL verified verbatim against live unit.json files:**
1. **U1 → U3 café:** `u1 qa[2].items[1]` "What do you do?" → *"I work at a cafe in BKK1."* ✓ + `cards[2]` "Good morning! …" ជម្រាបសួរ ✓ — Scenario 1 sits inside Ratha's café.
2. **U2 → U3 payment:** `u2 cards[5]` *"It's two dollars fifty."* ✓, `cards[6]` *"Ten thousand riel, please — you can pay by QR or cash."* ✓, `qa[2].items[0]` "How much is this?" ✓, `qa[2].items[2]` "Cash or QR? → QR, please." ✓.
3. **U2 → U3 fruit market:** `cards[7]` *"Two kilos, please. Here is your change."* ✓ (its SVG literally shows two kilos of mangoes) + `qa[1].items[2]` "How many kilos?" ✓; location anchor `u1 qa[2].items[0]` ផ្សារធំថ្មី ✓.
4. **L0 → U3:** `cards[7]` *"I drink water."* ✓, `vocab[1].items[4–5]` very/water ✓ (water example already `a glass of water` — container-portion seed), U2 `expensive`/`too expensive` ✓.

---

## R3 · Dialogue Scenarios (Phnom Penh 2026) & Register — gated

**F3.1 Register model verified consistent with the COO-gated model (t_5435080d/t_b7619cb1):** spoken Khmer encodes politeness via solidarity kin terms (`បង` peers/baristas, `មីង/ពូ` vendors, `អូន` younger staff — attested vocative usage verified) + softening particles; instructional narration uses neutral `អ្នក`; `លោកអ្នក` = printed/broadcast only. B&M document the transfer class verbatim ("Cambodians normally address one another using terms to show status and gender… father, mother, uncle, aunt, brother, sister" + Mr.+first-name transfer). **U3 rule: ban English kinship vocatives (`*Auntie, how much?`, `*Brother, check bill!`); channel politeness into `Excuse me` + `Can I have…` + `please`; keep បង/មីង in the Khmer gloss lines only.** | H

**F3.2 Café counter (BKK1 chain style):** greeting → `Can I have an iced coffee with milk, please? Less sugar and less ice.` → `For here or to go?` → `To go, please. How much is that?` → U2 price/QR verbatim → `QR, please.` Sweetness/ice customization (`ផ្អែមតិច / ស្ករតិច / អត់ស្ករ`, `ទឹកកកតិច`) verified as the real daily script; both `less sugar` and `less sweet` standard. Price band $1.50–$3.50 = **M scaffolding** (consistent with U2's gated ~4,000–4,100៛/$ benchmark). | dialogs H / prices M

**F3.3 Morning noodle stall:** `Can I have a bowl of rice noodles, please?` + chili offer `Would you like some spicy chili?` → `No, thank you — I don't like spicy food.` / `Yes, please!` + riel-thousands answer (`Six thousand riel`) recycling U2 `six` coda. នំបញ្ចុក/គុយទាវ verified dishes ✓. Price band M scaffolding. | H

**F3.4 Fruit vendor (ផ្សារធំថ្មី):** quality check `Are these mangoes ripe and sweet?` → plural BE agreement (`Yes, they are!`) → bundle pricing (`two kilos for ten thousand riel`) → change line verbatim from U2. Direct extension of verified U2 Card 8. | H (prices M)

**F3.5 Eatery close:** `a bottle of water` vs `*one water`; to-go packaging (`ខ្ចប់`); bill request `Excuse me — can I have the bill, please?` for `សុំគិតលុយ` — **verified**: គិតលុយ = "pay the bill" is THE standard phrase (multiple restaurant corpora; MSU Intermediate Khmer Ch.5 titled "Can I Have the Bill, Please? – សុំគិតលុយ"); blocks SEA-English calque `*Check bill!`. Builder note accepted: keep bill + availability-question (`Do you have any…?`) in Real-questions/When-stuck blocks, not core cards. | H

---

## R4 · Pronunciation Targets (physical cues only, no Khmer respellings) — gated

**F4.1 `soup` /suːp/ vs `soap` /soʊp/.** Target + physical cues accepted (steady tight rounding from onset vs oh→oo glide). Transfer basis: Khmer `ស៊ុប` has short /u/ (< Fr. soupe ✓); Khmer speakers tend to render English /oʊ/ as a static monophthong [oː] (plausible, M-supporting). The treisap-script mechanism detail (`សុ-` series reading) is **supporting only** — not independently re-verified; the target does not depend on it. Flagged crutches accepted: `ស៊ុប` too short + unreleased [p̚]. | Huffman 1970; Wells 2008; Wiktionary ស៊ុប | **H** (script detail M)

**F4.2 `/æ/` (`SA-lad`, `have`, `can`) vs `/ʌ/` (`cup`, `much`) + schwa reduction.** Draft's own qualification ACCEPTED as the correct framing: Standard Khmer lacks a phonemic /æ–a–ʌ/ three-way split and stress-driven vowel reduction (Huffman inventory verified); allophonic [æ]/[ʌ]-like qualities exist, so "absent" must be stated as *contrast absent*, not *sound absent*. `salad` triple risk via French loan `សាឡាត់` /saːˈlaːt/ ✓ (wrong vowel quality ×2 + iambic stress + [t̚] coda). Physical cues accepted. | Huffman 1970; Kirby 2014 (verified U2 gate); Wells 2008; Wiktionary សាឡាត់ | **H**

**F4.3 Sibilant codas: `/s/` (`rice`, `ice`), `/ʃ/` (`fish`, `fresh`, `delicious`), plural `[z]`.** Verified: final -ស = [h] never [s] (Wikipedia Khmer script + B&M line, gated in U2); /ʃ/, voiced sibilants absent from native Khmer inventory — B&M list ʃ among sounds "not in Khmer" verbatim; predicted `*rih/*eye`, `*fi/*fit`, lost plural [z]. `/ʃ/` onset warning for `sugar` (`sh-`, not `s-`) accepted. Cues accepted (recycle L0 Card 7 `sh`). | B&M 2010 (verbatim); Wikipedia; Huffman 1970 | **H**

**F4.4 Voiced coda /d/ (`bread`, `salad`); `iced coffee` = /aɪst/.** Verified: Khmer final stops voiceless unreleased [p̚ t̚ k̚]; ដ onset implosive [ɗ]; B&M document final /t,d/ dropping verbatim. Vowel-lengthening cue before voiced codas standard (Ladefoged). `-ed` after /s/ = [t] + no epenthesis warning accepted. | B&M 2010; Huffman 1970; Ladefoged & Johnson 2015 | **H**

**F4.5 Compound stress `ICE cream` vs `iced COFfee`.** Verified basis: "Khmer does not have stress within individual words" (B&M verbatim); compound-initial prominence + contrastive-focus variant (`LESS sugar — not NO sugar`) standard (Wells s.v. ice cream; Celce-Murcia/Gilbert line). `/s/`-bridge warning (`*eye cream`) accepted. | B&M 2010 (verbatim); Wells 2008; Gilbert 2012 | **H**

---

## R5 · Sequencing — ordering-first verdict ACCEPTED

**Cards 1–6 = café/stall/market ordering + prices; Cards 7–8 = likes/offers.** Three converging lines, all real:
1. **Spaced retrieval:** U3 opens on the J+1/J+3 window right after U2 money cards — opening with `Can I have… → $2.50 / QR` re-retrieves U2 dual-currency + kilo schemas inside full transactions (Cepeda et al. 2006 PsychBull 132:354–380, real; cadence per gated curriculum-map).
2. **Processability:** ordering = Stage 1 formulaic chunk (`Can I have [NP], please?`) → Stage 2 plural/category; `Do you like…? — Yes, I do` requires Stage 3 auxiliary fronting + negation + short-answer ellipsis → strictly later. Learners also need the food nouns/adjectives automatized before they have material to evaluate in preference/offers frames. (Pienemann 1998/2005; Ellis 2002 — real; Eskildsen 2009 supporting-only, not retrieved.)
3. **Interference + Week-4 bridge:** separating token-ordering (`Can I have a mango?`) from generic preference (`Do you like mangoes?`) and offers (`Would you like some…?`) reduces form-function confusion (Tinkham/Nation line); closing on `I don't like… / Do you like…?` primes U4 Present-Simple `do/does` per curriculum-map.
CEFR CV 2020 alignment cited by scale names only (per brief rule): *Transactions: Obtaining goods and services* Pre-A1→A1 → *Information exchange/Conversation*; A1 monologue "explaining likes/dislikes". | **H**

---

## Top-10 Build Levers (gated)

1. `Can I have [X], please?` (+ `[Modifier], please`) as the single ordering spine — blocks `*I want/*Give me`, sidesteps `I'd like → *I like` collapse. (Cards 1–3)
2. Three explicit countability buckets: strict uncountables / countables / café cup-units; container units fix `*an water`. (Cards 1,3–5)
3. Flip mirror NP order as standing explain-tile (`iced coffee ≠ *coffee ice`, `fried rice`, `two kilos of ripe mangoes`). 
4. PP-2026 customization trio `less sugar / less ice / to go` + immediate U2 `$2.50 · 10,000៛ · QR` spiral (J+7).
5. Paired contrast `Do you like [pl/mass]? → Yes, I do` vs `Would you like some…? → Yes, please` — kills `*You like coffee?`, `*Yes, I like`, `*I like mango`, `*any`-in-offers in one sequence. (Cards 7–8)
6. `spicy`(ហិរ) vs thermal `hot`(ក្ដៅ); `too`=excess(ពេក) vs `very`=praise(ណាស់); always keep `is/are` before adjectives. 
7. Pronunciation pairs with physical cues only: soup≠soap; `SA-lad` ≠ សាឡាត់; **ICE cream** (≠ *eye cream*); `/ʃ/` onset in `sugar`.
8. Food-word end sounds: hiss /s/ (`rice/ice`, not [h]), hush /ʃ/ (`fish/fresh`, not *fit*), voiced /d/ (`bread`), buzz [z] (`mangoes/noodles`).
9. Bridge Khmer-only categories per F2.2 (បាយ+អង្ករ=rice; នំបញ្ចុក=rice noodles not *cake*; soup→ស៊ុប with សម្ល cultural note; ញ៉ាំកាហ្វេ → `drink`, never `*eat coffee`).
10. Ban English kinship vocatives; keep បង/មីង in Khmer gloss lines only; politeness = `Excuse me` + `Can I have…` + `please`.

## Gated 8-Card Outline for `u3-food`

Sections (U1/U2 schema: 4 sections × 8 cards): `cafe` ហាងកាហ្វេ · `food` ម្ហូបប្រចាំថ្ងៃ · `market` នៅផ្សារ · `likes` ចូលចិត្ត និងអញ្ជើញ.

1. **(`cafe`) Polite counter order** — *"Good morning! Can I have an iced coffee with milk, please?"* (frame spine; mirror-NP flip; spirals U1 Good-morning + BKK1 café).
2. **(`cafe`) Modifiers & takeaway + U2 payment spiral** — *"Less sugar and less ice, please — to go." / "It's two dollars fifty. Cash or QR?"* (uncountable modifiers; J+7 verbatim U2 cards[5–6]).
3. **(`food`) Noodle stall & container portions** — *"Can I have a bowl of rice noodles and a bottle of water, please?"* (`a bowl/bottle of` fixes `*an water`; soup≠soap drill; spirals L0 *I drink water*).
4. **(`food`) Lunch staples & praise** — *"I eat rice, fresh fish, and salad. It's very delicious!"* (codas /s/,/ʃ/,/d/; bare uncountables incl. bread; `very` vs `*too`; copula kept).
5. **(`market`) Quality check** — *"Excuse me — are these mangoes ripe and sweet? — Yes, they are!"* (BE+adj; plural -s [z]; no kinship calque).
6. **(`market`) Weight, bundle price & change** — *"Six thousand riel a kilo — or two kilos for ten thousand riel." / "Two kilos, please!"* (verbatim U2 Card-8 extension; ម៉ឺន=10,000 base drill).
7. **(`likes`) Preferences** — *"Do you like spicy food? — Yes, I do! / No, I don't — it's too spicy."* (do-fronting; aux echo vs `*Yes, I like`; generic bare plural; ហិរ + too=excess).
8. **(`likes`) Polite offers** — *"Would you like some ice cream or green tea? — Yes, please! / No, thank you."* (`some` in offers; offer-vs-preference answer contrast; **ICE cream** stress).

Builder notes (accepted from draft + COO): place `Excuse me — can I have the bill, please?` (សុំគិតលុយ) and `Do you have any ripe mangoes / no-sugar tea?` in Real-questions/When-stuck blocks; align `a bottle of water` with L0's existing `a glass of water`; gloss `some` functionally (offers/invitations), not via ខ្លះ.

---

## REJECTED / UNVERIFIED — do NOT build on these

| Item | Status | Reason |
|------|--------|--------|
| "`ផឹក` is more formal/literal" (draft F2.2-5) | **REJECTED → corrected** | Sources show the opposite: ផឹក = common register, strictly liquids; hierarchy ពិសា(formal) > ហូប(neutral) > ញ៉ាំ(informal). Pedagogical warning (`*eat coffee`) stands unchanged. |
| Gloss `soup → សម្លទឹក` (draft vocab #9) | **REJECTED** | Compound not attested in dictionary sources checked; use `soup → ស៊ុប` + cultural note on `សម្ល` (curry/stew with rice). |
| `នំអាកោ` as pastry example (draft F2.2-4) | **REJECTED** | Could not verify this lexeme; substituted `នំខេក / នំអន់`. Point (`នំ ≠ cake`) unaffected. |
| Cambridge EGP exact A1 item ratings for `Can I have`/`I'd like` | UNVERIFIED (supporting only) | Profile real; exact items not retrieved. Frame choice stands on processability + phonological-collapse argument. |
| Eskildsen 2009 (exact venue/paper) | UNVERIFIED (supporting only) | Not retrieved; sequencing verdict stands via Pienemann/Ellis/Cepeda (all verified real). |
| `I'll take` dark-/l/ deletion risk | UNVERIFIED | No source; Khmer permits coda /l/. Conclusion (`I'll take` = optional/receptive) kept as low-risk pedagogical preference only. |
| Treisap script mechanism detail in F4.1 | UNVERIFIED (supporting only) | Plausible; soup/soap target + cues do not depend on it. |
| All price bands ($1.50–$3.50 café; 4,000–8,000៛ noodles; 6,000៛/kg mangoes) | **M — scaffolding** (self-flagged by draft) | Consistent with U2-gated ~4,000–4,100៛/$ street benchmark; treat as realistic classroom numbers, not economic data. |
| Corpus error-rate percentages for food/ordering errors | UNVERIFIED — none quoted | No Cambodian A1 spoken service-encounter corpus exists (draft self-flagged; concurs). |
| CEFR CV exact page numbers | omitted per brief | Cited by scale names only. |

**COO verdict:** solid enough to build U3 from. The load-bearing claims (count/mass partition, `Can I have` spine + phonological argument against production `I'd like`, ហិរ/ក្ដៅ asymmetry via Headley, បាយ polysemy, some-in-offers, ordering-first sequencing) all survived independent verification; casualties are one register-direction error (corrected), two gloss details (replaced), and supporting-only citations.
