# WS-B-1-D4 — Confidence Representation Audit

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (PASS WITH CONDITIONS; WS-B-1 COMPLETE · ACCEPTED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: Authoritative Confidence Foundation deliverable (WS-B-1-D4) -->
<!-- Conditions: COND-B1-A (RA-C1..C5 active obligations), COND-B1-B (confidence class-owned), COND-B1-C (DP-UE-D sole Understanding Confidence path), COND-B1-D (F-1..F-11 traceable until dispositioned) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/ (candidate original preserved) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Every finding re-verified this session at the cited file + locator. Generated contract files are DO-NOT-EDIT; all remediation is register/family-level under an Authority act (GR-7). No silent conversion is performed or proposed (CONF-10).

---

## 1. Audit scope

All confidence-bearing structures and implementations across the Lattice estate, audited against CONF-7 (decimal 0.0–1.0 canonical), CONF-8 (integer scales prohibited), CONF-9 (continuity) and CONF-10 (audit of integer/bucketed/derived/presentation-only structures; no silent conversion).

## 2. Findings

**F-1 — ConfidenceValue is structure-only; no range or format rule exists.**
`lattice/contracts/register.yaml` L167–184: `ConfidenceValue` is a member of `type_vocabulary` (L181); it is abstract and "carries structure only, defines no meaning". No range rule, format rule or canonical-rendering rule exists anywhere in the register.

*Effect:* CONF-7 has no contract-level enforcement surface.

**F-2 — The generated validator admits any non-empty scalar as confidence.**
`lattice/internal/contract/gen/latticecontracts_gen.go` `validateValue` L2185+: `ConfidenceValue` is treated identically to Text/Identifier — any non-empty scalar passes. `"high"` and `"4"` would be admitted today.
*Remediation path:* register/family YAML amendment + regeneration via Authority act. The generated file is DO-NOT-EDIT.

**F-3 — Generated Go representation is string.**
`lattice/internal/registergen/model.go` L443–446: `ConfidenceValue` maps to Go `string`. There is no numeric type, no range type, no canonical-form type.

**F-4 — Operator validation returns the request string verbatim (no canonical rendering).**
`lattice/internal/operator/craft.go` L69–82: `confidenceOf` parses the value as a float, rejects values outside [0,1], but returns the **request string verbatim**. `"0.860"`, `"0.86"` and `"8.6e-1"` persist as three distinct stored values for the same number.

*Effect:* CONF-7's canonical decimal representation is not achieved at storage level; CONF-9 continuity is unharmed (values are still decimals) but equality and comparisons are string-brittle.
*Disposition required:* adopt canonical rendering at admission (normalise-and-persist) **or** strict-refuse non-canonical forms — either is a behaviour change requiring explicit Authority disposition; quiet normalisation would violate CONF-10.

**F-5 — CLI `--confidence` is silently discarded by two of three craft classes.**
`lattice/cmd/lattice/lifecycle.go` L108: the `--confidence` flag ("confidence value in [0,1] (default 0.86)") is parsed for all craft classes. `craft.go` ClassPerspective L240–255 and ClassLens L256–272 never consume it; only ClassEngram L273–277 calls `confidenceOf`.
*Effect:* an operator passing `--confidence` to perspective or lens craft receives success with no confidence recorded — a silent-discard defect and an anonymous-data-loss hazard.
*Disposition required (no silent fix, per CONF-10):* options — (a) validate-and-refuse: reject `--confidence` on classes that cannot carry it; (b) extend contracts so Perspective/Lens carry confidence (requires Authority register act; note Perspective/Lens confidence semantics are reserved to CAND-0122 and lens thresholds are already separate fields); (c) accept-and-record-as-metadata (RECOMMENDED AGAINST — it would invent semantics for classes whose confidence classes are reserved).

**F-6 — "Ordinal" tension between the trust-bridge contract and CONF-9.**
`lattice/contracts/families/fb-governance-trust-bridge.yaml` L235–237: Trust Confidence value_rule requires a "non-empty **ordinal** confidence value under the ADR-0117 confidence doctrine". CONF-9 adopts "Confidence is continuous, not categorical". The word "ordinal" is in tension with continuity unless read as modifying the *ADR-0117 doctrine reference* (per-class ownership) rather than the value scale.

*Disposition required:* contract amendment (Authority act) or an interpretive ruling that the ADR-0117 reference governs and the value scale follows CONF-7/9. Note this class is the federation trust plane, which ADR-0134 D3 deliberately keeps as "an ordinal confidence discipline in the ADR-0117 style, never a hidden numeric score" — the fabric plane may be intentionally exempt from knowledge-plane continuity. The Authority should rule on whether the fabric plane inherits CONF-7/9 or retains its distinct ordinal discipline (D13 pack D13-D1 §D1.2 last row).

**F-7 — Understanding Confidence has no carrying structure.**
FA-UNDERSTANDING-EVENT (`lattice/contracts/families/fa-knowledge.yaml` L1067–1274) and ECOS-UNDERSTANDING carry **no confidence field** (verified). D13 DP-5=B ratifies Understanding Confidence as a first-class class; D1 DP-E requires Understanding Confidence values to be copied into the Engram Candidate and/or Understanding Event at construction time.
*Routed:* DG-03/WS-B-4 must resolve the attachment point (register amendment required).

**F-8 — Perspective Confidence Profiles sub-structure deferred in the generator.**
`lattice/internal/registergen/generate.go` L2057–2060: PCP sub-structure "deferred to CAND-0122". DP-1=B adopts canonical + PCP **simultaneously**. WS-B-1 cannot implement PCP semantics (reserved to CAND-0122) but the simultaneity requirement means the deferral must be surfaced to the Authority for reconciliation before WS-C perspective execution.

**F-9 — "0.86" default triplication.**
The string "0.86" appears as the confidence default in three places: `craft.go` L69–82 (`confidenceDefault`), `registergen/generate.go` L718–728 (fixture default), and `lifecycle.go` L108 (CLI help text). No single source of truth; a future canonical-form change must touch all three coherently.

**F-10 — CONF-8 satisfied vacuously.**
The audit found **no integer or bucketed confidence scales** (1–5, 1–10, 1–100) anywhere in the estate. CONF-8's prohibition has no current violation; it becomes a live obligation only if presentation/export formats are added (D1 §4 form rule already covers admission).

**F-11 — No out-of-range or representation tests.**
No test in the estate exercises out-of-range confidence (`confidenceOf`'s rejection path), non-numeric forms, or canonical rendering. Validator fixtures carry only valid placeholders. Test coverage must accompany any register amendment.

## 3. Field inventory (verified)

| Carrier class | Confidence field | Form | Citation |
|---|---|---|---|
| FA-ASSERTION | Canonical Confidence (exactly-one) + Perspective Confidence Profiles | ConfidenceValue | `fa-knowledge.yaml` (FA-ASSERTION entry) |
| FA-ENGRAM | Engram Confidence (exactly-one) | ConfidenceValue | `fa-knowledge.yaml` (FA-ENGRAM entry); craft.go L273–277 |
| FB-TRUST-POSTURE-RECORD | Trust Confidence | ConfidenceValue under "ordinal" rule (F-6) | fb-governance-trust-bridge.yaml L235–237 |
| FF-MATURITY-ASSESSMENT / FF-DISSONANCE-ASSESSMENT | Confidence | ConfidenceValue | ff-* family entries |
| ECOS-UNDERSTANDING | **none** | — | verified absence |
| FA-UNDERSTANDING-EVENT | **none** | — | fa-knowledge.yaml L1067–1274 (F-7) |

## 4. Register amendment list (each requiring an Authority act, GR-7)

1. **RA-C1:** add range + decimal-form + canonical-rendering value_rule to `ConfidenceValue` in `register.yaml`; regenerate the contract layer (closes F-1, F-2, F-3, F-4).
2. **RA-C2:** disposition F-5 per option (a)/(b); implement accordingly.
3. **RA-C3:** resolve F-6 by contract amendment or interpretive ruling recorded against fb-governance-trust-bridge.yaml.
4. **RA-C4:** add the Understanding Confidence carrying structure resolved by DG-03/WS-B-4 (closes F-7).
5. **RA-C5:** reconcile PCP deferral with DP-1=B simultaneity (closes F-8, jointly with CAND-0122).

*End of WS-B-1-D4.*
