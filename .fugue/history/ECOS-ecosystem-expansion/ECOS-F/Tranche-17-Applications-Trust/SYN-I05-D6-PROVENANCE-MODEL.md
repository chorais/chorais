# SYN-I05-D6 — Relationship Provenance Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D6 (act §"Required Deliverables"; binds WSG-SYNP6 provenance model)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the realised relationship provenance model: source attribution, evidence lineage, derivation tracking, mutation history and auditability (act WSG-SYNP6 objective: "Outcome: Full relationship traceability").

## 2. Provenance classes of record (Fact)

The declared provenance class is a **closed set** (`ProvenanceClasses`): `Content Derived / Understanding Derived / Synaptic Derived / User Created / Human Classified / AI Classified` (ADR-0140 D-6 closed-enum discipline). The submission surface accepts only members of this set (SYNP6-T1: original source visible).

## 3. Provenance record content (Fact — verified `20-explain-accepted-relationship.txt`)

Every relationship exposes its provenance through `relationship-explain`:

```
provenance: created_at=2026-12-11T13:23:46Z
provenance: declared_trusted=true
provenance: executed_by=lattice-synaptic
provenance: pipeline=synaptic
provenance: policy=synaptic-governance-policy-v1
provenance: requested_by=lattice-synaptic
provenance: source_actor=doc:EX-SUN
provenance: source_class=User Created
provenance: trust_context=declared — the trusted declaration is recorded, never converted into a verdict (ADR-0134 LD-6)
provenance: vocabulary=synaptic-vocabulary-v1
```

**Fact:** the trust posture is *declared* trust — recorded as a classification input, never converted into a verdict (ADR-0134 LD-6). The policy and vocabulary versions travel with the record, so any historical relationship is explainable against the exact policy that classified it.

## 4. Mutation history (Fact — realised as lineage, never overwrite)

Relationships are never silently overwritten (act §SYNAPTIC ENTITY MODEL, "Relationship Revision"). Realised mechanism: a new claim about an existing relationship enters governance as a **revision candidate** (Stage 3 similar-match / revision path, `graph.go`), and the successor carries **Derived-From lineage** to its predecessor (D8 §4). Confidence history is preserved on reversal: the CE-3 reason text records both declared confidences and both records persist (evidence `13-ce3-beta-reversal.txt`; TM-9 revisions retained).

**Fact:** the estate relationship record is admission-floored with `Derived From` lineage references required (ADR-0116 D-3 floor), so no accepted relationship can exist without a lineage anchor.

## 5. Evidence lineage (Fact)

Declared evidence identifiers persist as a trace hop of their own: `trace step [evidence] FA-ASSERTION/asrt-orbit-001: declared supporting evidence of the relationship` (evidence `21-trace-accepted-relationship.txt`). Evidence answers the PR-4 provenance question of the admission floor (ADR-0157). On contradiction entities, the challenging submission's declared evidence is carried into the entity's Evidence references (D5 §2).

## 6. Derivation tracking (Fact)

The full promotion chain is reconstructable without external investigation (A1 AC-11):

```
Relationship rel-act-b8b6c381… → Decision rel-decision-b8b6c381… (policy, attribution, timestamp)
→ Assertion rel-assert-b8b6c381… → Candidate rel-cand-b8b6c381… → Evidence asrt-orbit-001 → Source doc:EX-SUN
missing links: none — the chain reconstructed in full
```

Verified `21-trace-accepted-relationship.txt` (TM-8/TM-23). Where lineage is genuinely absent, trace **discloses the missing link rather than fabricating it** (fail-closed disclosure): `22-trace-missing-links.txt` — *"missing link: declared evidence FA-ASSERTION/fa-assertion-000 does not resolve in the declared estate (disclosed, never fabricated)"*.

## 7. Provenance conflict integrity (Fact — A1 CE-7)

Identical relationships carrying different declared provenance chains are **both retained**; provenance never collapses to the last writer (`19-ce7-beta-different-actor.txt`: *"provenance chains are retained in full, no provenance collapse"*). Competing provenance on a contradiction is visible via the entity's contradicts references (SYNP6-T3).

## 8. Auditability requirements (Fact)

- Every decision record carries: policy, attribution, timestamp, subject reference (trace step `[decision]`).
- Every outcome names its persisted records (`persisted: CLASS/ID` lines).
- Attribution discipline: the CLI declares its own actor (`RequestedBy/ExecutedBy = lattice-synaptic`); no reviewer or approver is ever fabricated (D1 §6; declared-surface-actor posture).

## 9. Determination

Full relationship traceability — source, evidence, derivation, mutation history and audit — is realised, with fail-closed disclosure where lineage is absent. Determination: **REALISED**.
