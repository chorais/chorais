# SYN-I05-D4 — Vocabulary Governance Specification

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D4 (act §"Required Deliverables"; binds WSG-SYNP3 relationship vocabulary governance)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable specifies the governed relationship vocabulary as realised in `internal/synaptic/vocabulary.go`: the approved relationship language, its extension mechanism, versioning and deprecation model (act WSG-SYNP3 objective: "Outcome: Governed relationship language").

## 2. Vocabulary of record (Fact)

`VocabularyOfRecord = "synaptic-vocabulary-v1"`, pinned in the service identity block of every invocation.

**Canonical members (13 core + 6 extended = 19, exact-match):**

- Core (F:3 §9; Implementation-05 act): `Supports`, `Contradicts`, `Corroborates`, `Challenges`, `Derived-From`, `Causes`, `Depends-On`, `Influences`, `Supersedes`, `Related-To`
- Extended (commission vocabulary ∪ pathfinder participation-pin reconciliation): `Contains`, `References`, `Governs`
- Negation family (A1 CE-2 — explicit negation is a governed first-class form, never a hidden contradiction): `Does-Not-Cause`, `Does-Not-Support`, `Does-Not-Depend-On`, `Does-Not-Influence`, `Does-Not-Derive-From`

**Inference (reconciliation posture):** the extended set is the declared reconciliation of the Implementation-05 commission vocabulary with the pathfinder participation pin `{Supports, Contradicts, Corroborates, …}` (vocabulary.go header; WSG-SYNP5 surface candidates). No predicate outside this set auto-enters the language.

## 3. Alias map (Fact)

`VocabularyAliases` resolves declared spelling variants deterministically to canonical members (e.g. `causes → Causes`, `depends_on → Depends-On`, `does_not_cause → Does-Not-Cause`). Alias resolution is **disclosed, never erased**: the submitted spelling participates in the lineage digest (`submissionDigest`) and is surfaced via `Outcome.AliasResolved` (vocabulary.go comment; outcome field, D2 §5).

## 4. Extension mechanism (Fact)

An unknown spelling triggers **vocabulary review**, never silent adoption (SYNP3-T2). Verified (`03-relate-vocabulary-review.txt`): predicate `weirdly-related-to` → `classification: REVIEW REQUIRED`, reason *"unknown predicate … is not a member of vocabulary synaptic-vocabulary-v1: vocabulary extension requires review (SYNP3-T2)"*. Extension is therefore a governance act that amends the vocabulary of record — the runtime proposes, governance decides (ADR-0124 D-3 posture).

## 5. Deprecation model (Fact)

`RetiredVocabulary` holds spellings retired by vocabulary governance. The spelling `type` is retired at vocabulary v1: it entered programme history as the generated-fixture placeholder relationship type and is not admissible language of record (vocabulary.go §90–97). A retired spelling AUTO REJECTS with the prohibited-set reason (SYNP3-T3). Verified (`04-relate-retired-predicate.txt`): predicate `type` → `classification: AUTO REJECT`, reason *"retired predicate 'type' is not a member of vocabulary synaptic-vocabulary-v1: the spelling was retired by vocabulary governance (SYNP3-T3)"*.

## 6. Versioning model (Fact + Inference)

The vocabulary is versioned as `synaptic-vocabulary-v1` and version-pinned in the identity block, in each classification reason string, and in governance decision records. **Inference:** future extension (e.g. ratification of a reviewed predicate) is a vocabulary-version bump with a new pinned constant — the version travels with every decision record, so any historical relationship remains explainable against the vocabulary version that classified it (replay/audit posture, ADR-0118 lineage discipline).

## 7. Vocabulary audit trail (Fact)

Every outcome carries `CanonicalPredicate` and, when an alias resolved, `AliasResolved: true` with the submitted spelling retained in the lineage digest (TM-11 vocabulary-governed evidence: verified in `01-relate-auto-accept.txt` — `canonical predicate: Causes` — and in the classification reason quoting the approved vocabulary member).

## 8. Acceptance-criteria coverage

SYNP3-T1 approved predicate accepted — verified (`01-`). SYNP3-T2 custom predicate generates vocabulary review — verified (`03-`). SYNP3-T3 retired predicate warns/rejects — verified as AUTO REJECT (`04-`). Determination: **REALISED**.
