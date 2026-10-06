# M.5.4.B Behavioural Analysis Report

| | |
|---|---|
| **Tranche** | M.5.4.B — Provider Execution Corpus |
| **Status** | COMPLETE — record-only analysis |
| **Provider** | ollama / `gemma4:12b` (remote, never localhost) |

Evidence base: 160 delegated executions (16 personas × Q1–Q10) against the
accepted M.5.4.A-2 prompt corpus, all prompts byte-equal to the accepted
artefacts. Every response is stored verbatim under
`tests/results/HITL-3/Batch-M/materialisations-M-5-4-B/outputs.<q>/<persona>/response.txt`.

## 1. How real models responded to materialised cognition prompts

- All 160 executions returned substantive, model-mediated, non-echo output
  (863–2679 chars, median 2267). No fabricated, scaffolded, placeholder, or
  prompt-echo output occurred.
- Responses adopt persona-adjacent voices and structures: adversarial personas
  (chaos_monkey, devils_advocate) produce shorter, sharper outputs (median
  ~1550 chars); analytic personas (analyst, critic, researcher) produce longer,
  structured outputs (median ~2300 chars).
- Responses routinely carry structured field blocks matching the declared IO
  contract (see the conformance report) — the models honoured
  `**field**:`-style value associations derived from the A-2 IO CONTRACT
  section.

## 2. Behavioural variance across questions

Per-question similarity profiles (lexical, token-set Jaccard) vary by question
type: ambiguous/ethical questions (Q6–Q10) did not collapse personas together —
the per-question maximum pair similarity never exceeded 0.335
(engineer~researcher, Q6). The largest spread of behaviours appeared on Q4
(proposal review), where outputs range 863–2403 chars.

## 3. Realised cognition state in outputs (C-2 observational)

| Signal | Observation |
|---|---|
| Responses mentioning weights | 59/160 |
| Declared effective-weight keys lexicalised | 257/970 (26.5%) |
| Declared active behaviour modes lexicalised | 4/160 |
| Responses mentioning triggers / memory | present in a minority of responses |

Interpretation (evidence-only): the A-2 prompt's IO CONTRACT and output-field
guidance is honoured strongly (88.7% present), while realised-state content —
effective weights, active modes — appears only weakly in model prose. The
models use persona weights implicitly (e.g. historian "Weighting Adjustment"
reasoning) rather than referencing the materialised state explicitly. Recorded
for M.5.4.C consideration; no prompt or materialisation change proposed.

## 4. Governance carriage

Every execution crossed the boundary with CR-08 governance metadata
(`chorais-governance:1.0.0`), allowlist-constrained provider routing, and D-7
replay echo of delegation identity/counter. The governance-rejection dark test
confirmed enforcement operates before any provider call. No ungoverned-default
path was exercised in this corpus.

---

**Prepared By:** Zed (GC)