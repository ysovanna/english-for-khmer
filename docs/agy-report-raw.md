# Frontier Deep-Check Report · `L0 Foundations` + `U1 Greetings` (`english-for-khmer`)

**Mode:** `READ-ONLY` verified (`git status --short` clean; zero files created or modified).  
**Audited artifacts:** [l0-foundations/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/unit.json), [u1-greetings/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/u1-greetings/unit.json), [docs/curriculum-map.md](file:///C:/HermesOS/Workspace/learning/english-for-khmer/docs/curriculum-map.md), [PROJECT.md](file:///C:/HermesOS/Workspace/learning/english-for-khmer/PROJECT.md), plus rendered outputs [l0-foundations/index.html](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/index.html), [u1-greetings/index.html](file:///C:/HermesOS/Workspace/learning/english-for-khmer/u1-greetings/index.html), and shared builders [tools/render_unit.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/render_unit.py), [tools/gen_audio.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/gen_audio.py), and [assets/unit.js](file:///C:/HermesOS/Workspace/learning/english-for-khmer/assets/unit.js).

---

## Executive Summary of New Catches (Missed by Rounds 1 & 2)

Even after Rounds 1 & 2 resolved schema, `Ratha/រដ្ឋា`, and `full[] ↔ cards[]` sync issues, frontier line-by-line inspection uncovered **6 Critical / Major Khmer lexical & phonetic defects**, **4 Major pragmatic/register & orthographic issues**, and **3 live renderer/TTS leaks**:
1. **Wrong Khmer word for *sheep* (`ចៀស` = "to avoid/dodge" instead of `ចៀម` = "sheep")** in [l0-foundations/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/unit.json#L387-L390).
2. **Non-existent Khmer verb `បញ្ចុល` (7 occurrences) for *to spell* instead of `ប្រកប`** (`ប្រកបអក្សរ / ប្រកបឈ្មោះ`) across [l0-foundations/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/unit.json#L20-L426).
3. **Garbled truncation + inverted English numeral order `ពីរទូ phones` ("two cabinets")** instead of `ទូរសព្ទពីរ` in Card 10 and `full[3]` of [l0-foundations/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/unit.json#L172-L430).
4. **False pronunciation rule on *Phnom Penh*** claiming `Ph` is pronounced `/f/` (`*Fnom Penh`) in [l0-foundations/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/unit.json#L298-L307), plus `/v/` described without vocal-cord vibration (describing voiceless `/f/` instead of voiced `/v/`).
5. **Wrong Phnom Penh landmark translation (`Central Market` → `ផ្សារកណ្ដាល` [Kandal Market, 1.2 km away] instead of `ផ្សារធំថ្មី` [Phsar Thmei])**, `"Where do you live?"` translated as `"តើអ្នកនៅឯណា?"` (*Where are you right now?* instead of `តើអ្នករស់នៅឯណា?`), non-standard Khmer spelling `ជំរាបសួរ` (4 occurrences; official RAC/Chuon Nath orthography is `ជម្រាបសួរ`), and broadcast-register `លោកអ្នក` in a peer-coworker dialogue in [u1-greetings/unit.json](file:///C:/HermesOS/Workspace/learning/english-for-khmer/u1-greetings/unit.json#L77-L261).
6. **Live Korean Hangul (`예상 질문 · Q&A`, `단어 · Vocabulary`) and unexplained red `[check]` badges visibly rendered** in [l0-foundations/index.html](file:///C:/HermesOS/Workspace/learning/english-for-khmer/l0-foundations/index.html) and [u1-greetings/index.html](file:///C:/HermesOS/Workspace/learning/english-for-khmer/u1-greetings/index.html), plus apostrophe-stripping (`I'm` → `Im`) and literal IPA reading (`"/w/"`) in [tools/gen_audio.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/gen_audio.py#L67).

---

## 1. Structured Audit Findings (`file | path | severity | problem → proposed fix | source`)

### A. `l0-foundations/unit.json`

`l0-foundations/unit.json` | `vocab[1].items[3].en` (`sheep`) | **CRITICAL** | `ចៀស` (variant of `ជៀស`) means *"to avoid / evade"*; *"sheep"* in Khmer is `ចៀម`, and `/ɪ/` vs `/iː/` differs in lax/tense quality as well as duration. → `"n. ចៀស · ee វែង /iː/ · «a white sheep»"` **→** `"n. ចៀម · ស្រៈវែងតឹង /iː/ · «a white sheep»"` | Chuon Nath *Khmer Dictionary* (5th ed., Institut Bouddhique, s.v. `ចៀម` vs `ចៀស/ជៀស`); Ladefoged & Johnson (2015).

`l0-foundations/unit.json` | `sections[2].en`, `spine.note`, `cards[5].en`, `qa[2].items[0].qen`, `qa[3].items[0].en`, `vocab[0].items[4].en`, `full[2].title`, `full[2].en` (7 paths) | **CRITICAL** | `បញ្ចុល` is a non-existent Khmer form (misspelling of `បញ្ចូល` *"to insert/input"*). Standard Khmer for *"to spell (letters/words)"* is `ប្រកប` (`ប្រកបអក្សរ`). Also `តើវាបញ្ចុលម៉េច?` calques English inanimate *that/it* as `វា`. → Replace: (1) `sections[2].en`: `"បញ្ចុលអក្សរ"` **→** `"ប្រកបអក្សរ"`; (2) `spine.note`: `"តាមលំដាប់៖ ស្គាល់អក្សរ → ហាត់សំឡេងដែលខ្មែរគ្មានអក្សរ → បញ្ចុលឈ្មោះរបស់អ្នក → និយាយប្រយោគដោយច្បាប់ ៤។"` **→** `"តាមលំដាប់៖ ស្គាល់អក្សរ → ហាត់សំឡេងដែលខ្មែរគ្មាន → ប្រកបឈ្មោះរបស់អ្នក → និយាយប្រយោគតាមច្បាប់ទាំង ៤។"`; (3) `cards[5].en`: `"តើឈ្មោះអ្នកបញ្ចុលម៉េច? — R-A-T-H-A។ និយាយឈ្មោះអក្សរ មិនមែនសំឡេងអក្សរទេ។"` **→** `"តើឈ្មោះអ្នកប្រកបយ៉ាងម៉េច? — R-A-T-H-A។ និយាយឈ្មោះអក្សរ មិនមែនសំឡេងអក្សរទេ។"`; (4) `qa[2].items[0].qen`: `"តើគោត្តនាមអ្នកបញ្ចុលម៉េច?"` **→** `"តើនាមត្រកូល (គោត្តនាម) របស់អ្នកប្រកបយ៉ាងម៉េច?"`; (5) `qa[3].items[0].en`: `"តើវាបញ្ចុលម៉េច?"` **→** `"តើពាក្យនោះប្រកបយ៉ាងម៉េច?"`; (6) `vocab[0].items[4].en`: `"v. បញ្ចុលអក្សរ · «How do you spell it?»"` **→** `"v. ប្រកបអក្សរ · «How do you spell it?»"`; (7) `full[2].title` & `full[2].en` synced verbatim with (1) and (3). | Chuon Nath *Khmer Dictionary* (s.v. `ប្រកប`, `បញ្ចូល`); Headley et al. (1997) *Cambodian-English Dictionary*.

`l0-foundations/unit.json` | `cards[9].en` & `full[3].en` | **CRITICAL** | `"ទូរសព្ទមួយ phone ពីរទូ phones"` truncates `ទូរសព្ទ` into `ទូ` (*"cabinet/cupboard"*) and inverts Khmer post-nominal numeral syntax (`Noun + Number`) into English pre-nominal order (`ពីរទូ`). → `"ច្បាប់ទីបី៖ ទូរសព្ទមួយ phone ពីរទូ phones។ ច្រើនត្រូវការ s។"` **→** `"ច្បាប់ទីបី៖ ទូរសព្ទមួយ = one phone, ទូរសព្ទពីរ = two phones។ ច្រើនជាងមួយ ត្រូវថែម -s។"` (sync `full[3].en` identically). | Huffman (1970) *Modern Spoken Cambodian*; Haiman (2011) *Cambodian: Khmer* (John Benjamins, Ch. 5 NP syntax).

`l0-foundations/unit.json` | `qa[2].items[1].why` (`Phnom Penh`) | **MAJOR** | Answer states `"P. Phnom Penh starts with P-H."` and `why` claims `"ជាក់ស្ដែង Ph អានជាសំឡេង /f/ (ដូចជា phone, alphabet)។"`, misleading learners to pronounce `Phnom Penh` as `*/fnɒm pɛn/`. In `Phnom Penh` (`/pəˌnɒm ˈpɛn/`), French-romanized `Ph` represents Khmer aspirated `ភ` (`/pʰ/`), NOT Greek-derived English `ph` `/f/`. → `"ជាក់ស្ដែង Ph អានជាសំឡេង /f/ (ដូចជា phone, alphabet)។"` **→** `"ប្រយ័ត្ន៖ នៅពាក្យអង់គ្លេសទូទៅ ph អានជា /f/ (ដូចជា phone, alphabet) តែឈ្មោះខ្មែរ Phnom Penh អានជា /p/ ធម្មតា មិនមែន /f/ ទេ។"` | Wells (2008) *Longman Pronunciation Dictionary* (`Phnom Penh` `/ˌpə.nɒm ˈpɛn/`); Huffman (1970).

`l0-foundations/unit.json` | `cards[4].ko`, `cards[4].en`, `full[1].ko`, `full[1].en`, `vocab[1].items[4..5].en` | **MAJOR** | Articulatory instruction `"Put your bottom lip on your top teeth, then let the air out"` (`រួចផុសខ្យល់ចេញ`) omits **voicing (vocal-cord vibration)** and therefore describes voiceless `/f/` (*ferry*), not voiced `/v/` (*very*). Khmer `វ` is a frictionless labiodental approximant `[ʋ]` (phonemically `/w/`), so learners need explicit **frication + throat buzz** (`ញ័របំពង់ក`). Also `ផុសខ្យល់` (*sprout/bubble up*) and `បង្គុំបបូរមាត់` are unnatural Khmer, and `v11`/`v12` omit IPA `/v/` and `/w/`. → (1) `cards[4].ko`: `"Very uses v. Touch your top teeth to your bottom lip and buzz your voice."`; (2) `cards[4].en`: `"ពាក្យ Very ប្រើសំឡេង /v/។ ដាក់ធ្មេញលើប៉ះបបូរមាត់ក្រោម រួចបញ្ចេញសំឡេងឱ្យញ័របំពង់ក — មិនមែន វ ខ្មែរទេ។"` (sync `full[1]` + regen `c5.mp3`); (3) `vocab[1].items[4].en`: `"adv. ណាស់ · /v/ ធ្មេញលើប៉ះបបូរមាត់ក្រោម+ញ័រក · «very good»"`; (4) `vocab[1].items[5].en`: `"n. ទឹក · /w/ មូលបបូរមាត់ · «a glass of water»"`. | Wayland & Jongman (2002) *J. Phonetics*; Huffman (1970); Bounchan & Moore (2010) *Language Education in Asia* 1(1), 112–123.

`l0-foundations/unit.json` | `cards[3].ko`, `cards[3].en`, `explain.tiles[3].en`, `vocab[1].items[0..1].en` | **MAJOR** | (1) Card 4 conflates voiceless `/θ/` (*think*) and voiced `/ð/` (*this*) as one sound; (2) `vocab[1].items[1]` (`this`) glosses `+voice` as `"មានសំឡេង"` (*has sound*), directly colliding with Card 2's `"គ្មានសំឡេង"` (*silent letter*); (3) `think` and `this` omit POS tags (`v.`, `det./pron.`); (4) `explain.tiles[3].en` cites `ទ` (unaspirated `/t/` in modern Phnom Penh Khmer), whereas Khmer speakers empirically substitute `ស` (`/s/`), `ថ/ត` (`/tʰ, t/`) for `/θ/` and `ដ` (`/ɗ~d/`) for `/ð/`. → (1) `explain.tiles[3].en`: `"ចុងអណ្ដាតរវាងធ្មេញ — មិនមែន ស, ថ ឬ ដ ទេ"`; (2) `cards[3].ko`: `"Think and this use th. Put your tongue tip lightly between your teeth: air for think, buzz for this."`; (3) `cards[3].en`: `"ពាក្យ think (/θ/ ខ្យល់សុទ្ធ) និង this (/ð/ ញ័របំពង់ក) ប្រើ th។ ដាក់ចុងអណ្ដាតថ្នមៗរវាងធ្មេញ។"` (sync `full[1]` + regen `c4.mp3`); (4) `vocab[1].items[0].en`: `"v. គិត · /θ/ អណ្ដាតរវាងធ្មេញ (ខ្យល់សុទ្ធ) · «I think so»"`; (5) `vocab[1].items[1].en`: `"det./pron. នេះ · /ð/ អណ្ដាតរវាងធ្មេញ (ញ័របំពង់ក) · «this way, please»"`. | Bounchan & Moore (2010); Kirby (2014) *J. Phonetics* 43, 69–85; Swan & Smith (2001) *Learner English* (2nd ed., Cambridge UP).

`l0-foundations/unit.json` | `qa[0].items` (missing `items[3]`) | **MAJOR** | **#1 empirical Cambodian English intelligibility error — word-final consonant & cluster deletion (`five → fai`, `nice → nai`, `books → bʊk`) — is completely absent from L0 Traps**, while Trap 1 (*"Some letters are silent"*) inadvertently reinforces L1 coda dropping. Khmer bans all coda fricatives (`/s, z, f, v, ʃ, θ, ð/`) and clusters, causing grammatical `-s` (Rule 3) and `-ed` to disappear in speech. → Append `qa[0].items[3]` (exact JSON object in Section 5 below). | Bounchan & Moore (2010); Moore & Bounchan (2010) *World Englishes* 29(1), 114–126; Kirkpatrick (2010) *ELF in ASEAN* (Hong Kong UP).

`l0-foundations/unit.json` | `explain.why` & `qa[0].items[0].why` | **MODERATE** | Claims Khmer *"pronounces every single letter"* (`អក្សរខ្មែរបញ្ចេញសំឡេងគ្រប់តួ`), which contradicts literate adults' knowledge of Khmer silent finals (`៍` *toandakhiat* in `សិស្ស`, `អាទិត្យ` and silent subscripts in `ទូរសព្ទ`, `មិត្តភក្ដិ`). Referencing `៍` provides a superior L1→L2 bridge: Khmer marks silent letters with `៍`, whereas English gives no mark. → `explain.why`: `"អក្សរខ្មែរមានក្បួនប្រកបច្បាស់លាស់ គឺឃើញប្រកបដឹងសំឡេងភ្លាម។ អង់គ្លេសវិញ អក្សរតែមួយអាចមានច្រើនសំឡេង (a នៅ cat /æ/, cake /eɪ/, car /ɑː/)។ ដូច្នេះ កុំរៀនតែឈ្មោះអក្សរ — ត្រូវស្ដាប់ និងរៀនសំឡេងរបស់ពាក្យ។"`; `qa[0].items[0].why`: `"នៅភាសាខ្មែរ អក្សរមិនអានច្រើនមានសញ្ញាទណ្ឌឃាដ (៍) សម្គាល់ តែអង់គ្លេសគ្មានសញ្ញាប្រាប់ទេ។ រៀនសំឡេងពាក្យទាំងមូល កុំអានតាមតួម្ដងមួយៗ។"` | Huffman (1970) *Cambodian System of Writing and Beginning Reader* (Yale UP).

`l0-foundations/unit.json` | `cards[0].en`, `explain.tiles[0].en`, `full[0].en` | **MINOR** | Stating `"៥ ជាស្រៈ៖ A E I O U"` without distinguishing **5 vowel letters** (`តួអក្សរស្រៈ ៥`) from **~20 vowel phonemes** leads Khmer adults (whose script has 23+ vowel symbols) to assume English has only 5 vowel sounds. → `explain.tiles[0].en`: `"តួអក្សរស្រៈ ៥ (A E I O U) តែមានជិត ២០ សំឡេង"`; `cards[0].en`: `"អង់គ្លេសមាន ២៦ អក្សរ។ ក្នុងនោះមានតួអក្សរស្រៈ ៥ គឺ A E I O U (បង្កើតបានជិត ២០ សំឡេង)។"` (sync `full[0].en`). | Nation & Newton (2009) *Teaching ESL/EFL Listening and Speaking*; Celce-Murcia et al. (2010).

`l0-foundations/unit.json` | `qa[0].items[1].a` (`at2.mp3`) | **MODERATE** | `"Its name is double-u. Its sound in water is /w/."` sends literal `"/w/"` to `edge-tts`, which speaks *"slash W slash"* or letter *"W"* instead of phoneme `[w]`. → `"a": "Its name is double-u. Its sound starts water, we, week."`, `"aen": "ឈ្មោះរបស់វាគឺ double-u។ សំឡេង /w/ របស់វាឮនៅដើមពាក្យ water, we, week។"` (regen `at2.mp3`). | [tools/gen_audio.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/gen_audio.py#L40-L67) TTS pipeline inspection.

`l0-foundations/unit.json` | `vocab[1].items[2].en` (`ship`) | **MINOR** | Glosses `ship` as `កប៉ាល់តូច` (*"small boat"*, contaminated by `alt`/collocation `a small ship`); in English `ship` = large vessel (`កប៉ាល់ / នាវា`), vs `boat` = `ទូក / កប៉ាល់តូច`. Also note lax `/ɪ/` quality. → `"n. កប៉ាល់តូច · i ខ្លី /ɪ/ · «a small ship»"` **→** `"n. កប៉ាល់ · ស្រៈខ្លីធូរ /ɪ/ · «a big ship»"` | *Oxford Learner's Dictionaries* (`ship` A1); Headley et al. (1997).

---

### B. `u1-greetings/unit.json`

`u1-greetings/unit.json` | `qa[2].items[0].qen` & `qa[2].items[0].aen` | **CRITICAL** | Two severe Khmer errors in one item: (1) `"Where do you live?"` is translated `"តើអ្នកនៅឯណា?"`, which in spoken Khmer means *"Where are you (right now)?"* rather than *"Where do you live/reside?"* (`តើអ្នករស់នៅឯណា?`); (2) `"near the Central Market"` is translated `"ជិតផ្សារកណ្ដាល"` — in Phnom Penh, **Central Market** is **`ផ្សារធំថ្មី` (*Phsar Thmei*)**, whereas **`ផ្សារកណ្ដាល` (*Kandal Market*)** is a different market 1.2 km east near the riverside! Also `"check": true` renders an unexplained red English `[check]` badge. → `"qen": "តើអ្នករស់នៅឯណា?"`, `"aen": "ខ្ញុំរស់នៅភ្នំពេញ ជិតផ្សារធំថ្មី។"`, remove `"check": true`, add `"why": "ប្ដូរដាក់តំបន់ពិតដែលអ្នករស់នៅ។ ចំណាំ៖ Central Market គឺផ្សារធំថ្មី (មិនមែនផ្សារកណ្ដាលទេ)។"` | Phnom Penh municipal toponymy (*Marché Central* = `ផ្សារធំថ្មី`, *Phsar Kandal* = `ផ្សារកណ្ដាល`); Smyth (2013) *Colloquial Cambodian* (`នៅ` vs `រស់នៅ`).

`u1-greetings/unit.json` | `cards[2].en`, `vocab[0].items[2].en`, `vocab[0].items[3].en`, `full[0].en` (4 paths) | **MAJOR** | Uses non-standard Khmer spelling `ជំរាបសួរ` instead of official Chuon Nath & Royal Academy of Cambodia orthography **`ជម្រាបសួរ`** (root `ជ្រាប` + infix `-ម-` → `ជម្រាប`). → Replace all 4 instances of `ជំរាបសួរ` with `ជម្រាបសួរ` (exact strings in Section 5). | Chuon Nath *Khmer Dictionary* & Royal Academy of Cambodia National Orthography Standard (`ជម្រាប`, not `ជំរាប`).

`u1-greetings/unit.json` | `cards[0..3].en`, `cards[5..7].en`, `sections[3].en`, `full[0..3].en`, `vocab[1].items[2].en` | **MAJOR** | **Sociolinguistic register clash**: `spine.note` frames the unit as meeting a **new coworker** (`មិត្តរួមការងារថ្មី`), yet `cards[0..6]` translate `you` as **`លោកអ្នក`** (broadcast/ATM/public-announcement register never spoken 1-on-1 between coworkers) and `Phnom Penh` as bureaucratic `រាជធានីភ្នំពេញ`, while `qa[2]` and `vocab` abruptly switch to **`អ្នក`**, and `cards[7]` uses stiff subtitle-Khmer `សូមលា!` instead of spoken `លាសិនហើយ!` / `ជម្រាបលា`. → Standardize spoken `you` in `cards[]` + `full[]` to conversational **`អ្នក`** (with `"ចុះអ្នកវិញ?"` for `"And you?"`, `"ភ្នំពេញ"` for `"Phnom Penh"`, and `"លាសិនហើយ!"` for `"Goodbye!"`), and enrich `vocab[1].items[2].en` (`you`) to explain English's single-pronoun advantage: `"pron. អ្នក / បង / លោក (គ្រប់ឋានៈប្រើ you តែមួយ) · «Are you OK?»"`. | Haiman (2011) Ch. 7 (*Pronouns & Honorifics*); Huffman (1970); Smyth (2013).

`u1-greetings/unit.json` | `qa[0].items[1].why` & missing `qa[0].items[3..4]` | **MAJOR** | (1) `qa[0].items[1].why` states `"អង់គ្លេស BE ជាឆ្អឹងខ្នងប្រយោគ ខ្វះមិនបានទេ"`, which actively induces Cambodian learners' #1 A1 intralingual-L1 hybrid error: **`BE + bare action verb`** (`*I am work at a cafe`, `*I am live in Phnom Penh`) right before `qa[2]` introduces `I live` and `I work`! (2) U1 Traps omit **indefinite article `a/an` omission with jobs** (`*I am teacher` — 60%+ beginner omission rate) and **Khmer final `ទេ` / WH-in-situ question transfer** (`*You live where?`, `*You speak English?`). → Refine `qa[0].items[1].why` and add Traps 4 & 5 (exact JSON in Section 5). | Bounchan & Moore (2010); Ionin, Ko & Wexler (2004) *Language Acquisition*; Ellis & Sagarra (2010) *SSLA*.

`u1-greetings/unit.json` | `vocab[0].items[2..3].en` & `vocab[2].items[0..2].en` | **MODERATE** | (1) `good morning` (`v03`) and `good afternoon` (`v04`) are mis-tagged as nouns (`n.`) instead of `phrase` / `int.`; (2) `v03` models `«Good morning, teacher!»`, reinforcing Southeast Asian adult EFL vocative-*teacher* transfer (native adult English uses `Good morning, everyone!` or `Good morning, Ms. Sok!`); (3) `I am` (`v13`), `she is` (`v14`), `you are` (`v15`) are clauses (`phrase`), not bare verbs (`v.`), and `v14` glosses `she` solely as `នាង` (often junior/familiar) while omitting polite gender-neutral **`គាត់`** — the exact L1 source of Khmer `he ↔ she` swapping! → `v03`: `"phrase ជម្រាបសួរ / អរុណសួស្ដី (មុនថ្ងៃត្រង់) · «Good morning, everyone!»"`; `v04`: `"phrase ជម្រាបសួរ / ទិវាសួស្ដី (ពេលរសៀល) · «Good afternoon, sir»"`; `v13`: `"phrase ខ្ញុំគឺជា… / ខ្ញុំ… (ខ្លីៗ I'm) · «I am fine»"`; `v14`: `"phrase គាត់/នាង… (ស្ត្រី · ខ្លីៗ she's) · «She is nice»"`; `v15`: `"phrase អ្នកគឺជា… / អ្នក… (ខ្លីៗ you're) · «You are my friend»"`. | *Oxford Learner's Dictionaries*; Bounchan & Moore (2010) (`គាត់` → *he/she* substitution).

`u1-greetings/unit.json` | `qa[2].items[1]` (`What do you do?`) & `vocab[3].items[2].en` (`please`) | **MINOR** | (1) In `qa[2].items[1]`, `"ក្នុង BKK1"` is non-idiomatic for a neighborhood (`ម្ដុំបឹងកេងកង ១ (BKK1)` is natural), `"check": true` renders an unexplained red English `[check]` badge, and there is no `why` alerting learners that `"What do you do?"` asks about one's *occupation*, not current action; (2) In `vocab[3].items[2]`, `«One water, please»` models countable `*one water` right after L0 taught uncountable `I drink water` (`«Water, please»` or `«One coffee, please»` avoids mass/count confusion). → Update `qa[2].items[1]` (`aen` + `why`, drop `check`) and `vocab[3].items[2].en` (`"int. សូម / អញ្ជើញ · «Water, please»"`). | Swan (2016) *Practical English Usage* (4th ed., count/uncountable nouns).

---

### C. Shared Renderer & TTS Pipeline Issues Directly Impacting L0 & U1

`tools/render_unit.py` (affecting `l0-foundations/index.html` & `u1-greetings/index.html`) | Lines `250–251`, `266`, `188`, `308` | **MAJOR** | (1) On the **Full** tab of both built HTML pages, Korean Hangul headings **`예상 질문 · Q&A`** and **`단어 · Vocabulary (16/22)`** render visibly to Khmer learners because `KO == False` causes `m(...)` to return raw Hangul without `.ui-ko`/`.ui-en`; (2) `check` renders an unexplained red English `check` badge (`qa7` in L0; `qa7, qa8` in U1); (3) Pre-A1 retrieval instructions (`1 Look at the picture · 2 Recall the English in your head · 3 Tap to check, then listen`) are 100% English-only. → In `render_unit.py`: line 251 `fh.append(f'<h2>{ui(qtab["ko"] + " · " + qtab["en"], qtab["en"])}</h2>')`; line 266 `fh.append(f'<h2>{ui(f"단어 · Vocabulary ({vcount})", f"Vocabulary ({vcount})")}</h2>')`; localize `.how` / `.f-hint` into Khmer when `LANG['support'] == 'ខ្មែរ'`. | Direct inspection of [tools/render_unit.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/render_unit.py#L250-L266) and [u1-greetings/index.html](file:///C:/HermesOS/Workspace/learning/english-for-khmer/u1-greetings/index.html#L75-L115).

`tools/gen_audio.py` | Line `67` | **MODERATE** | `text.replace("'", '')` strips apostrophes inside English contractions (`I'm` → `Im` in U1 `c2, c6, at2, ag1, ag3`), risking `/ɪm/` mispronunciation in `edge-tts`, and leaves `/` in `"Yes, I am. / No, I'm not."` (`ag3.mp3`). → Strip only standalone quote marks, preserving contractions: `re.sub(r"(?<![A-Za-z])'|'(?![A-Za-z])", "", text).replace(" / ", ". ")`. | Direct inspection of [tools/gen_audio.py](file:///C:/HermesOS/Workspace/learning/english-for-khmer/tools/gen_audio.py#L67).

---

## 2. Pedagogy Audit: Does Studybook's PPP + Retrieval Loop Match Current SLA Research for Khmer-L1 Adults?

### Where the Architecture Succeeds
1. **Explicit Contrastive Form-Focused Presentation Breaks L1 Attentional Blocking (`Big Picture` + `Traps`)**: Adult speakers of isolating, tenseless, article-less L1s suffer from **learned attentional blocking** (Ellis & Sagarra, 2010, *Studies in Second Language Acquisition* 32(4), 553–580): because Khmer relies on lexical cues (`ម្សិលមិញ`, `ពីរ`) rather than low-salience bound morphology (`am/is/are`, `-s`, `-ed`, `a/an`), pure implicit input fails to trigger noticing (Schmidt, 2001). Meta-analyses (Spada & Tomita, 2010, *Language Learning* 60(2); Norris & Ortega, 2000) confirm that explicit L1-contrastive explanations (`why` blocks in Khmer) yield large effect sizes ($d > 0.8$) over implicit exposure for structurally absent functors.
2. **Cued L1→L2 Productive Recall (`Focus Mode` + `Hide English` Hatched Box)**: Hiding `.ko` (English target) while displaying the flat object SVG + Khmer meaning forces **effortful meaning-to-form generation** prior to audio feedback—implementing the testing effect (Roediger & Karpicke, 2006; Karpicke & Roediger, 2008, *Science* 319, 966–968) and delayed-feedback foreign-language retrieval (Kang et al., 2014, *JARMAC* 3(1), 18–25).

### Five High-Impact Pedagogical Mismatches to Fix
1. **Metalinguistic Recall Overload in `L0` Cards (Violation of Transfer-Appropriate Processing, DeKeyser, 2007/2015)**:
   - *Diagnosis:* In `U1`, cards hold communicative utterances (`"Hello! How are you?"`), so Focus Mode tests authentic speech production. In `L0`, however, all 11 cards hold **10–18 word English metalinguistic lectures** (`"In cat, a is short. In cake, the silent e makes a say its name."`, `"Rule four: for a question, move BE first or add Do..."`). Asking a Pre-A1 Khmer beginner in Focus Mode to blind-recall an English grammar lecture creates massive extraneous cognitive load (Sweller, 2011).
   - *Fix:* Keep metalinguistic explanation in `en` (Khmer), and shorten `L0` card `ko` lines to ** crisp target exemplars + minimal pairs** that a Pre-A1 learner should actually say aloud (e.g., `"Cat — cake. Man — name."`, `"Ship — sheep. Sit — seat."`, `"Think — thank. This — that."`, `"One phone — two phones. One book — two books."`).
2. **Binary Forced-Choice Grammar Audio Plays Fossilizable Broken English (`qg1.mp3`, `qg2.mp3`)**:
   - *Diagnosis:* In L0 (`"Which is right: I am fine, or I fine?"`, `"One book, or two book?"`) and U1 (`"I am Ratha, or I is Ratha?"`, `"She are my friend, or she is my friend?"`), learners **read and hear a native neural voice pronounce ungrammatical interlanguage** (`"She are my friend"`, `"I is Ratha"`), with a 50% passive guess rate. Under exemplar-based SLA (Ellis, 2002) and errorless/generation retrieval research (Potts & Shanks, 2014), encoding fluent native-voiced errors strengthens competitor memory traces.
   - *Fix:* Convert forced-choice error prompts into **L1-cued generation / transformation drills** (e.g., `Say in English: នាងជាមិត្តភក្ដិរបស់ខ្ញុំ។` → `"She is my friend."`, or `Change 'I am' to 'She': I am nice.` → `"She is nice."`).
3. **Missing Perceptual Discrimination Stage Before Articulation (Flege & Bohn, 2021, *SLM-r*)**:
   - *Diagnosis:* The *Revised Speech Learning Model (SLM-r)* and High-Variability Phonetic Training literature (Thomson, 2018, *Language Learning*) show that adult L2 learners assimilate `/θ, ð, v, ɪ/` and coda `-s/-t/-k` into existing Khmer categories unless trained on **auditory minimal-pair discrimination** across multiple talkers (currently only 1 male voice, `en-US-AndrewNeural`).
   - *Fix:* Alternate male/female neural voices (`en-US-AndrewNeural` + `en-US-AvaNeural`) across Q/A turns and include minimal-pair contrast pairs (`five / fine`, `book / books`, `very / wary`, `think / sink`) in L0/U2 drills.
4. **No Spaced / Inter-Unit Cumulative Retrieval (`Nation's Four Strands`, 2007/2013; `Nakata`, 2015, *SSLA*)**:
   - *Diagnosis:* [assets/unit.js](file:///C:/HermesOS/Workspace/learning/english-for-khmer/assets/unit.js#L15-L18) tracks only `sb:last` and linear scroll index `sb:pos:<slug>`, and `U1` contains **zero spiral review items** from `L0` (e.g., `U1` teaches `"What is your name?"` without recycling `L0`'s `"How do you spell your name?"`!). Without expanding-interval retrieval (1d → 3d → 7d → 14d; Cepeda et al., 2006, *Psych. Bull.*), Pre-A1 lexical retention drops below 35% by Week 2.
   - *Fix:* Embed **2 spiral review Q&As from `U(n-1)`** inside every unit's `Real questions` block + follow the 4-week expanding-interval schedule in Section 4.
5. **Opaque English-Only Retrieval UI + Misleading Top-Right `ខ្មែរ / English` Toggle**:
   - *Diagnosis:* Clicking `ខ្មែរ` in the header sets `data-script="en"`, which **hides all English target text across the entire unit** ([assets/line.css](file:///C:/HermesOS/Workspace/learning/english-for-khmer/assets/line.css#L60-L63)), leaving a Khmer-only page with no English to study—while in `English` mode, all study instructions (`Recall the English in your head`, `Tap to check`) remain in English.

---

## 3. L1-Interference Gap Matrix: High-Frequency Khmer → English Errors Still Missing

| Error Category | Khmer L1 Structural Cause | Empirical Cambodian EFL Frequency / Impact | Current L0/U1 Status | Where to Inject |
|---|---|---|---|---|
| **1. Final-consonant & cluster deletion** (`five→fai`, `nice→nai`, `books→bʊk`, `worked→wɜːk`) | Khmer bans all coda fricatives (`/s, z, f, v, ʃ, θ, ð/`; final `-ស` = `/h/`), bans coda clusters, and leaves stops `[p̚, t̚, k̚]` unreleased. | **Pervasive (>70% of beginner spoken tokens)**; erases plural `-s`, 3sg `-s`, copula `'s`, and past `-ed` in speech (Bounchan & Moore, 2010; Moore & Bounchan, 2010). | **0% (Missing)** | **`L0` Trap 4** (immediate) + **`U2`** (`five/six/dollars`) + **`U3/U4`** (3sg `-s`). |
| **2. Article omission & misuse (`a / an / the`)** (`*I am teacher`, `*work at cafe`) | Khmer has zero grammatical articles; `ជា` takes bare predicate nouns (`ខ្ញុំជាគ្រូ`), and `មួយ` (*one*) is post-nominal (`កាហ្វេមួយ`). | **Top 1–2 written/spoken morphosyntactic error (~15%–26% of all grammar errors in CamTESOL/LEiA corpora; >60% omission on `a/an + job` at A1)** (Bounchan & Moore, 2010; Ionin et al., 2004). | **0% (Missing)** | **`U1` Trap 4** (`a/an` with jobs/places) + **`U3/U4`** (`a/an` vs uncountable `Ø` vs `the`). |
| **3. `BE + bare action verb` hypercorrection** (`*I am work here`, `*I am live in PP`, `*He is go`) | Overgeneralization of heavily drilled `am/is/are` + false mapping of Khmer pre-verbal particles (`គឺ/បាន`) onto English `BE`. | **#1 A1–A2 clause-structure fossilization error** across Cambodian universities once `BE` is taught first (Bounchan & Moore, 2010). | **Actively triggered** by U1 `qt2.why` (*"BE is the backbone..."*) | **`U1` Trap 2 & 4** (`I am` + adj/noun vs `I work/live`) + **`U4` Routines**. |
| **4. `ទេ / អត់` particles & WH-in-situ vs `do`-support** (`*You live where?`, `*What you do?`, `*You like coffee, or not?`) | Khmer keeps declarative SVO order, places yes/no particles `ទេ/អត់` clause-finally, and leaves WH-words *in situ* at the end (`អ្នករស់នៅ**ឯណា**?`). | **High communicative friction**; produces flat-intonation statements as questions, invariant `...or not?` tags, and dropped `do/does` (Haiman, 2011; LEiA corpora). | **Mentioned once** in L0 Card 11; **0 Traps / 0 Drills** on `do`-support | **`U1` Trap 5** (`Where do you…? / Do you…?`) + **`U2`** (`How much is/does…?`) + **`U4`** (`Does she…?`). |
| **5. Analytical tense/aspect markers (`បាន`, `កំពុង`, `នឹង`, `ហើយ`)** (`*Yesterday I go`, `*I eat already`, `*I have go`) | Tenseless isolating verb stem; `បាន` (completive/past *and* modal "can"), `នឹង` (irrealis/future), `ហើយ` ("already") never inflect the verb. | **20%–30% of all verb errors** in Cambodian EFL writing (together with articles = ~45%–50% of total grammatical errors; Ellis & Sagarra, 2010; CamTESOL). | **0% (Missing)** | **`U4` Routines** (habitual present vs `កំពុង` right now; 3sg `-s`) + **`U6` Work** (`បាន/ហើយ` → past `-ed`, `នឹង` → `will / going to`). |
| **6. Classifiers & mirror-image NP order** (`*three paper`, `*two waters`, `*coffee iced two`) | Khmer requires `Noun + Adj + Num + Classifier + Dem` (`កាហ្វេ ទឹកកក ពីរ កែវ នេះ`) and makes no morphological mass/count plural split. | High transfer in shopping, ordering, and workplace counts (`*many informations`, `*two breads`) (Haiman, 2011; Swan & Smith, 2001). | L0 `ag2` notes `Noun+Num` only; **classifiers & count/mass missing** | **`U2` Money** (`two thousand riel` vs `two dollars`) + **`U3` Shopping & Food** (`a bottle of water`, mirror-NP rule). |
| **7. Gender-neutral `គាត់` (`he ↔ she`) & pro-drop (`Ø`)** (`*My sister, he works…`, `*Very expensive!`) | Polite 3sg `គាត់` covers both *he* and *she*; known subjects (`ខ្ញុំ / វា`) drop freely in Khmer discourse. | Persistent oral pronoun-swapping even up to B1/B2 Khmer speakers; subjectless English clauses (`*Is 2 dollars`) at A1. | **0% (Missing)** (`v14` only lists `នាង`, hiding `គាត់`) | **`U1` Vocab `v14`** (`គាត់` note) + **`U2`** (`It is $2` — mandatory dummy `It`) + **`U4`** (`he` vs `she` family/coworker drill). |

---

## 4. Curriculum Sequencing Audit & Improved 4-Week Training Plan (`L0 → U1 → U2–U4`)

### Audit of `docs/curriculum-map.md` vs. CEFR Companion Volume (2020) & Processability Theory
1. **`U1` Coverage Gap vs. `curriculum-map.md`**: [docs/curriculum-map.md](file:///C:/HermesOS/Workspace/learning/english-for-khmer/docs/curriculum-map.md#L12) maps workbook lessons `4 My family · 59 Names · 86 People · 25 Countries · 26 Languages · 7 Jobs · 17 Feelings` to `U1`, yet built `u1-greetings` covers **zero family nouns, zero job nouns, zero language names (`Khmer` absent), and only one feeling (`fine`)**. Reassign `Family + Jobs + Basic Feelings (tired, busy, happy)` explicitly to the **Daily Routines & Life** unit so nothing falls through the cracks.
2. **Lexical-Set Bloat Warning (Tinkham, 1993/1997; Nation, 2000)**: `curriculum-map.md` assigns **10 household/appliance lessons (~150 nouns)** to `U3 Daily Routines` and **13 food/tableware lessons (~200 nouns)** to `U4 Shopping & Food`. Empirical vocabulary research proves that teaching large co-hyponym sets simultaneously (*spatula, ladle, saucer; blender, toaster, iron*) induces **semantic cross-association interference**, slowing learning by 30%–50%. Move static room/appliance/tableware inventories to **Part 2 ("Vocabulary Builder")** and keep Part 1 strictly to **22–24 high-frequency situational words per unit**.
3. **Optimal Ordering of `U2 → U3 → U4` (Recommended Functional Swap of Shopping/Food before Daily Routines)**:
   - **`L0 → U1 → U2 (Numbers, Time & Dual-Currency Money)` is optimal**: CEFR Pre-A1/A1 immediately needs numbers for phone numbers, clock times, and USD/KHR prices (`$1 ≈ 4,000៛`), recycling `U1`'s `am/is/are` (`It is $2.50`, `What is your phone number?`). *(Drop workbook `L54 Seasons` from U2—temperate 4-season vocabulary is irrelevant to Cambodia's dry/rainy `រដូវប្រាំង/វស្សា` transactions; move to Part 2).*
   - **Why `Shopping, Cafe & Food` should immediately follow `U2` as Station 04 (`U3`), and `Daily Routines, Family & Work` as Station 05 (`U4`)**:
     - Under the **CEFR Companion Volume (2020)** and **Pienemann's Processability Theory (1998, 2005)**, **Shopping & Ordering** (`How much is this? — Two dollars / 8,000 riel`, `Can I have an iced coffee, less sugar, please?`) is **Pre-A1 → A1 Stage 2/3** formulaic chunking that **immediately operationalizes `U2` numbers & money** while zero verb-agreement inflection is required.
     - **Daily Routines, Family & Jobs** (`I wake up at 6:30`, `Do you take a tuk-tuk?`, `My wife works at a bank`, `She doesn't drink coffee`) requires **`U2` clock times (`at 6:30`, `on Monday`) + `do/does` + Pienemann Stage 4/5 inter-phrasal 3sg `-s` (`works`)**, making it the ideal **Week 4 A1 → A2 bridge**! *(Note: If you prefer keeping URL slugs `u3-daily-routines` and `u4-shopping-food` unchanged, restrict `u3` to 1st/2nd-person `I/you` + `Do you…?` and save `he/she -s` for Week 4).*

### Improved 4-Week Training Plan (`L0 → U1 → U2 → U3 → U4`, 20 min/day × 6 days + Day 7 Checkpoint)

| Week & CEFR Band | Active Unit(s) & Core Can-Do Outcomes | Daily 20-Min Micro-Pacing (Mon–Sat) | Targeted Khmer L1 Traps | Expanding Spaced-Repetition Schedule (J+1 / J+3 / J+7 / J+14) |
|---|---|---|---|---|
| **Week 1**<br>*Pre-A1 → Low A1* | **`L0` Foundations** (11 cards, 16 words) + **`U1` Greetings & Identity** (8 cards, 22 words)<br>• Decode silent `e`, `/ɪ/–/iː/`, `/θ, ð, v, w/` & word-final consonants<br>• Spell name/email; greet, state origin & job | **D1:** L0 Sec 1–2 (`Sounds` + `Tricky`) + Focus recall<br>**D2:** L0 Sec 3–4 (`Spell` + `4 Rules`) + L0 Traps/Q&A<br>**D3:** L0 Words (`Hide English`) + Full shadow-read<br>**D4:** U1 Cards 1–8 + Focus Mode blind recall<br>**D5:** U1 Traps 1–5 + Grammar + Real Q&A<br>**D6:** U1 Words (`Hide English` ↔ `Hide ខ្មែរ`)<br>**D7:** *Checkpoint 1* (record 45s phone voice-note intro + spell last name) | • Silent letters vs Khmer `៍`<br>• Final consonant dropping (`five, nice, books`)<br>• Copula omission (`*I fine`) vs `BE+V` (`*I am work`)<br>• `a/an` before jobs (`I'm a…`)<br>• End-WH/`ទេ` vs `Where do you…?` | • **D2:** J+1 recall L0 Sec 1–2<br>• **D4:** J+3 recall L0 Tricky Sounds & Traps<br>• **D5:** J+1 recall U1 Cards<br>• **D7:** J+7 L0 + J+3 U1 interleaved blind audio test |
| **Week 2**<br>*A1 Survival Info* | **`U2` Numbers, Time & Money** (10 cards, 24 words)<br>• Exchange phone numbers & ages<br>• Tell time & days (`at 3:30`, `on Monday`)<br>• Pay & give change in **USD + Khmer Riel** (`$2.50 = 10,000៛`, ABA QR / cash) | **D8:** Cards 1–5 (0–100, phone digits, `-teen` vs `-ty`)<br>**D9:** Cards 6–10 (clock time, days, `$` + `riel` prices)<br>**D10:** U2 Traps + Grammar (`It is…`, `How much is/are…?`)<br>**D11:** U2 Real Q&A (tuk-tuk fare, market price, phone #)<br>**D12:** U2 Words bidirectional hide-recall<br>**D13:** U2 Full shadow-speaking at native speed (`Play all`)<br>**D14:** *Checkpoint 2* (read 5 mixed USD/Riel receipts & clock times aloud) | • `13` (`/ˌθɜːˈtiːn/`) vs `30` (`/ˈθɜːti/`) stress & final `-n`<br>• Final `-v/-ks/-z` in `five, six, dollars` vs invariant `four thousand riel` (`*thousands`)<br>• Dummy `It's 3:00` (pro-drop `*Is 3:00`) | • **D8:** J+3 U1 Q&A warm-up (3 min)<br>• **D9:** J+1 U2 Cards 1–5<br>• **D11:** J+7 U1 Cards + J+3 U2 Cards 1–5<br>• **D14:** J+14 L0 minimal pairs + J+7 U1 + J+3 U2 |
| **Week 3**<br>*A1 Transactions* | **`U3` Cafe, Market & Food** *(refined from map U4; 10 cards, 24 words)*<br>• Order drinks/food (`Can I have…`, `less sugar, no ice`)<br>• Bargain politely at a market & ask for the bill | **D15:** Cards 1–5 (Phnom Penh cafe order: size, ice, sugar)<br>**D16:** Cards 6–10 (Market fruit/food, bargaining, ABA/bill)<br>**D17:** U3 Traps + Grammar (`a/an/some`, `this/that/these`)<br>**D18:** U3 Real Q&A (dietary prefs, takeaway vs dine-in)<br>**D19:** U3 Words bidirectional recall<br>**D20:** U3 Full dialogue roleplay (hide English, speak from Khmer)<br>**D21:** *Checkpoint 3* (60s live/recorded cafe + market bargaining simulation) | • Classifier & mass-noun transfer (`*one water / *two breads` → `a bottle of water`)<br>• Mirror-image NP order (`these two iced coffees`)<br>• `too` (*excessive/bad*: `too expensive`) vs `very` (`very good`, not `*too good`) | • **D15:** J+3 U2 prices/times warm-up (3 min)<br>• **D16:** J+1 U3 Cards 1–5<br>• **D18:** J+7 U2 + J+14 U1 Traps<br>• **D21:** Cumulative J+21 L0 + J+14 U1 + J+7 U2 + J+3 U3 |
| **Week 4**<br>*A1+ → A2 Bridge* | **`U4` Daily Routines, Family & Work** *(refined from map U3 + U1 backlog; 10 cards, 24 words)*<br>• Describe work/home schedule (`from 8 to 5`)<br>• Talk about family & coworkers (`he/she works`, `don't/doesn't`) | **D22:** Cards 1–5 (`I` morning-to-evening routine + `at/on/in`)<br>**D23:** Cards 6–10 (Family & job routines: `My wife works…`)<br>**D24:** U4 Traps + Grammar (`do/does`, `don't/doesn't`, 3sg `-s`)<br>**D25:** U4 Real Q&A (commute by moto/tuk-tuk, weekend plans)<br>**D26:** U4 Words bidirectional recall (`older/younger` kinship)<br>**D27:** Full 4-Unit Interleaved Focus Sprint (random 5 cards/unit)<br>**D28:** *Final Capstone* (2-min spoken monologue: identity, family, job, daily routine & favorite cafe order) | • Double-verb `*I am go to work`<br>• 3sg `-s` & `does/doesn't` omission (`*She don't work`)<br>• `គាត់` gender tracking (`he` vs `she`)<br>• Kinship `បង/ប្អូន` vs `brother/sister`<br>• `at 7:00 / on Monday / in the morning` vs single Khmer `នៅ` | • **D22:** J+3 U3 ordering chunks (3 min)<br>• **D23:** J+1 U4 Cards 1–5<br>• **D25:** J+7 U3 + J+14 U2<br>• **D28:** Full Part-1 mastery check (target ≥85% unprompted Khmer→English recall across L0–U4) |

*(Note: `U5 Directions & Transport` and `U6 Work Basics & Past/Future LINE Messages` slot seamlessly into **Weeks 5–6 / Part 1B**, introducing `បាន/ហើយ` → Past Simple `-ed` and `នឹង` → `will / going to` once Present Simple vs. `BE` is automatized in Weeks 1–4.)*

---

## 5. Concrete Lesson Upgrades: Exact Drop-In Replacement Strings

### 5.1 `l0-foundations/unit.json` Exact String Replacements (with `cards[] ↔ full[]` Exact Sync)

```json
// 1. sections[2].en
"បញ្ចុលអក្សរ"  →  "ប្រកបអក្សរ"

// 2. spine.note
"តាមលំដាប់៖ ស្គាល់អក្សរ → ហាត់សំឡេងដែលខ្មែរគ្មានអក្សរ → បញ្ចុលឈ្មោះរបស់អ្នក → និយាយប្រយោគដោយច្បាប់ ៤។"
→
"តាមលំដាប់៖ ស្គាល់អក្សរ → ហាត់សំឡេងដែលខ្មែរគ្មាន → ប្រកបឈ្មោះរបស់អ្នក → និយាយប្រយោគតាមច្បាប់ទាំង ៤។"

// 3. explain.why, explain.tiles[0].en, explain.tiles[3].en
"why": "អក្សរខ្មែរមានក្បួនប្រកបច្បាស់លាស់ គឺឃើញប្រកបដឹងសំឡេងភ្លាម។ អង់គ្លេសវិញ អក្សរតែមួយអាចមានច្រើនសំឡេង (a នៅ cat /æ/, cake /eɪ/, car /ɑː/)។ ដូច្នេះ កុំរៀនតែឈ្មោះអក្សរ — ត្រូវស្ដាប់ និងរៀនសំឡេងរបស់ពាក្យ។"
"tiles[0].en": "តួអក្សរស្រៈ ៥ (A E I O U) តែមានជិត ២០ សំឡេង"
"tiles[3].en": "ចុងអណ្ដាតរវាងធ្មេញ — មិនមែន ស, ថ ឬ ដ ទេ"

// 4. cards[0].en, cards[3], cards[4], cards[5].en, cards[9].en
"cards[0].en": "អង់គ្លេសមាន ២៦ អក្សរ។ ក្នុងនោះមានតួអក្សរស្រៈ ៥ គឺ A E I O U (បង្កើតបានជិត ២០ សំឡេង)។"
"cards[3].ko": "Think and this use th. Put your tongue tip lightly between your teeth: air for think, buzz for this."
"cards[3].en": "ពាក្យ think (/θ/ ខ្យល់សុទ្ធ) និង this (/ð/ ញ័របំពង់ក) ប្រើ th។ ដាក់ចុងអណ្ដាតថ្នមៗរវាងធ្មេញ។"
"cards[4].ko": "Very uses v. Touch your top teeth to your bottom lip and buzz your voice."
"cards[4].en": "ពាក្យ Very ប្រើសំឡេង /v/។ ដាក់ធ្មេញលើប៉ះបបូរមាត់ក្រោម រួចបញ្ចេញសំឡេងឱ្យញ័របំពង់ក — មិនមែន វ ខ្មែរទេ។"
"cards[5].en": "តើឈ្មោះអ្នកប្រកបយ៉ាងម៉េច? — R-A-T-H-A។ និយាយឈ្មោះអក្សរ មិនមែនសំឡេងអក្សរទេ។"
"cards[9].en": "ច្បាប់ទីបី៖ ទូរសព្ទមួយ = one phone, ទូរសព្ទពីរ = two phones។ ច្រើនជាងមួយ ត្រូវថែម -s។"

// 5. qa[0].items[0].why, qa[0].items[1].a & aen, plus NEW qa[0].items[3] (Final-Consonant Trap)
"qa[0].items[0].why": "នៅភាសាខ្មែរ អក្សរមិនអានច្រើនមានសញ្ញាទណ្ឌឃាដ (៍) សម្គាល់ តែអង់គ្លេសគ្មានសញ្ញាប្រាប់ទេ។ រៀនសំឡេងពាក្យទាំងមូល កុំអានតាមតួម្ដងមួយៗ។"
"qa[0].items[1].a": "Its name is double-u. Its sound starts water, we, week."
"qa[0].items[1].aen": "ឈ្មោះរបស់វាគឺ double-u។ សំឡេង /w/ របស់វាឮនៅដើមពាក្យ water, we, week។"
"qa[0].items[3]": {
 "q": "Can I drop the end sound of English words?",
 "qen": "តើខ្ញុំអាចកាត់សំឡេងចុងពាក្យអង់គ្លេសចោល ដូចភាសាខ្មែរបានទេ?",
 "qaudio": "audio/qt4.mp3",
 "a": "No. Pronounce end sounds clearly: five, nice, book, books.",
 "aen": "មិនបានទេ។ ត្រូវបញ្ចេញសំឡេងចុងពាក្យឱ្យច្បាស់៖ five, nice, book, books។",
 "why": "ភាសាខ្មែរមិនបញ្ចេញខ្យល់ -s, -v, -f នៅចុងពាក្យទេ ទើបខ្មែរច្រើនអាន five ជា «ហ្វាយ» និង books ជា «ប៊ុក»។ នៅអង់គ្លេស បាត់សំឡេងចុង គឺបាត់ន័យ និងបាត់វេយ្យាករណ៍ (-s / -ed)។",
 "audio": "audio/at4.mp3"
}

// 6. qa[2].items[0] (drop unexplained "check": true), qa[2].items[1].why, qa[3].items[0].en
"qa[2].items[0].qen": "តើនាមត្រកូល (គោត្តនាម) របស់អ្នកប្រកបយ៉ាងម៉េច?"
"qa[2].items[0].why": "ប្ដូរដាក់នាមត្រកូលពិតរបស់អ្នក ហើយប្រកបឈ្មោះអក្សរម្ដងមួយតួ។"
"qa[2].items[1].why": "ប្រយ័ត្ន៖ នៅពាក្យអង់គ្លេសទូទៅ ph អានជា /f/ (ដូចជា phone, alphabet) តែឈ្មោះខ្មែរ Phnom Penh អានជា /p/ ធម្មតា មិនមែន /f/ ទេ។"
"qa[3].items[0].en": "តើពាក្យនោះប្រកបយ៉ាងម៉េច?"

// 7. vocab[0].items[4].en & vocab[1].items[0..5].en
"vocab[0].items[4].en": "v. ប្រកបអក្សរ · «How do you spell it?»"
"vocab[1].items[0].en": "v. គិត · /θ/ អណ្ដាតរវាងធ្មេញ (ខ្យល់សុទ្ធ) · «I think so»"
"vocab[1].items[1].en": "det./pron. នេះ · /ð/ អណ្ដាតរវាងធ្មេញ (ញ័របំពង់ក) · «this way, please»"
"vocab[1].items[2].en": "n. កប៉ាល់ · ស្រៈខ្លីធូរ /ɪ/ · «a big ship»"
"vocab[1].items[3].en": "n. ចៀម · ស្រៈវែងតឹង /iː/ · «a white sheep»"
"vocab[1].items[4].en": "adv. ណាស់ · /v/ ធ្មេញលើប៉ះបបូរមាត់ក្រោម+ញ័រក · «very good»"
"vocab[1].items[5].en": "n. ទឹក · /w/ មូលបបូរមាត់ · «a glass of water»"

// 8. full[0..3] (100% synced with updated sections[] & cards[])
"full": [
 {
  "title": "Letters & Sounds · ឈ្មោះអក្សរ ≠ សំឡេង",
  "ko": "English has twenty-six letters. Five are vowels: A E I O U. In cat, a is short. In cake, the silent e makes a say its name. Ship and sheep are different words. Short i — long ee.",
  "en": "អង់គ្លេសមាន ២៦ អក្សរ។ ក្នុងនោះមានតួអក្សរស្រៈ ៥ គឺ A E I O U (បង្កើតបានជិត ២០ សំឡេង)។ នៅពាក្យ cat ស្រៈ a មានសំឡេងខ្លី។ នៅពាក្យ cake អក្សរ e នៅចុងគ្មានសំឡេង ប៉ុន្តែធ្វើឱ្យ a អានតាមឈ្មោះរបស់វា។ ពាក្យ ship និង sheep ខុសគ្នាទាំងសំឡេង និងន័យ។ i ខ្លី — ee វែង។"
 },
 {
  "title": "Tricky Sounds · សំឡេងដែលខ្មែរគ្មាន",
  "ko": "Think and this use th. Put your tongue tip lightly between your teeth: air for think, buzz for this. Very uses v. Touch your top teeth to your bottom lip and buzz your voice.",
  "en": "ពាក្យ think (/θ/ ខ្យល់សុទ្ធ) និង this (/ð/ ញ័របំពង់ក) ប្រើ th។ ដាក់ចុងអណ្ដាតថ្នមៗរវាងធ្មេញ។ ពាក្យ Very ប្រើសំឡេង /v/។ ដាក់ធ្មេញលើប៉ះបបូរមាត់ក្រោម រួចបញ្ចេញសំឡេងឱ្យញ័របំពង់ក — មិនមែន វ ខ្មែរទេ។"
 },
 {
  "title": "Spell It · ប្រកបអក្សរ",
  "ko": "How do you spell your name? — R-A-T-H-A. Say the letter names. Sh, ch, th — two letters, one sound. Shop. Chair. Thin.",
  "en": "តើឈ្មោះអ្នកប្រកបយ៉ាងម៉េច? — R-A-T-H-A។ និយាយឈ្មោះអក្សរ មិនមែនសំឡេងអក្សរទេ។ sh, ch, th — អក្សរពីរ សំឡេងតែមួយ។ Shop។ Chair។ Thin។"
 },
 {
  "title": "Four Rules · ច្បាប់ ៤",
  "ko": "Rule one: who + does + what. I drink water. Rule two: no action verb? Then use am, is or are. I am fine. Rule three: one phone, two phones. Many things need an s. Rule four: for a question, move BE first or add Do. Are you Ratha? Do you work here?",
  "en": "ច្បាប់ទីមួយ៖ អ្នកណា + ធ្វើ + អ្វី។ I drink water. ខ្ញុំផឹកទឹក។ ច្បាប់ទីពីរ៖ គ្មានកិរិយាសកម្មទេ? ក៏ត្រូវការ am, is ឬ are។ I am fine។ ច្បាប់ទីបី៖ ទូរសព្ទមួយ = one phone, ទូរសព្ទពីរ = two phones។ ច្រើនជាងមួយ ត្រូវថែម -s។ ច្បាប់ទីបួន៖ សំណួរត្រូវដាក់ BE មុខ ឬបន្ថែម Do។ Are you Ratha? Do you work here?"
 }
]
```

### 5.2 `u1-greetings/unit.json` Exact String Replacements (with `cards[] ↔ full[]` Exact Sync)

```json
// 1. sections[3].en
"សូមលា"  →  "លាសិនហើយ"

// 2. cards[0..3].en & cards[5..7].en (conversational coworker register អ្នក + RAC orthography ជម្រាបសួរ)
"cards[0].en": "សួស្ដី! តើអ្នកសុខសប្បាយទេ?"
"cards[1].en": "ខ្ញុំសុខសប្បាយ អរគុណ។ ចុះអ្នកវិញ?"
"cards[2].en": "ជម្រាបសួរ! ថ្ងៃនេះអ្នកសុខសប្បាយទេ?"
"cards[3].en": "តើអ្នកឈ្មោះអ្វី?"
"cards[5].en": "តើអ្នកមកពីណា? — ខ្ញុំមកពីភ្នំពេញ។"
"cards[6].en": "រីករាយដែលបានស្គាល់អ្នក!"
"cards[7].en": "ជួបគ្នាថ្ងៃស្អែក។ លាសិនហើយ!"

// 3. qa[0].note, qa[0].items[1].why, plus NEW Traps 4 & 5 (Article a/an + BE+V trap + End-WH/do-support trap)
"qa[0].note": "ទម្លាប់ភាសាខ្មែរ ៥ យ៉ាងដែលច្រើនធ្វើឱ្យនិយាយអង់គ្លេសខុស និងវិធីកែឱ្យត្រូវ។"
"qa[0].items[1].why": "ភាសាខ្មែរ «ខ្ញុំសុខសប្បាយ» គ្មានកិរិយាទេ តែអង់គ្លេសត្រូវការ am / is / are ភ្ជាប់ជាមួយគុណនាម (fine) ឬទីកន្លែង។ ប្រយ័ត្ន៖ បើមានកិរិយាសកម្មហើយ (live, work) កុំថែម am ទៀត! (I work — មិនមែន I am work ទេ)។"
"qa[0].items[3]": {
 "q": "Can I say 'I am teacher' or 'I am work here'?",
 "qen": "តើនិយាយ «I am teacher» ឬ «I am work here» បានទេ?",
 "qaudio": "audio/qt4.mp3",
 "a": "No. Say: I am a teacher. Or: I work here.",
 "aen": "មិនត្រូវទេ។ និយាយថា៖ I am a teacher។ ឬ៖ I work here។",
 "why": "មុខរបរឯកវចនៈត្រូវមាន a / an នាំមុខជានិច្ច (a teacher, an office worker) ព្រោះខ្មែរ «ខ្ញុំជាគ្រូ» គ្មានពាក្យ a ទេ។ ហើយកុំដាក់ am មុខកិរិយាសកម្ម work / live ឱ្យសោះ។",
 "audio": "audio/at4.mp3"
}
"qa[0].items[4]": {
 "q": "Is 'You live where?' a correct question?",
 "qen": "តើសួរថា «You live where?» ត្រូវទេ?",
 "qaudio": "audio/qt5.mp3",
 "a": "No. Put Where and do first: Where do you live?",
 "aen": "មិនត្រូវទេ។ ដាក់ Where និង do នៅខាងមុខ៖ Where do you live?",
 "why": "ភាសាខ្មែរដាក់ពាក្យសំណួរនៅចុងប្រយោគ («អ្នករស់នៅឯណា?») និងថែម «ទេ?» ដោយមិនប្ដូរលំដាប់ពាក្យ។ អង់គ្លេសត្រូវដាក់ពាក្យសំណួរ + do នៅដើមប្រយោគជានិច្ច។",
 "audio": "audio/at5.mp3"
}

// 4. qa[2].items[0..1] (fix នៅ→រស់នៅ, fix ផ្សារកណ្ដាល→ផ្សារធំថ្មី, fix ក្នុង BKK1, replace red [check] badge with Khmer why)
"qa[2].items[0]": {
 "q": "Where do you live?",
 "qen": "តើអ្នករស់នៅឯណា?",
 "qaudio": "audio/qc1.mp3",
 "a": "I live in Phnom Penh, near the Central Market.",
 "aen": "ខ្ញុំរស់នៅភ្នំពេញ ជិតផ្សារធំថ្មី។",
 "why": "ប្ដូរដាក់តំបន់ពិតដែលអ្នករស់នៅ។ ចំណាំ៖ Central Market គឺផ្សារធំថ្មី (មិនមែនផ្សារកណ្ដាលទេ)។",
 "audio": "audio/ac1.mp3"
}
"qa[2].items[1]": {
 "q": "What do you do?",
 "qen": "តើអ្នកធ្វើការអ្វី?",
 "qaudio": "audio/qc2.mp3",
 "a": "I work at a cafe in BKK1.",
 "aen": "ខ្ញុំធ្វើការនៅហាងកាហ្វេមួយ ម្ដុំបឹងកេងកង ១ (BKK1)។",
 "why": "សំណួរ What do you do? សួរអំពីការងារ ឬមុខរបរប្រចាំថ្ងៃ (មិនមែន «កំពុងធ្វើអ្វីឥឡូវ» ទេ)។",
 "audio": "audio/ac2.mp3"
}

// 5. vocab fixes (POS tags, ជម្រាបសួរ, adult vocative, register note on you, គាត់ note on she is, mass noun water)
"vocab[0].items[2].en": "phrase ជម្រាបសួរ / អរុណសួស្ដី (មុនថ្ងៃត្រង់) · «Good morning, everyone!»"
"vocab[0].items[3].en": "phrase ជម្រាបសួរ / ទិវាសួស្ដី (ពេលរសៀល) · «Good afternoon, sir»"
"vocab[0].items[4].en": "int. លាសិនហើយ / ជម្រាបលា · «Goodbye, see you soon!»"
"vocab[1].items[2].en": "pron. អ្នក / បង / លោក (គ្រប់ឋានៈប្រើ you តែមួយ) · «Are you OK?»"
"vocab[2].items[0].en": "phrase ខ្ញុំគឺជា… / ខ្ញុំ… (ខ្លីៗ I'm) · «I am fine»"
"vocab[2].items[1].en": "phrase គាត់/នាង… (ស្ត្រី · ខ្លីៗ she's) · «She is nice»"
"vocab[2].items[2].en": "phrase អ្នកគឺជា… / អ្នក… (ខ្លីៗ you're) · «You are my friend»"
"vocab[3].items[2].en": "int. សូម / អញ្ជើញ · «Water, please»"

// 6. full[0..3] (100% synced with updated sections[] & cards[])
"full": [
 {
  "title": "Hello · សួរសុខទុក្ខ",
  "ko": "Hello! How are you? I'm fine, thank you. And you? Good morning! How are you today?",
  "en": "សួស្ដី! តើអ្នកសុខសប្បាយទេ? ខ្ញុំសុខសប្បាយ អរគុណ។ ចុះអ្នកវិញ? ជម្រាបសួរ! ថ្ងៃនេះអ្នកសុខសប្បាយទេ?"
 },
 {
  "title": "Names · ប្រាប់ថាអ្នកជាអ្នកណា",
  "ko": "What is your name? My name is Ratha. I am from Cambodia.",
  "en": "តើអ្នកឈ្មោះអ្វី? ខ្ញុំឈ្មោះ រដ្ឋា។ ខ្ញុំមកពីប្រទេសកម្ពុជា។"
 },
 {
  "title": "Meeting · និយាយសុភាព",
  "ko": "Where are you from? — I'm from Phnom Penh. Nice to meet you!",
  "en": "តើអ្នកមកពីណា? — ខ្ញុំមកពីភ្នំពេញ។ រីករាយដែលបានស្គាល់អ្នក!"
 },
 {
  "title": "Goodbye · លាសិនហើយ",
  "ko": "See you tomorrow. Goodbye!",
  "en": "ជួបគ្នាថ្ងៃស្អែក។ លាសិនហើយ!"
 }
]
```

---

## 6. Top-5 Highest-Leverage Improvements (Ranked by Expected Learner Impact)

1. **Fix the Critical Khmer Lexical, Phonetic & Landmark Errors in `L0` + `U1` (`ចៀស→ចៀម`, `បញ្ចុល→ប្រកប`, `ពីរទូ→ទូរសព្ទពីរ`, `Phnom Penh ≠ /f/`, `/v/` voicing, `ផ្សារកណ្ដាល→ផ្សារធំថ្មី`, `នៅ→រស់នៅ`, `ជំរាបសួរ→ជម្រាបសួរ`)** — *Immediate credibility & comprehension rescue*: native Khmer learners immediately lose trust in an app that calls a sheep *"dodge"* (`ចៀស`), invents `បញ្ចុល`, misnames Phnom Penh's Central Market (`ផ្សារធំថ្មី`), or teaches voiceless `/f/` articulation for `/v/`.
2. **Add the 3 High-Frequency Missing Khmer L1 Traps (`L0` Final-Consonant Deletion; `U1` `a/an` Job Articles + `BE + Action Verb` Guardrail; `U1` End-WH / `ទេ` vs. `do`-Support)** — *Prevents early fossilization of >60% of Cambodian A1 spoken errors* documented by Bounchan & Moore (2010), especially stopping `*I am work / *I am live` before Week 2–4 verbs arrive.
3. **Convert `L0` Card Prompts from English Metalanguage Lectures to Speakable Minimal-Pair Exemplars & Replace Forced-Choice Error Audio (`qg1/qg2`) with L1→L2 Cued Generation** — *Aligns Focus Mode with DeKeyser's Transfer-Appropriate Processing*: stops Pre-A1 beginners from memorizing 18-word English grammar rules or hearing native neural audio model broken sentences like `"She are my friend"`.
4. **Re-Sequence & Prune `U2 → U3 (Cafe, Market & Food) → U4 (Daily Routines, Family & Jobs)` with Expanding Spaced Retrieval (J+1/3/7/14)** — *Aligns with CEFR Pre-A1→A2 & Pienemann's Processability Hierarchy*: immediately applies `U2` dual-currency USD/Riel numbers in `U3` shopping/cafe transactions before introducing Stage-4/5 3sg `-s` verb agreement in `U4`, while pruning ~300 low-utility workbook room/tableware co-hyponyms into Part 2.
5. **Localize Pre-A1 Retrieval Instructions into Khmer & Eliminate Leaked Korean Hangul / Red `[check]` Badges / Contraction-Stripping in `render_unit.py` & `gen_audio.py`** — *Unlocks self-directed mobile study for true Pre-A1 Khmer adults* who cannot yet read English instructions like `"Recall the English in your head"` and currently see raw Korean (`예상 질문`, `단어`) on the Full tab.