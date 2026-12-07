# BR-D3 — Candidate Necessity Analysis

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-REVIEW-01 (COMMISSIONED) — BR-1 -->
<!-- Review executor session; no authority act is created by this pack. Awaiting Authority disposition. -->
<!-- Sequencing note: dispositioned by AC conclusions (AC-D1, AC-D2 BR-1, AC-D3). -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION

---

## 1. Answer to BR-1 (Must every signal produce a Candidate?)

**No — definitively.** Candidacy is necessary for exactly one purpose: placing a **knowledge-plane proposition** before governance. It is neither necessary nor lawful for outcomes that never load the knowledge plane.

## 2. When candidacy is necessary

A Candidate outcome is necessary iff all three hold:

1. **Knowledge-plane relevance** — the outcome proposes a change to, or evaluation of, durable knowledge (Assertions, Relationships, Engrams, Confidence, Trust, Maturity);
2. **Family permission** — the signal's family permits candidacy (AC-D3 §2);
3. **No closed rule already decides it** — where a ratified closed set resolves the matter without a decision (SCR-9-2 record-only resolutions), candidacy is not merely unnecessary but outside the permitted set.

## 3. When candidacy is prohibited (not merely unnecessary)

| Family | Prohibition | Independent ground |
|---|---|---|
| F-5 Runtime | No candidacy | Category error — runtime concerns escalate by new stimulus |
| F-7 Discovery | No candidacy | Admissibility purity — DP-2=A; ADR-0131 |
| F-8 Replay | No candidacy | Side-effect-freedom — G-R1..G-R12; ADDENDUM-05 §7 |

Three independent doctrinal grounds for the same prohibition mark it as architectural (AC-D3 §3.3).

## 4. Volume reality check

By count of reviewed flows and counterexamples (AC-D1, AC-D2), the large majority of behavioural outcomes by volume are Observational or Operational. Candidacy is the minority pathway — the one that matters most for the estate's purpose ("Understanding creates candidates. Governance decides. Lattice persists. Knowledge emerges.", DG-04 header), which is precisely why it must stay scarce, doctrine-granted, and family-bounded rather than universal.

## 5. Consequence for WS-E

- **Review family (F-4)** is the one family where candidacy is *required* per signal (recorded de-duplication aside) — this is WS-E's evolution engine core and it is unchanged.
- Candidate **machinery** remains Core WS-E (AC-D6 §3); what changes is that candidacy is recognised as the specialised branch, not the default expectation of every handler.

*End of BR-D3.*
