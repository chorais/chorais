# ECOS-CON-DIS-01
## Discovery Reconciliation Record — ECOS Discovery/Query Surfaces vs ADR-0156 Discovery Doctrine

> Tranche: ECOS-F:POST-7-RESTART · Commission: RESTART-ECOS-01 · Phase 4
> Date: 2026-11-27
> **RECONCILIATION RECORD — CLASSIFY · MAP · TRACE · ROUTE ONLY.**
> This record changes no behaviour, amends no ADR, constructs no discovery
> runtime, and implements nothing. Where layer classification is genuinely
> undecidable from recorded evidence, it is marked UNDECIDABLE and routed —
> not asserted.

---

## 1. Concern

`internal/discovery` and `internal/query` exist in the Lattice estate from
ECOS-F:6 (CP-3, M-4) and are in active use by the demonstration fabric.
ADR-0156 (Discovery, adopted corpus) separates discovery from admission and
the RA estates **deliberately realise no discovery runtime** — a recorded
exclusion, not an omission (RA-CLOSURE-REVIEW §5; RBRIEF §3 #11/#12). The
vocabulary collision ("discovery") invites accidental coupling exactly where
ADR-0156 §D-1 prohibits discovery from acting. This record classifies the
existing surfaces against ADR-0156's layer model.

## 2. Surfaces as realised (no reinterpretation)

| Surface | Realised posture | Locator |
|---|---|---|
| `internal/discovery` (Lattice) | ECOS-F:6:2 package — discovery over the realised registry/knowledge estate; candidate production for downstream consumers; doctrine in force at ECOS-F:6 closure: Discovery Never Grants | ECOS-F:6 records; Tranche-6 directory |
| `internal/query` (Lattice) | ECOS-F:6:3 package — query evaluation; Query Never Grants; M-4 Discoverable & Queryable | same |
| Demo consumption | The Alpha Demo fabric exercises discovery/query as read paths over the knowledge estate | AD-REV §2.1 (demo surfaces live, demonstration-grade) |
| ADR-0156 layer model | Discovery separated from admission (D-1); discovery produces candidate knowledge; visibility substrate consumed, never constructed (D-5); expression grammar routed to future authority acts (D-5/D-10); discovery never selects, never consults authority, never invokes capability | ADR-0156 D-1/D-5/D-10 |
| RA estate posture | No discovery runtime realised in the RA estates; discovery separation doctrine adopted at corpus level | CHO-FINAL §4 F-CHO-FINAL-6; RA-CLOSURE-REVIEW §5 |

## 3. Layer classification (evidence-bounded)

| Existing surface | ADR-0156 classification | Confidence | Basis |
|---|---|---|---|
| `internal/discovery` candidate production | Registry-side discovery substrate — **compatible with** the ADR-0156 discovery layer's prohibitions (produces candidates; does not grant) | HIGH (behavioural) | Certified behaviour at ECOS-F:6: Discovery Never Grants enforced; no grant paths |
| `internal/query` evaluation | Query layer — distinct from discovery under ADR-0156's separation; compatible (Query Never Grants) | HIGH (behavioural) | CP-3 certification; M-4 |
| Whether `internal/discovery` realises ADR-0156's *expression* layer | **UNDECIDABLE from recorded evidence** — the ECOS-F:6 surface predates the corpus and its expression semantics were not certified against ADR-0156 D-5 grammar concepts | — | Layer question routed below (R-2) |
| Whether visibility-substrate consumption in the ECOS-F:6 surfaces matches ADR-0156 D-5 consumption semantics | **UNDECIDABLE from recorded evidence** | — | Routed below (R-3) |

No equivalence between the ECOS-F:6 surfaces and the ADR-0156 layer model
is asserted beyond the behavioural prohibitions above.

## 4. Deltas and their disposition

| # | Delta | Disposition |
|---|---|---|
| D1 | The corpus deliberately unrealises a discovery runtime while ECOS-F:6 surfaces exist and are consumed | **No conflict.** ADR-0156 is a separation *doctrine*, not a runtime mandate; the exclusion in the RA estates is about RA scope, not about prohibiting the existing certified surfaces. Recorded as **conformant-by-absence** (D-CON-1 CR-9) — nothing in the corpus is contradicted by their existence |
| D2 | Vocabulary collision invites accidental coupling | **Route.** Classification discipline for successor charters: any work touching discovery must first classify every touched surface against ADR-0156's layer model using this record's vocabulary ("registry-side discovery substrate" vs "discovery layer under ADR-0156"), and must not extend `internal/discovery` into ADR-0156 layer semantics without a fresh commission tracing to D-CON-1 |
| D3 | Expression grammar/visibility-policy grammar not realised in corpus | **Routed already** (ADR-0156 D-10) — grammar construction remains excluded from all ECOS successor tranches (see TRANCHE-REFORMULATION-01 non-objectives) |
| D4 | Q1 (loader/discovery security-gate naming) is an open RA-routed stream | **External stream confirmed** — owned by no ECOS tranche; see SUCCESSOR-BOUNDARY-REVIEW-01 |

## 5. Routed concerns

- **R-2:** whether the ECOS-F:6 discovery surface realises any ADR-0156
  expression-layer semantics — UNDECIDABLE here; requires either a
  targeted conformance exercise (a Realisation Activity, authority-
  commissionable) or an authority ruling that the classification question
  is moot for ECOS successor scope. Routed to the Authority decision
  package (AUTHORITY-RECOMMENDATION-PACKAGE-01 §5).
- **R-3:** visibility-substrate consumption semantics equivalence — same
  routing as R-2.

## 6. Governance conclusion

The ECOS-F:6 discovery/query surfaces and ADR-0156 discovery doctrine are
**layer-compatible with recorded prohibitions intact** (Discovery Never
Grants; Query Never Grants; Visibility Evaluated At Access — all three
ECOS doctrines align with the corpus). Two layer-classification questions
are genuinely undecidable from recorded evidence and are routed, not
resolved. No discovery runtime is constructed, no grammar is created, and
no behaviour changes.

*End of ECOS-CON-DIS-01.*
