# ECOS-F:8:6 — D-4 Provenance Interaction Review

> Work unit: **ECOS-F:8:6** — Engram Boundaries (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-6-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-6-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission **Q4** (provenance × the Engram
> Boundary) by consuming **DP-6-3** and determining provenance
> transitions, provenance limitations and provenance continuity
> requirements. It creates no Engram capability, no Engram persistence
> and no Engram governance mechanism; it does not redefine Understanding,
> replay, trust, provenance or Registry Seam behaviour; it introduces no
> authority-granting semantics; it amends no ADR, no D-CON register and
> no B-1..B-5 rule (commission §7). DP-6-3 is consumed exactly as adopted
> (AUTHORITY-ECOS-F-8-7-REVIEW-01 AD-8) — cited, never reinterpreted.
> Replay concerns are settled by AUTHORITY-ECOS-F-8-5-REVIEW-01 and
> consumed, never governed (commission §10). Semantic-only specification:
> no serialisation format is adopted (ADR-0157 D-11; routed concern
> RC-3, :8:1 D-8).

---

## 1. Commission question answered

**Q4** — "How does provenance interact with the Engram Boundary? Consume
DP-6-3 and determine: provenance transitions, provenance limitations,
provenance continuity requirements" (commission §5 Q4, L134–148).
Acceptance criteria served: **AC-8-6-5** (boundary-preserving provenance
interaction is demonstrated), **S-4** (provenance interaction model
established). Common criteria served: C-2 (DP-6-3 consumed), C-3 (no
trust state travels), C-5 (fail-closed posture at the provenance layer).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| DP-6-3 (a..d) | Provenance crosses boundaries as carriage only — read-only consumption; favourable provenance never writes a trust outcome (ADR-0157 D-6); chains extend only (CR-5), a crossing never rewrites or truncates the chain; unanswerable elements at a boundary-side evaluation are FF-9, fail-closed, never silent acceptance; the carriage floor is evaluable at every receiving domain — carried ≠ trusted at every boundary | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §3 DP-6-3 L114–122 |
| :8:1 D-3 | PR-1..PR-6 carriage floor on every record; extension rules (floor first; MAY-travel enrichment preserved, never replacing floor elements); monotonicity (extend only, never rewrite — INV-8-7); failure conditions (unanswerable element → FF-9; trust content in provenance → typed invariant failure) | `ECOS-F-8-1-d3-provenance-carriage-specification.md` §1–§4 |
| ADR-0157 D-5/D-6 (via :8:7 D-2/D-4) | MUST-NOT-travel classes (verdicts, grants, interpretations, acceptance decisions); the floor establishes **evaluability**, not acceptance, authority or trust | consumed via `ECOS-F-8-7-d2-trust-consumption-specification.md` §2; `ECOS-F-8-7-d4-integrated-failure-model.md` §3 row 3 |
| :8:0 D-6 §3 | The hand-off into Engram Construction is a **consumption event, not a lifecycle transition of the artefact** | `ECOS-F-8-0-d6-engram-boundary-review.md` L96–99 |
| :8:1 D-6 I-B/I-D | INV-8-7 (append-only), INV-8-8 (no trust content), INV-8-9 (FF-9 fail-closed), INV-8-10 (read-only consumption), INV-8-18 (typed L2 linkage, no embedded copy) | `ECOS-F-8-1-d6-invariant-catalogue.md` L39–50, L57–66 |
| :8:5 D-4 (accepted) | Replay preserves CR-5 trivially and strongly; no repair-by-replay | `ECOS-F-8-5-d4-replay-provenance-interaction-review.md` §5 |

## 3. Provenance transitions across the boundary (determined)

| ID | Transition | Determination | Consumed trace |
|---|---|---|---|
| **PT-1** | **Carriage establishment** (pre-boundary): PR-1..PR-6 attached at admission; every element's question answerable at the receiving domain | Consumed unchanged; the boundary inherits the carriage floor exactly as admitted — no enrichment, no reduction at the crossing | :8:1 D-3 §1–§2; DP-6-3-d |
| **PT-2** | **Read-only consumption** (the crossing): a consuming context reads the artefact's carriage for evaluability at its own use point; the reading act writes nothing | Provenance crosses as carriage only; consumption is read-only (INV-8-10); the chain is untouched by being read | DP-6-3-a; INV-8-10 |
| **PT-3** | **No artefact-chain append from the crossing**: the consumption event creates **no** provenance element on the artefact's chain; any record of Engram-side consumption belongs — if and when such records exist — to Engram-side records under their own classes and their own chains, never merged into the artefact's chain | The hand-off is a consumption event, not a lifecycle transition (:8:0 D-6 §3); chains extend only under the artefact's own identity-constituting rules (CR-5; INV-8-7); no merge, no cross-chain graft, no shared chain | DP-6-3-b; :8:0 D-6 §3; CR-5 |
| **PT-4** | **Enrichment asymmetry**: any MAY-travel enrichment travels under the artefact's own admission/identity rules only; a boundary crossing neither adds nor strips enrichment | Extension rules are admission-side (:8:1 D-3 §2); the crossing is a read, not a chain operation | :8:1 D-3 §2; DP-6-3-a |
| **PT-5** | **Replay-path carriage**: replay re-derives carriage structure byte-identically (INV-8-22) and never rewrites the original chain | Consumed from the replay estate; no boundary-provenance exception exists on the replay path | :8:5 D-4 §5; INV-8-22 |

**Transition-set closure:** the only provenance "transition" at the
boundary is **none** — the chain does not change across a lawful
crossing. Every would-be transition that mutates, appends-from-the-other-
side, merges or rewrites is a violation condition (D-6; IX-8 class).

## 4. Provenance limitations (determined)

| # | Limitation | Consumed basis |
|---|---|---|
| PL-1 | **MUST-NOT-travel**: no trust verdict, grant, interpretation or acceptance decision in any provenance element — at either side of the boundary or across it | ADR-0157 D-5 L339–343; INV-8-8; DP-6-2-d |
| PL-2 | **Evaluability only**: the carriage floor establishes that evaluation *can* occur; it never establishes acceptance, authority or trust — a fully answerable chain can still result in refusal at a receiving-side use point | ADR-0157 D-5 Sufficiency Clarification; DP-6-3-d |
| PL-3 | **No floor lowering**: the historical "partial lineage is valid" principle never lowers the carriage floor — at admission, at use, at any receiving side | :8:0 D-2 #17; INV-8-9; :8:1 D-3 §4 |
| PL-4 | **No repair**: a crossing never rewrites or truncates the chain to make consumption succeed; no "repair-by-consumption" analogue of repair-by-replay exists | CR-5; DP-6-3-b; DP-5-4-e posture |
| PL-5 | **No provenance-based authority**: provenance carriage confers no Engram-side authority — favourable provenance at a boundary does not authorise construction outcomes or governance decisions (B-2/B-3) | ADR-0157 D-6; DP-6-3-a; B-2 |
| PL-6 | **No embedded carriage**: provenance is never carried by embedding a copy of a referenced record; linkage stays typed L2 (INV-8-18) | INV-8-18; B-4 |

## 5. Provenance continuity requirements (determined)

Continuity at the boundary means **evaluability continuity**, not
transfer of anything:

| # | Requirement | Basis |
|---|---|---|
| PC-1 | The complete PR-1..PR-6 floor must be **answerable at every receiving domain** — the receiving side must be able to evaluate the carriage it reads | ADR-0157 D-5 floor; DP-6-3-d |
| PC-2 | Chain **integrity continuity**: the chain read on the far side is the chain as admitted — append-only history intact, nothing reordered, rewritten or truncated by the crossing | CR-5; INV-8-7; DP-6-3-b |
| PC-3 | **Content-class continuity**: every element remains a provenance-class element; no trust-class content enters at any point of the chain's life, including at boundaries | INV-8-8; ADR-0157 D-5 |
| PC-4 | **Read-only consumption continuity**: no consumer on either side mutates the chain (INV-8-10) — including consuming contexts on the Engram side, whose consumption is a read | INV-8-10; DP-6-3-a |
| PC-5 | **Fail-closed continuity**: an element unanswerable at a boundary-side evaluation is **FF-9** — typed, loud, never a silent pass; the crossing evaluation fails closed | DP-6-3-c; ADR-0157 D-8 L438–440; INV-8-9 |

## 6. Worked boundary provenance scenarios

| # | Scenario | Determination |
|---|---|---|
| BP-1 | Engram Construction reads an admitted artefact's carriage to establish what it is consuming | PT-2: read-only; chain untouched; evaluability delivered; carried ≠ trusted (PL-2) |
| BP-2 | A consuming context finds a PR-4 element present as carried but unanswerable at its use point | **PC-5/PL-3**: FF-9, typed, fail-closed — the chain was complete *as carried*; evaluability still failed (the :8:7 D-4 W-2 pattern, consumed) |
| BP-3 | A boundary-crossing record proposes to append "consumed-by-Engram-Construction" to the artefact's chain | **PT-3 violated**: the consumption event is not a lifecycle transition; the artefact's chain extends only under its own identity-constituting rules (CR-5); typed invariant failure (INV-8-7 class) |
| BP-4 | A consuming context cites the artefact's favourable authority lineage (PR-1/PR-5) as authorising its construction outcome | **PL-5/B-2**: provenance confers no authority; designation ≠ grant; typed refusal — authority-granting semantics barred (C-4) |
| BP-5 | A truncated copy of the artefact's chain is attached to an Engram-side record as its lineage | **PL-6 + IX-5**: embedded copy barred (INV-8-18); chains are per-identity and never merged (PT-3); typed failure |
| BP-6 | A replay run re-produces the artefact whose carriage is then consumed Engram-side | PT-5: identical carriage structure (INV-8-22); the replay path adds no boundary-provenance exception; consumption evaluates as in BP-1 |

## 7. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-6-5 Boundary-preserving provenance interaction is demonstrated | **PASS** (specification grade; behavioural witnesses are :8:8/:8:V-01 obligations, D-7) | §3 (PT-1..PT-5), §5 (PC-1..PC-5), §6 (worked scenarios) |
| S-4 Provenance interaction model established | **PASS** | §3–§6 (transitions, limitations, continuity requirements, scenarios) |
| C-2 DP-6-3 consumed without reinterpretation | **PASS** | §2–§6 — conditions a..d applied verbatim |
| C-3 No trust state travels as provenance | **PASS** | §4 PL-1, PL-2; §6 BP-4 |
| C-5 Fail-closed posture maintained | **PASS** | §5 PC-5 (FF-9, never silent acceptance); §6 BP-2 |

*End of D-4.*
