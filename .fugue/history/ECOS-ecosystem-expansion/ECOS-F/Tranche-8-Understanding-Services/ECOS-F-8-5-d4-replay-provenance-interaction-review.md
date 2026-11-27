# ECOS-F:8:5 — D-4 Replay–Provenance Interaction Review

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q4 (replay × provenance carriage) by
> consuming **DP-5-2** and demonstrating **CR-5 preservation** under
> replay. It constructs no runtime replay machinery and no
> implementation; it amends no provenance doctrine, no trust doctrine,
> no ADR-0157 semantics, no replay obligation, and no B-1..B-5 rule; it
> persists no trust verdict and introduces no trust state or propagation
> (commission §7). DP-5-2 is consumed exactly as adopted
> (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-7) — cited, never reinterpreted.
> Semantic-only specification: no serialisation format is adopted
> (ADR-0157 D-11; routed concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q4** — "How does replay interact with provenance carriage? Consume
DP-5-2 and demonstrate CR-5 preservation" (commission §5 Q4, L148–158).
Acceptance criteria served: **AC-8-5-4** (replay preserves provenance
monotonicity), **AC-8-5-2** (equivalence, provenance half), **C-5**
(fail-closed posture at the provenance layer).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| RP-2 | Replay shall reproduce provenance | Commission §4 L96–99 |
| DP-5-2 (a/b/c/d) | PR-3/PR-4 fully pinned (a); PR-2 establishes what deterministic production is re-executed (b); PR-1..PR-6 answerable at replay-time use points — evaluability, not trust (c); CR-5 append-only lineage — replay must not rewrite provenance to make re-execution succeed (d) | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 DP-5-2 |
| :8:1 D-3 | Carriage shape (PR-1..PR-6 floor), extension rules ("Replay pins are provenance"), monotonicity rules ("Replay re-derives, never rewrites"), failure conditions | `ECOS-F-8-1-d3-provenance-carriage-specification.md` §1–§4 |
| :8:4 D-2/D-3 | PR-1..PR-6 carriage model and monotonicity verification (accepted) | `ECOS-F-8-4-d2/d3-*.md` |
| INV-8-7/8-9/8-10/8-21 | Append-only chains; unanswerable element → FF-9 (admission **or replay**); read-only consumption; fully pinned replay inputs | :8:1 D-6 I-B, I-E |
| ADR-0157 D-5 (via :8:7 D-2 §2) | Carriage floor establishes **evaluability**, not acceptance, authority or trust; verdicts/grants/interpretations/decisions MUST NOT travel as provenance | consumed via `ECOS-F-8-7-d2-trust-consumption-specification.md` §2 |

## 3. Replay inputs are exactly the pinned carriage set (DP-5-2)

Replay's provenance interaction begins with the closing obligation of
DP-5-2: **replay inputs are exactly the pinned carriage set; any
unpinable input fails closed**. Element by element:

| Element | Replay role | DP trace |
|---|---|---|
| PR-1 Authority Origin | Carried read-only; identifies the producing authority whose Event is re-executed | DP-5-2-c |
| PR-2 Authority Domain | Carried read-only; the ECOS-governed domain behind the namespace declaration | DP-5-2-c |
| PR-3 Lineage | **Fully pinned replay input**: production→admission→identity lineage re-establishes the deterministic production being re-executed | DP-5-2-a (with PR-4); DP-5-2-b (PR-2 = construction lineage) |
| PR-4 Evidence | **Fully pinned replay input**: source-knowledge references and producing-event evidence consumed read-only during re-execution | DP-5-2-a |
| PR-5 Delegation | Carried read-only; no delegation relationship exists or is created by replay (RC-5 posture, :8:1 D-3) | DP-5-2-c |
| PR-6 Integrity Context | Canonical production digest + canonical input digests — the comparison anchors for byte-identity (D-2 §8) and the certification identity (D-2 §3.4) | DP-5-2-a; R-5 |

No replay-required input may arrive from outside this set. An ambient,
unpinned input is not "extra information" — it is a replay refusal
(INV-8-23; D-6 FM-1).

## 4. Byte-identity covers artefact + provenance carriage (RP-2)

INV-8-22 fixes the reproduction claim: re-execution with pinned inputs
produces "a byte-identical artefact (same content, same provenance chain
structure, same identity semantics)". Replay therefore reproduces the
**provenance carriage** — the chain's element structure, classes and
digests — as part of the byte-identity surface (D-2 §4). What replay
does *not* reproduce is any trust verdict: verdicts are not artefact
content, never travelled as provenance (ADR-0157 D-5 MUST-NOT-travel;
INV-8-8), and are not on the byte-identity surface (DP-5-3 determinism
boundary). The determinism claim is thus complete without ever
smuggling trust state into it.

## 5. CR-5 preservation under replay (demonstrated at specification grade)

CR-5 — chains extend only, never rewrite — is preserved under replay by
**five consumed mechanisms**, each shown here to be replay-compatible:

| # | Mechanism | Replay preservation |
|---|---|---|
| M-1 | **Append-only for the life of the identity** (INV-8-7) | Replay produces a *new chain instance* from re-execution and compares it structurally against the original; it never appends to, reorders or deletes elements of the original chain. The original chain is read-only for the entire replay run (INV-8-10) |
| M-2 | **Replay re-derives, never rewrites** (:8:1 D-3 §3) | The comparison act (D-1 §6 P-4) observes structure; it does not amend. Divergence → mismatch, fail closed (D-6 FM-2) — never a "fix" |
| M-3 | **Replay evidence enters through admission itself if persisted** (:8:0 D-7 §4; :8:1 D-7 §4) | Any persisted replay-evidence record is a *separate* record with its own chain, admitted through Construct→Ingest→Validate→Arbitrate→Coerce — no self-admission, no merge into the original chain |
| M-4 | **No repair-by-replay** (DP-5-4-e) | A replay refusal or mismatch never mutates the replayed artefact, its chain, or the register baseline (CR-5; INV-8-23; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01) |
| M-5 | **Machine-checkable verification** (INV-8-7; :8:1 D-3 §3) | Any observed chain rewrite is a typed invariant failure — a class that remains reachable and typed under replay, not weakened by it |

**Monotonicity determination:** replay preserves monotonicity
trivially and strongly — trivially, because replay never touches the
original chain; strongly, because the *replayed* chain must itself be
structurally identical to the original (INV-8-22), so any re-execution
that would have required a rewrite cannot even reach comparison: it
either fails at pinning (FM-1/FM-5) or mismatches (FM-2).

## 6. Unanswerable provenance at replay → FF-9 fail closed

INV-8-9 makes the fail-closed rule explicit for replay: "a required
provenance element that is unanswerable at admission **or replay** fails
closed (FF-9); partial lineage never lowers the carriage floor." At
replay this manifests as **provenance incompleteness** (D-6 FM-5):

- A carriage-floor element whose question cannot be answered at a
  replay-time use point → **FF-9**, typed, loud, fail closed; the replay
  run produces no artefact evidence (R-6; DP-5-4-a).
- The historical "partial lineage is valid" principle never lowers the
  carriage floor (:8:0 D-2 #17; INV-8-9) — replay cannot reconstruct
  what provenance does not carry (:8:0 D-7 R-6).
- The chain is never rewritten to supply the missing answer (M-4 above).

## 7. Carried ≠ trusted in replay (DP-5-2-c)

The carriage floor's role at replay is **evaluability**: PR-1..PR-6 must
be answerable at replay-time use points so that Layer B *can* re-evaluate
(DP-5-2-c). Carriage never confers trust; a fully answerable chain can
still result in Exercise Refused at a replay-time use point
(ADR-0157 D-5 Sufficiency Clarification, consumed via :8:7 D-2 §2).
Favourable provenance never writes a trust outcome — including during
replay (ADR-0157 D-6 posture). Replay adds no exception to the
carried≠trusted asymmetry; D-5 of this work unit develops the trust half.

## 8. Worked replay scenarios

| # | Scenario | Determination |
|---|---|---|
| RP-1 | Replay re-executes production from fully pinned PR-3/PR-4 + digests; recomputed PR-6 digest equals the original | Byte-identical carriage reproduced; comparison passes; evidence produced (DP-5-5-a) |
| RP-2 | A PR-4 evidence reference is present but its question is unanswerable at a replay use point | **FF-9** → provenance incompleteness (FM-5); fail closed; nothing persisted, nothing rewritten |
| RP-3 | The recomputed chain structure differs from the original (one lineage element reordered) | **Replay mismatch** (FM-2); fail closed; no repair-by-replay; original chain untouched (M-4) |
| RP-4 | A replay-evidence record is persisted | It enters through admission itself (M-3); its own chain extends only; the original record is unaffected |
| RP-5 | An unpinned ambient value would make re-execution "easier" | Refused (FM-1): INV-8-21 forbids unpinned inputs; approximation and substitution are barred (INV-8-23) |

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-4 Replay preserves provenance monotonicity | **PASS** | §5 (M-1..M-5); §8 RP-3/RP-4; CR-5; INV-8-7 |
| AC-8-5-2 (provenance half of equivalence) | **PASS** (with D-2) | §4; D-2 §4 |
| C-2 DP-5-2 consumed without reinterpretation | **PASS** | §2–§3 — DP-5-2-a..d applied verbatim |
| C-5 Fail-closed posture maintained | **PASS** | §6 — FF-9 on unanswerable elements; no floor lowering |
| C-3 No trust state survives replay | **PASS** | §7 — carriage is evaluability only; no verdict travels or persists |

*End of D-4.*
