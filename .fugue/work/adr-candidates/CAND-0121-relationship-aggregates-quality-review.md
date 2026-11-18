# CAND-0121 Quality Review — Relationship Storage Representation and Aggregates

**Review type:** ADR Quality Review (ECOS-F Method, per the CAND-0121 Quality Review Commission)
**Candidate reviewed:** `CAND-0121-relationship-aggregates.md` (1,310 lines; 52 fences, even; 10 Determinations)
**Target ratification identifier:** ADR-0139
**Review date:** 2026-11-12
**Review stage:** Post-Authoring / Pre-Readiness

---

## Inputs Consumed

By reference:

- **Candidate ADR (dual-input mandatory):** `CAND-0121-relationship-aggregates.md` — read in full.
- **Analysis-package role (per established ECOS-F practice):** the ECOS-F Stage 1 Commission for CAND-0121 (CQ-01…CQ-10, AB-01…AB-05, anti-pattern set) and the register/extraction sources `ECOS-F-01…05`, together with the post-ADR-0138 Lattice Implementation Feasibility Report (ASSERT-01-REL named but unelaborated; F12-OQ2 → CAND-0121).
- **Ratified corpus (spot-verified against promoted text, not taken on the draft's word):**
  - `docs/adr/ADR-0118-relationship-model.md` — Determination 1 (first-class independence), Determination 2 (polymorphic participants, referenced never embedded).
  - `docs/adr/ADR-0120-relationship-storage-representation.md` — Determination 7 (aggregates derived/non-authoritative/rebuildable; the rebuildability invariant; restore-last; no conceptual alteration; bounded update coupling), Determination 8 (storage invariants), Determination 9 (representation-is-not-semantics). Verified verbatim.
  - `docs/adr/ADR-0136-knowledge-lifecycle-and-storage-tiering.md` — ratified disposition record: materialised forms non-authoritative and rebuildable; F12-OQ2 standing with the ADR-0120/CAND-0121 record family; governance-bound-transition doctrine. Verified.
  - `docs/adr/ADR-0137-preservation-snapshot-backup-and-recovery.md` — Determination 5 (restoration ordering; never-recomputes verbatim; partial recovery fails closed; no silent regeneration). Verified.
  - `docs/adr/ADR-0128-discovery-ranking-strategy-model.md` — nine surfaces, no-tenth-surface rule (a tenth surface requires an explicit ADR-0126 amendment). Verified.
  - `docs/adr/ADR-0131-discovery-analytics-model.md` — source-anchoring rule; DA-FC1 Deferred, owned by the Architecture Authority. Verified.
  - Supporting: ADR-0115 (stewardship seams), ADR-0116 (participant identity), ADR-0119 (Registry Owns Meaning), ADR-0122 (engram drift scoping), ADR-0133 (visibility), ADR-0138 (health source-anchoring) — consumed as cited; no contradictions found.

---

## Decision Reproducibility Test (DR-01)

**Result: PASS**

Could a competent architect reconstruct each determination from the candidate plus its cited evidence alone? Yes. Every determination names its ratifying basis (specific ADR determinations, e.g. ADR-0120 D7.1/7.2/7.5/7.6 for the aggregate classification; ADR-0136 D3/D11 for the derived-material and operational-act classifications; ADR-0137 D5 for recovery composition), states the reasoning chain, and the rejected alternatives (AR-1…AR-6) record why the surviving option wins. The F12-OQ2 disposition reconstructs its full lineage (posed → classification fixed by ADR-0120 D7 → model completion by this record → closure conditional on ratification). No unstated source is required.

---

## Criterion Scores (Q-01…Q-10; commission subjects, ECOS-F scoring)

| # | Subject | Score | Justification |
|---|---------|-------|---------------|
| Q-01 | Commission Execution | **5 / 5** | All ten commission questions CQ-01…CQ-10 are answered explicitly, one determination per question, in order. No commissioned concern omitted. F12-OQ2 disposition (CQ-09) and successor disposition (CQ-10) both present. |
| Q-02 | Aggregate Identity Integrity | **5 / 5** | Determination 1 establishes Aggregate = Derived Material inside ADR-0136 D3's materialised-forms family; First-Class Knowledge / Observation Construct explicitly excluded; Relationship ≠ Aggregate, Aggregate Cannot Create State and No Semantic Consequence all structural, each anchored to ADR-0120 D7.1/7.2/7.5/9.5 — verified against the promoted ADR-0120 text. |
| Q-03 | Ownership And Stewardship Integrity | **5 / 5** | Determination 2 covers creation (optional), maintenance (best-effort, update failure never fails canonical persistence — ADR-0120 D7.6 verified), rebuild (no governance authorisation), retirement (operational). No new authority; ADR-0115 seams preserved; ADR-0136 D11 governance-bound-transition doctrine correctly applied. AR-2 forecloses governance-gating. |
| Q-04 | Structure And Representation Integrity | **5 / 5** | Determination 3 ratifies the six-field structure as a responsibility model elaborated from Addendum B, with references-never-embeddings (ADR-0120 D8.2), inert metadata (ADR-0119 via ADR-0120 D8.5), mandatory Last Rebuilt where persisted, and structure-is-not-storage (AB-03). Representation ≠ Meaning preserved throughout. Schema authorship correctly left to CAND-0150. |
| Q-05 | Lifecycle Integrity | **5 / 5** | Determination 4 answers all four commissioned questions (rebuilt yes; preserved operational/optional; archived **no** — archive is a knowledge participation state per ADR-0136 D9 / ADR-0137 D6, correctly kept off derived material; deleted = discard as derived material, no Dark Tier record). No lifecycle state attaches; Aggregate Disposal ≠ Knowledge Deletion explicit. Determination 5 enumerates persisted/cached/snapshotted/rebuilt/hybrid at doctrine grade without mandating any. |
| Q-06 | Aggregate Integrity Model | **5 / 5** | Determination 6's six invariants (derivation determinism, reference integrity, non-authority-on-conflict, completeness non-guarantee, staleness detectability, convergence-by-rebuild) form a coherent closed model. Canonical Records Always Win is preserved at every point; divergence is an operational defect, never a semantic finding. |
| Q-07 | Discovery And Observation Boundaries | **5 / 5** | Determination 7: acceleration only — cost changes, outcomes never; semantic-indistinguishability rule makes any divergence a defect rather than a signal; no tenth ranking surface (ADR-0128 verified); not an observation source surface (ADR-0131 source-anchoring verified); DA-FC1 stands verbatim; no hidden participation into admissibility, visibility, trust, re-evaluation or governance. |
| Q-08 | Preservation And Recovery Composition | **5 / 5** | Determination 8: snapshot inclusion as pure acceleration; not a recovery input for canonical state; restore-last exactly as ADR-0120 D7.4; no gap-filling (ADR-0137 D5 partial-recovery fail-closed consumed unchanged); regeneration recorded, never silent; **Aggregate Recovery ≠ Aggregate Recomputation** boundary made explicit without narrowing or extending the never-recomputes list — the draft correctly grounds aggregate rebuild in ADR-0136 D3's permitted reconstruction of ephemeral/derived state. Staleness ≠ engram drift (ADR-0122 scoping) is correctly drawn. |
| Q-09 | F12-OQ2 Resolution Integrity | **5 / 5** | Determination 9: disposition explicit (RESOLVED upon ratification), lineage complete (posed → ADR-0120 D7 classification fix → model completion → closure), register posture preserved (committed for recording at the next reconciliation act; no silent closure). Materialised Views and Operational Optimisations correctly unified as one answer; First-Class Artefacts excluded. Nothing else moves: CAND-0144-NQ1 remains Deferred/Unowned; F12-OQ1/OQ4, DA-FC1, F12-FC1…FC6, F11-OQ2 untouched. |
| Q-10 | Relationship Family Completion | **4 / 5** | The completion claim (semantics + vocabulary + storage representation + aggregate model exhaust the family scope) is architecturally sound, ratification-conditional, and carries no hidden successor contract, outstanding routed concern or silent dependency — F3-OQ10 stands resolved by ADR-0120, F12-OQ2 by this record. Deduction: successor-contract references use candidate numbers **CAND-0149 / CAND-0150 whose register assignment is not yet ratified** (the numbering reconciliation record remains outstanding), creating a venue-label drift risk (see F-1). Location: Determination 10; Follow-On F-1. Evidence: precedent of routed-venue label drift recorded at the ADR-0131 disposition. Improvement path: record numbering assignments at the next register reconciliation act, or dual-label the contracts (number + title) as ADR-0131 did. |

**Total Score: 49 / 50**

## Determination Band

```text
48–49  Strong ADR

Selected: Strong ADR
```

---

## Review Objective Outcomes (RQ-01…RQ-10)

| # | Objective | Result | Notes |
|---|-----------|--------|-------|
| RQ-01 | Commission Execution | **PASS** | CQ-01…CQ-10 all explicitly answered; nothing omitted. |
| RQ-02 | Aggregate Identity Integrity | **PASS** | Derived material; Relationship ≠ Aggregate; Cannot Create State; No Semantic Consequence — all structural and verified against ADR-0120. |
| RQ-03 | Ownership Integrity | **PASS** | Four ownership acts elaborated; no new authority; no governance consumption; ADR-0115 seams unchanged. |
| RQ-04 | Structure And Representation Integrity | **PASS** | Six-field responsibility model; references never embeddings; metadata inert; Last Rebuilt discipline. |
| RQ-05 | Lifecycle Integrity | **PASS** | Six treatments coherent; no lifecycle state; no archive participation; no governance-bound transition; disposal ≠ deletion explicit. |
| RQ-06 | Integrity Model Review | **PASS** | Six invariants coherent; canonical records always win; staleness detectable and repairable. |
| RQ-07 | Discovery And Observation Boundaries | **PASS** | Cost-changes-never-outcomes; no tenth ranking surface; no observation source surface; DA-FC1 preserved. |
| RQ-08 | Preservation And Recovery Composition | **PASS** | Restore last; no gap filling; regeneration recorded; Recovery ≠ Recomputation explicit; never-recomputes list unchanged (verified against ADR-0137 D5 text). |
| RQ-09 | F12-OQ2 Disposition Review | **PASS** | Explicit, lineage-recorded, register-routed, ratification-conditional. The three candidate classifications (operational optimisation / materialised view / first-class artefact) correctly distinguished. |
| RQ-10 | Family Completion And Successor Review | **PASS** | Family structure complete; successors explicit and read-only; one minor label-stability finding (F-1) not affecting completion. |

---

## Explicit Answers (Commission's Nine Questions)

| Question | Answer |
|----------|--------|
| Does the draft redefine ADR-0120? | **No** — it elaborates Determination 7 and cites it at every load-bearing point; ADR-0120 remains authoritative for record structure, storage invariants and the representation boundary (Determination 10 boundary record). |
| Does the draft alter relationship semantics? | **No** — ADR-0118/ADR-0119 consumed verbatim; aggregates never alter the conceptual model (Determination 1). |
| Does the draft create a hidden authority? | **No** — ownership is operational; AR-2 explicitly rejects governance-gated maintenance; ADR-0136 D11 applied correctly. |
| Does the draft create a hidden observation surface? | **No** — Determination 7 explicitly excludes aggregate posture as an observation source; observation of aggregate act records proceeds only under ratified ADR-0131/ADR-0138 disciplines (Follow-On F-5). |
| Does the draft create a hidden ranking surface? | **No** — no tenth surface; aggregate presence/staleness/density/posture never a ranking input (Determination 7). |
| Does the draft narrow ADR-0136 recovery doctrine? | **No** — the never-recomputes list is consumed verbatim; the aggregate-rebuild boundary is *clarified*, not narrowed (Determination 8 recomputation boundary). |
| Does the draft narrow ADR-0137 preservation doctrine? | **No** — restore-last, no gap-filling, regeneration recording and archive-reference exclusion all consumed unchanged; aggregates are pure acceleration (Determination 8). |
| Is F12-OQ2 genuinely closed? | **Yes** — explicitly resolved (operational optimisations realised as materialised views; first-class excluded), with lineage, register-commitment, and closure effective upon ratification; no silent closure, no residual deferral. |
| Is the relationship family genuinely complete? | **Yes, subject to ratification** — semantics (0118), vocabulary (0119), storage representation (0120), aggregate model (this record) exhaust the family scope; no hidden successor contract or outstanding routed concern. |

---

## Anti-Pattern Register

### Commission anti-pattern set (primary)

| # | Pattern | Result | Evidence |
|---|---------|--------|----------|
| AP-01 | Aggregate As Knowledge | **Not found** | Determination 1 excludes first-class knowledge explicitly; OC-1 rejected. |
| AP-02 | Aggregate As Authority | **Not found** | Determination 2; AR-2; ADR-0136 D11 applied. |
| AP-03 | Aggregate As Truth Source | **Not found** | Non-authority-on-conflict (D6); AR-1 rejected ("a cache can never be fresher than the records it derives from"). |
| AP-04 | Aggregate As Ranking Surface | **Not found** | Determination 7; ADR-0128 no-tenth-surface consumed verbatim. |
| AP-05 | Aggregate As Observation Source | **Not found** | Determination 7; ADR-0131 source-anchoring; OC-4 rejected. |
| AP-06 | Aggregate As Lifecycle State | **Not found** | Determination 4 — no lifecycle state attaches; AR-3 rejects archive participation. |
| AP-07 | Aggregate As Governance Surface | **Not found** | Determination 2; AR-2; CAND-0149 consumed read-only. |
| AP-08 | Aggregate As Preservation Record | **Not found** | Determination 8 — snapshot inclusion is acceleration only; never enters the Dark Tier; never a recovery input. |
| AP-09 | Aggregate As Distributed-Fabric Mechanism | **Not found** | Determination 5 distribution posture and AR-4 defer fabric identity/membership/placement to DF-A/B/C read-only. |
| AP-10 | Aggregate As Schema Candidate | **Not found** | Determination 3 structure-is-not-storage; field-level schema authorship left to CAND-0150 (AB-05 honoured). |

### Standard catalogue (AS-T1-D3 AP-01…AP-10) — checked, none found

Solution-looking-for-problem (no — bounded eight-point problem statement); single-option ADR (no — OC-1…OC-5, AR-1…AR-6); no trade-off analysis (no — Trade-offs section present); benefits-only (no — Costs and Risks sections substantive); appeal to authority (no); architectural vagueness (no — every rule actionable); no consequence analysis (no); missing evidence (no — every claim carries a ratifying citation); no revisit guidance (no — reopening requires amending ADR-0120 or this record, Determination 9; risks section carries the family-completion challenge posture); governance as justification (no — governance boundaries appear as constraints, never as reasons).

---

## Findings Register

### Critical Findings

None.

### Major Findings

None.

### Minor Findings

**F-1 — Successor-contract venue labels reference not-yet-reconciled candidate numbers.**
- *Location:* Determination 10 (successor contracts for CAND-0149 / CAND-0150); Follow-On F-1.
- *Reason:* The numbering assignments CAND-0146…CAND-0150 for the Architecture Completion Phase candidates await the still-outstanding register reconciliation record. Citing unratified numbers as successor-contract venues creates label-drift risk; the corpus has precedent (the CAND-0134/0135 re-titling recorded at the ADR-0131 disposition).
- *Improvement path:* Record the numbering assignments at the next register reconciliation act (already committed in Follow-On F-3's reconciliation posture), or dual-label the contracts (number + title) in the promoted text.

**F-2 — Regeneration-recording qualifier could be misread as optional.**
- *Location:* Determination 8 ("regeneration is recorded … where the estate records regeneration acts — never silent") and Determination 6 ("operational lineage — rebuild and regeneration acts are recorded where the estate records them").
- *Reason:* The venue qualifier ("where the estate records…") governs *where*, but a fast reader could construe it as making recording estate-optional, which would sit uneasily beside ADR-0136 D8 / ADR-0137 D5's mandatory no-silent-regeneration discipline. The text does conclude "never silent", so this is a wording-robustness issue only.
- *Improvement path:* One-clause clarification that recording is mandatory wherever regeneration acts occur, with the estate's record venue being estate-local — no change of substance required.

**F-3 — Editorial: "Staleness-markering obligations" (Costs section).**
- *Location:* Costs, second entry.
- *Reason:* Typo/awkward coinage ("markering").
- *Improvement path:* Correct to "Staleness-marker obligations".

No Critical or Major findings; the Minor findings do not gate readiness and none requires re-authoring.

---

## Strength Assessment

- **Elaboration discipline.** The record is a genuine completion of ADR-0120 Determination 7, not a stealth replacement: every determination cites its ratifying anchor, and the boundary-preservation record (Determination 10) enumerates sixteen consumed ADRs with per-ADR unchanged claims — the strongest anti-redefinition posture reviewed in this programme.
- **The Aggregate Recovery ≠ Aggregate Recomputation boundary.** The highest-risk surface for this candidate was accidentally narrowing ADR-0136/0137's never-recomputes doctrine. The draft resolves it precisely: aggregate rebuild is the *permitted* reconstruction of ephemeral/derived state (ADR-0136 D3) and recomputes nothing assigned to knowledge or governance doctrine — no prohibition narrowed or extended. This is the correct and complete answer.
- **Semantic indistinguishability rule (Determination 7).** A testable, falsifiable invariant — any outcome difference between aggregate-mediated and record-mediated traversal is a defect, never a signal — that converts the entire "hidden ranking/observation surface" risk class into a detectable operational condition.
- **F12-OQ2 closure quality.** Full lineage, explicit venue, ratification-conditional effectiveness, explicit protection of every neighbouring open item (CAND-0144-NQ1, F12-OQ1/OQ4, DA-FC1, F12-FC1…FC6, F11-OQ2). Exemplary register hygiene.
- **Honest non-goals and costs.** The Costs section records real obligations (regeneration recording, staleness markers, foreclosed embedding fast paths) rather than cost-free framing.

## Evidence Assessment

Every load-bearing claim carries a specific ratifying citation (ADR determinations by number and sub-clause); shared-understanding material (Addendum B, F:3.13/3.14, F:12.9, F:12.11, F:1 §10, F:10) is consistently consumed by reference and labelled unratified; the historical CAND-0121/ADR-0120 lineage is explicit and the historical file is not reopened. No unsupported claims found. No speculation presented as fact.

## Risk Assessment

The Risks section is candid and correctly scoped: aggregate over-trust (mitigated structurally), divergence at scale (operational, no semantic consequence), distributed multi-instance convergence explicitly *not* ratified pending DF-A/B/C, regeneration-record misreading, and the family-completion claim itself flagged as authority-verifiable rather than self-executing. One residual risk not listed but covered by F-1 above: venue-label drift in successor contracts. Nothing under-weighted at architectural grade.

## Missing Alternatives Assessment

Five options considered (OC-1…OC-5) and six rejected alternatives (AR-1…AR-6) — including the two most plausible competitors (first-class status; single mandated materialisation profile) and the subtle ones (observation construct; fabric-scoped semantic identity; embedded content). No credible alternative is missing. The option space is complete for a derived-material completion candidate.

## Reproducibility Assessment

DR-01 **PASS** (see above). The reasoning chain is self-sufficient: ratifying anchors + rejected alternatives + decision drivers reconstruct every determination without oral context.

---

## Review Recommendation

```text
Proceed To Readiness Determination
```

Total 49/50 — Strong ADR band. DR-01 PASS. No Critical findings, no Major findings, three Minor findings (F-1 numbering labels, F-2 regeneration-recording wording, F-3 typo). None blocks readiness; F-1 should be discharged at the pending register reconciliation record and F-2/F-3 may be taken editorially at promotion if the authority so directs.

## Final Review Verdict

```text
PASS
```

---

## Review Status

```text
CAND-0121
Relationship Storage Representation
and Aggregates

QUALITY REVIEW COMPLETE
49 / 50 — Strong ADR
DR-01 PASS
Verdict: PASS
Recommendation: Proceed To Readiness Determination
```
