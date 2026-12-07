# WS-E-RT-D1 — Retention Policy Architecture

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 §§4–6 -->
<!-- Parent disposition: AUTHORITY-ECOS-F-15-WS-E-ARCHITECTURE-DISPOSITION-01 (DISPOSITION ISSUED · PASS) — universal chain, four outcome classes, Recording/Closure invariants adopted -->
<!-- Review executor session; this pack disposes nothing. Awaiting Authority disposition of THIS review. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation
- **Status:** RECOMMENDED — AWAITING AUTHORITY DISPOSITION
- **Inputs:** AC-D1..D6, BR-D1..D5 (accepted by parent disposition); DG-03/04/05/10; IA-05/06; ST-9/SCR-9-2; MUT-1..8; SIG-2; ADR-0131; WS-B-1

---

## 1. The new dimension

Per the parent disposition §4, **Recorded must not be interpreted as Persist Forever**. Retention Policy is adopted as a dimension **orthogonal to outcome class**: an Observational outcome may be Authoritative-retained; a Governed record's carriage may be compacted. The two axes are independent and independently declared (§5 of the disposition).

## 2. The Recording invariant — amended, not weakened

The Recording invariant is restated to admit the new dimension without losing its force:

> **Recording = the outcome resolves, is classified, and is observable at emission. Retention = what survives thereafter.**

"No silent outcome" (HR-1; `DispatchOutcome`) is untouched — nothing escapes resolution or classification. "No discarded trace" was never the invariant, and the disposition now says so explicitly. A discarded metric violates nothing; an *unresolved* outcome violates HR-1. The Closure invariant is likewise unchanged: family outcome spaces stay closed; retention classes are declared per family within that closure.

## 3. The hard boundary: what retention may never touch

The retention architecture governs the **behavioural plane's carriage and outcome traces**. It must never be construed over ratified record classes:

| Untouchable | Why | Grounding |
|---|---|---|
| FA-UNDERSTANDING-EVENT records | Immutable execution records; the replay source of the estate | DG-03; DG-10 D3.2; no-removal invariant |
| FA-ENGRAM / FA-ASSERTION / FA-RELATIONSHIP and their succession history | MUT-1..8: history is never rewritten or removed | MUT-1..8 |
| Governance-materialised records (ECOS-LIFECYCLE, candidates, governance records) | Governance acts and their materialisations are the estate's authority trail | DP-DA-C; DP-DA-F; DP-3=B |
| Anything a ratified gate declared persisted | Gate dispositions bind retention | Each pack's disposition |

**Retention can never become a mechanism for removal of ratified history.** Discard applies only to signal instances, carriage copies, and outcome traces that the corpus never raised to record class — and SIG-2 already declares signals are **not** record classes. The estate was retention-stratified before this review; this architecture makes the stratification explicit and decidable.

## 4. The three declarations (disposition §5)

Every signal family declares, **independently**:

1. **Retention Provider** — the mechanism that stores (or declines to store) the family's outcome traces (e.g. dispatch ledger, telemetry backend, event-record projection). Mechanism, not policy.
2. **Retention Policy** — the behaviour: what is kept, compacted, aggregated, or discarded, and for how long.
3. **Replay Guarantee** — the doctrine-level floor: what must be reconstructible, forever, regardless of deployment.

**Independence is not nominal — the estate exercises it:** F-2 Interpretation envelopes are **transient carriage** (IA-06.13; SIG-2), yet the family's Replay Guarantee is **HISTORICAL**, satisfied *by derivation*: `understandingevent/signals.go` projects envelopes losslessly (DP-UE-C) from the completed Event's verbatim carriage (ADDENDUM-05 §7), and Events persist under the no-removal invariant. Discard the envelope copies; lose nothing. **Derivation-based replay is the escape hatch that defeats both Persist Everything and Persist Nothing** (disposition §11): persist the records; let derivable traces evaporate.

## 5. Retention classes (disposition §6) — adopted, with the derivation overlay

| Class | Definition | Replay posture |
|---|---|---|
| **RT-1 Transient** | May be emitted, observed, discarded; no replay guarantee | NONE |
| **RT-2 Aggregated** | May be compacted/summarised; replay by aggregate only | SUMMARY |
| **RT-3 Historical** | Persisted, replayable, auditable | HISTORICAL |
| **RT-4 Authoritative** | Persisted, replayable, lineage-bearing, audit-bearing | AUTHORITATIVE |

Default RT→Replay-class alignment holds (RT-n ↔ the disposition §7 class of the same tier), but the two declarations remain independent — the F-2 derivation case (RT-2 carriage, HISTORICAL guarantee) is the standing counterexample proving independence is load-bearing.

**Naming caution (surfaced, not silently resolved):** `RT-1..RT-9` already denotes Repository Truth in `lattice/internal/platform/` (WS-E-SR report §8.5). These retention classes are doctrine-side and context-disambiguated ("Retention Class RT-n"), but durable records should carry the full phrase, and an alias (e.g. `RET-1..RET-4`) is RECOMMENDED for code-side identifiers. No realised code is affected.

## 6. The durable-witness rule (load-bearing for lineage)

**RL-1:** A durable outcome that references a transient input must **embed that input's identifiers** (SignalID, EventID, Subjects, Source) within itself. The record carries the lineage, so lineage never dangles when carriage is discarded.

Grounding: DP-DA-F (mandatory candidate lineage) already requires candidates to carry SignalID/EventID/Subjects/Source — RL-1 generalises the same discipline to *all* RT-3/RT-4 outcomes and makes it the reason transient retention is safe: the durable witnesses hold the references. Without RL-1, discarding envelope copies would orphan candidate lineage; with it, transient retention and AUTHORITATIVE lineage coexist.

## 7. Discard discipline

1. Discard is a declared policy behaviour, never an ad-hoc act — a family may discard only what its declared Retention Policy says it may discard.
2. Discard never applies to RT-3/RT-4 content.
3. Aggregation/compaction (RT-2) must preserve the declared SUMMARY guarantee — the aggregate must be sufficient for the family's replay posture.
4. Deployment policies may retain *more* than declared; what they may never do is undershoot the family's Replay Guarantee (D3 §3 — the floor constraint).

## 8. Acceptance contribution

Satisfies disposition §§4–5 (retention dimension; three declarations; "retention determines retention") and anchors D2 (matrix), D3 (provider architecture), D5 (recommended model).

*End of WS-E-RT-D1.*
