# SYN-TP1 — Tension Placement Report

> Commission: Implementation-05 session commission — *"commission a further report that may lead to a direct extension for Synaptic — the corpus and documentation and design concerns repeatedly refer to Tension, as a derived and recreatable object based on relative strengths and confidence etc. Consider whether the Synaptic Engine and the Relationship implementation plane is the correct place to do this extension."*
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01); superseded as placement-of-record by ADR-0160 (primitive placement internal/tension; SYN-TP1 determination preserved as scoped to the relationship-tension derivation surface)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).
> **Authority note:** this commission was issued inline and carries no Act ID of record; it is recorded in the session log (§33) rather than as a filed act. No act identifier is invented here. This report is analysis-only: it grants **no implementation authority**.

## 1. Purpose

To determine whether Tension — considered as a derived, recreatable object computed from relative relationship strengths and confidences — belongs in the Synaptic engine and the relationship implementation plane, and under what conditions such an extension could be commissioned.

## 2. Current state of Tension (Fact)

- **No runtime existence.** `lattice` contains no tension record class, no tension identifiers and no tension derivation code (code audit: zero substantive `tension` hits across `internal/` and `cmd/`; apparent hits are the substring inside "extension"). Tension exists in the runtime only as a **provider-prompt disclosure obligation**: `cmd/lrv/provider_llm.go:173` requires the provider to *"disclose the tension in EXPLANATION — never reconcile it away"* where a finding would follow another perspective's truth model.
- **Dormant programme concept.** `ECOS-F-12-0-d5-tension-register.md` TR-8 records `concept:tension` at **Level 2 (derived semantic construct), DORMANT-BY-RECORD** — the future-capability observation ("runtime identification/derivation of tension") is preserved but **no request is opened or approved**; the execution gate is closed and reopens only on materially new evidence.
- **Not a Synaptic doctrine term.** `synaptic-model.md` contains zero substantive occurrences of "tension" — the term was never introduced into the relationship doctrine.
- **A definitional hazard (Fact).** The programme uses "tension" in a *design-pressure* sense in the F:12 register ("open design pressures, evidence gaps, unproven hypotheses and governance exposures" — register preamble, distinct from the Annex C contradiction register). The commission speaks of a *third sense*: **semantic tension between relationship claims** — quantified pressure arising from relative confidence/strength. Any placement determination must first disambiguate these senses or the extension would silently import F:12's analysis-grade meaning into operational doctrine.

## 3. Placement analysis

### 3.1 The case for the Synaptic relationship plane (Fact + Inference)

The commission's tension object is, by definition, a **function of relationship state**: relative strengths, relative confidences, competing claims over the same participants, negation pairs, confidence reversals. Every one of those inputs is a record Synaptic already owns and already computes against:

- **Fact:** the conflict-detection machinery (`classifyAgainstGraph`) already computes exactly the primitive comparisons a tension function needs — participant-set equality, confidence deltas (ExactDuplicateDelta / ReversalDelta), negation-family crossings, provenance divergence, temporal windows.
- **Fact:** F:3 §7/§8 place relationship confidence, strength and lifecycle stewardship under Synaptic ownership; a tension value derived from those fields is analysis *of* Synaptic-owned state (DESIGN-05-DISPOSITION-01 §3 ownership model).
- **Inference:** tension is therefore naturally a **derived, recreatable analytical signal over the relationship graph** — recomputable at any time from the persisted records (which are already immutably lineage-anchored, D8 §4), exactly as understanding results are recreatable from materialised requests. This is the same derived-artefact posture the programme already accepts elsewhere.

### 3.2 The case against other placements

- **Synthesis:** tension between *claims* is meaning-state, not reasoning output; placing derivation in Synthesis would let understanding formation own the meaning it is supposed to consume — an ownership inversion against the ratified chain (DESIGN-05-DISPOSITION-01 §7).
- **Governance:** governance must remain the *consumer* of tension signals (admissibility input), not the *computer* of them; the propose/decide split (ADR-0124 D-3) breaks if the deciding side also manufactures the evidence it decides on.
- **Lattice/Iceberg:** persistence/preservation host records; they do not derive analytical state from record content.

**Determination:** the Synaptic relationship plane **is** the correct placement for tension *derivation* — with the conditions in §4.

### 3.3 The distinction from contradiction (Fact + Inference)

Contradiction (realised, WSG-SYNP4) is the pair-of-records form: two recorded positions that cannot both stand, surfaced as typed entities for governance. Tension, as commissioned, is the **quantified, sub-conflict form**: pressure that exists below or beside the contradiction threshold (e.g. declining confidence across revisions of one claim, strength asymmetry between corroborating records, negation families that have not yet escalated). **Inference:** tension generalises what contradiction specialises — contradiction remains the binary surfaced artefact; tension would be the continuous signal. The two must remain distinct artefact classes; tension must never silently reclassify or replace contradiction entities.

## 4. Conditions on any future extension (Determination)

1. **Derived and recreatable only — never a persisted authoritative record.** A tension value must be recomputable from relationship state at any time; persisting it as authoritative would create a second source of truth over Synaptic-owned fields and break the recreation doctrine. If any tension snapshot is ever stored, it is evidence, not authority (the Replay/Recovery posture of record).
2. **Governance-side registration remains authoritative.** Any *authoritative* tension register (the F:12 pattern) stays governance-owned; Synaptic may propose tension signals **data-only** through the certified governance path (`executed: false, grants: false` — ADR-0124 D-3).
3. **TR-8 posture respected.** `concept:tension` stands DORMANT-BY-RECORD; the future-capability observation is preserved but unrequested. An operational tension extension therefore **requires its own definition act** — it cannot ride an existing act's authority, and this report deliberately opens no request.
4. **Senses disambiguated in the definition act.** The act must define the semantic-relationship sense explicitly (inputs: relative confidence, strength, claim multiplicity, negation proximity), distinguish it from the F:12 design-pressure sense, and pin the derivation function so the signal is deterministic and replayable.
5. **No impact on realised surfaces.** Tension derivation must not alter `classify`, promotion, contradiction surfacing or the Synthesis consumption surface; it is an additive analytical plane over the same records.

## 5. Recommendation

**Route to a future definition act.** Recommended posture: a WS-G successor design act (or the F:13 backlog candidacy TR-8 already records) titled for a *Tension Derivation Model over the Relationship Graph*, consuming this report's placement determination and conditions. Until such an act is commissioned and ratified, tension remains what it is today: a provider-disclosure obligation in the live surface and a dormant, preserved programme concept.

## 6. Determination

Synaptic is the correct home for tension **derivation** as a derived, recreatable analytical signal over relationship state — placed there by ownership logic (F:3 §7/§8), by existing computational primitives, and by the failure of every alternative placement. The extension is **advisable but not yet authorised**: it requires its own definition act, must never persist authoritative tension records, and must keep governance-side registration authoritative. Determination: **PLACEMENT CONFIRMED — DEFINITION ACT REQUIRED**.
