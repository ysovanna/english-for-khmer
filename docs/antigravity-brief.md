# Antigravity Deep-Check Brief (via Orca bridge)

**Target:** `C:/HermesOS/Workspace/learning/english-for-khmer` · live at https://ysovanna.github.io/english-for-khmer/
**Mode:** READ-ONLY analysis + improvement report. No file edits; main branch is protected by Hermes gate.

## Mission
Frontier-model double-check of L0 Foundations + U1 Greetings (`l0-foundations/unit.json`, `u1-greetings/unit.json`) for a CEFR Pre-A1→A2 English course taught to native Khmer speakers, with deeper research than the two prior review rounds (@default profile) could do.

## What was already verified (do not redo)
- Round 1 (t_ab1cd22e): 8 majors + ~14 minors — grammar, Khmer naturalness, Khmer-first compliance. All fixed.
- Round 2 (t_5435080d): rename artifacts (Ratha/រដ្ឋា), ស្រៈ term, full[]↔cards exact-match, audio mtime forensics. All fixed.

## Where frontier research adds value
1. **Pedagogy**: does the PPP loop + retrieval structure match current SLI research for Khmer-L1 adults? Cite sources (e.g., ERP-Next / language-teaching research, contrastive-analysis literature on Khmer→English learner errors).
2. **L1-interference coverage**: which high-frequency Khmer→English error categories are still MISSING from traps? (tense/aspect markers បាន/នឹង, classifier & measure-word transfer, question particles ទេ vs do-support, article omission frequency data, final-consonant deletion in Cambodian English varieties.)
3. **Content accuracy audit**: every phonetic claim (IPA), every Khmer gloss nuance (register: លោកអ្នក/អ្នក/bong), collocation naturalness — with citations where doubtful.
4. **Curriculum sequencing**: against the mapped PDF syllabus (docs/curriculum-map.md) and CEFR can-do statements — is L0→U1→next-units order optimal? Propose U2–U4 refinements with rationale.

## Output format
Post findings as reply: `file | path | severity | problem → proposed fix (exact strings) | source`. End with top-5 highest-leverage improvements ranked by expected learner impact.

## Dispatch mechanics (when bridge is live)
```bash
OB_GOAL="$(cat docs/antigravity-brief.md)" OB_AGENT="antigravity" \
  python ~/AppData/Local/hermes/profiles/orca-bridge/skills/orca-bridge/scripts/orca_bridge_task.py
```
(Exact agent name comes from the bridge catalog `GET /v1/agents`; confirm before dispatch.)
