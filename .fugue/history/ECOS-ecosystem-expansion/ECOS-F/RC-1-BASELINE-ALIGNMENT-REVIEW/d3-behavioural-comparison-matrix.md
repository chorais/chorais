# RC-1 Baseline Alignment Review — D-3
# Behavioural Comparison Matrix (RQ-3, RQ-4)

Review: AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 (ECOS-ecosystem-expansion)
Origin: RC-1 routed concern, ECOS-F:8:1 (D-CON-1 CR-3)
Status: DIAGNOSTIC — no baseline changed, no ruling amended
Date of analysis: 2026-11-27

---

## 1. Provenance of the comparison

**Fact:** Revisions 12, 13 and 14 were never individually committed to lattice — `contracts/register.yaml` has exactly two commits: `8cbf76a` (2026-11-20, register at revision 11) and `68f3ae6` (2026-11-26, register at revision 14, the certified preservation commit). Per-step git diffs 12→13→14 do not exist.

**Fact:** The per-step deltas are nonetheless recoverable in full from two authoritative ledgers: the register's own in-file changelog (`lattice/contracts/register.yaml` L43–150) and the REAL-LAT delta/implementation records (`REAL-LAT-04/D-REAL-LAT-15-behavioural-delta-analysis.md` §1 D-1..D-7, §2; `REAL-LAT-03/D-REAL-LAT-10-implementation-changes.md` L21; `REAL-LAT-04/D-REAL-LAT-16-implementation-changes.md` L18, §1–§8).

The matrix below is therefore evidence-derived from the certified ledgers, not reconstructed from absent git history. Byte-precise verification of the 11→14 span is available via `git diff 8cbf76a..68f3ae6 -- contracts/register.yaml` (lattice repo) if the Authority requires it; it was not needed for the questions put.

Confidence basis: **HIGH (88)** for each row (explicit changelog + delta ledgers agree); the absence of per-step git diffs is a fact, not a gap in this analysis.

## 2. Revision 12 → 13 (REAL-LAT-03, PL-4 trust layer A and provenance chain, ADR-0157)

| Concern | Rev 12 state | Rev 13 delta | Behavioural? |
|---|---|---|---|
| Identity | ADR-0151 identity triple generated per class (namespace = name-family prefix; name = class; version = record's declared document revision) | unchanged | No |
| Addressability | RecordReference locator + authority-designation layers; `authority-designation` closed set | unchanged | No |
| Admission | authority claims admitted unexamined at machinery level | `authority_trust` Layer-A admission gate declared — "the gate refuses, fail-closed (FF-3/FF-9), what was previously accepted unexamined" (`register.yaml` L81–83) | **Yes — behaviour-tightening (fail-closed gate added)** |
| Discovery | unchanged across 12–14 | unchanged | No |
| Trust | no stored machinery | `declared_trust_context` LD-6 declared (`register.yaml` L359–384); no trust persistence/propagation semantics introduced | Declaration only; Layer-B consumption posture unchanged |
| Provenance | not declared | `provenance_chain` machinery block PR-1..PR-6 with answering surfaces (`register.yaml` L222–307) | Declaration added (answers ADR-0157 D-4 verbatim questions) |
| Family governance | unchanged | unchanged | No |
| Federation | unchanged | unchanged | No |
| Seam resolution | no seam concept | unchanged (seam arrives at 14) | No |
| Contract construction | envelope `{revision, type, object}` | machinery blocks added; **no field or class contract change, no source record amended** (`register.yaml` L72–73; `D-REAL-LAT-10` L21) | No |

**Fact:** "Machinery-level declarations only — no field or class contract change, no source record amended" (`register.yaml` L72–73; `D-REAL-LAT-10-implementation-changes.md` L21).

**Finding:** the only genuinely behaviour-tightening 12→13 delta is the **Layer-A `authority_trust` admission gate**: an admission surface that previously accepted authority claims unexamined now refuses them fail-closed. This strengthens fail-closed behaviour; it weakens nothing.

## 3. Revision 13 → 14 (REAL-LAT-04, PL-5 Registry Seam Activation, ADR-0153)

| Concern | Rev 13 state | Rev 14 delta | Behavioural? |
|---|---|---|---|
| Identity | unchanged | unchanged | No |
| Addressability | unchanged | unchanged | No |
| Admission | Layer-A gate (from 13) | unchanged | No |
| Discovery | unchanged | unchanged | No |
| Trust | unchanged | unchanged | No |
| Provenance | PR-1..PR-6 chain (from 13) | unchanged | No |
| Family governance | unchanged | unchanged | No |
| Federation | unchanged | unchanged | No |
| Seam resolution | registry-mode targets blanket-refused (no authoritative consultation state existed) | `registry_seam:` machinery block declared (`register.yaml` L386–478): regime RG-1 (exactness), designation rule, modes (`chorais://` → `canonical-contract-register`; `plugins://` → `none-realised-locally`), `failure_classes: [FF-4]`, six bounds including register pinning | **Yes — governed resolution verdicts replace blanket refusal** ("the previously blanket-refused registry-mode targets become governed resolution verdicts", `register.yaml` L66–67) |
| Contract construction | machinery blocks 12–13 | machinery block + regenerated gen/contracts/fixtures; **no field or class contract change** (`register.yaml` L45; `D-REAL-LAT-16` L18) | No |

**Fact:** seam construction refuses any register revision other than the pinned one (`seam.go` L52–59, L187–192; `register.yaml` L461–464) — the revision value itself is a construction gate at 14 (D-2 §5–6).

**Finding:** the 13→14 delta adds governed Registry Seam resolution where previously only typed refusal existed. Registry Seam resolution as certified exists **only at revision 14**.

## 4. RQ-4: does use of Revision 14 alter any certified behaviour?

**Answer: No. Revision 14 does not alter any certified behaviour — Revision 14 *is* the certified behaviour.** Element-by-element:

| Surface | Impact of Revision 14 | Evidence |
|---|---|---|
| ADR obligations | None. Corpus immutable; register subordinate to records ("divergence resolves to the record", ADR-0140 Determination 11 — `register.yaml` L26–28); 12→14 bumps amended no source record | `register.yaml` L26–28, L45, L72–73, L93; `RESTART-BASELINE-01.md` L129–130 |
| D-CON obligations | None. D-CON-1/2/3 untouched by any register amendment; no reconciliation record reopened | RA closure records; R-1 act §7 L261 |
| Fail-closed properties | **Strengthened, never weakened**: Layer-A gate refuses what was previously accepted unexamined (13); seam FF-4 typed refusal preserved with governed verdicts (14); construction pins fail closed | `register.yaml` L81–83, L66–67, L461–464; `D-REAL-LAT-15` D-1..D-7 |
| Certification claims | None altered. The certified estate fixed by AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01 (hash `68f3ae6…`, L92–98) is the revision-14 tree | `AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` L36–40, L92–98 |
| CP4-C1..CP4-C8 | Floor intact. CP-4 was achieved at ECOS-F:7 (2026-11-22, register then at revision 11); the 12→14 machinery bumps changed no field or class contract and D-REAL-LAT-15 classified document semantics as unchanged except newly declared machinery. The floor obligations are behavioural properties that persist; ECOS-F:8's certification model (DI-A) explicitly extends CP-4 forward onto the certified estate | `Tranche-7-.../closure-record.md` L40, L171; `register.yaml` L45/L72/L93; `D-REAL-LAT-15`; `ECOS-F-8-charter-approval-determination-authority-act.md` §4 (DI-A) |
| Understanding Capability Extension assumptions | **Requires Revision 14.** The approved class consumes Registry Seam resolution (AD-8, M6-7) and PR-1..PR-6 carriage (M6-4) — machinery declared only at revisions 13 and 14. A literal revision-12 generation baseline is **unsatisfiable** for the approved class without re-declaring machinery by hand, which the register forbids ("the register is the only legitimate entry point for contract-surface change"; "the seam is register-declared, not code-invented") | `AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01.md` AD-6/AD-8; `register.yaml` L18–22; `D-REAL-LAT-13` L99 |
| M6 obligations | M6-4 (PR-1..PR-6 provenance + monotonicity) and M6-7 (exclusively Registry Seam resolution) are satisfiable only against revision-14 declarations; all other M6 criteria are revision-neutral | `ECOS-F-8-charter-approval-determination-authority-act.md` §5 (M6-1..M6-10); `register.yaml` L222–307 (13), L386–478 (14) |

## 5. Summary findings

- **RQ-3:** Revisions 12 and 14 differ in machinery declarations only: revision 13 added the provenance chain (PR-1..PR-6), the Layer-A `authority_trust` admission gate, and `declared_trust_context`; revision 14 added the `registry_seam:` block. **No field or class contract changed at either step.** Identity, addressability, discovery, family governance and federation are identical across 12–14.
- **RQ-4:** Using Revision 14 alters no certified behaviour because the certified estate is the revision-14 estate. The material ECOS-relevant consequence runs the other way: a literal Revision-12 generation baseline would be **unsatisfiable** for ECOS-F:8's approved artefact class, whose certification obligations (M6-4, M6-7) presuppose revision-13/14 machinery.

Confidence: **HIGH (88)** overall; each matrix row cites its ledger evidence.
