# ECOS-F:8:9 — CR-9 Delta Register (Realisation Deltas ΔR-1..ΔR-9)

> Work unit: **ECOS-F:8:9** — Understanding Realisation Activity.
> Commission: **AUTHORITY-ECOS-F-8-9-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-9-commission-authority-act.md`). Date: 2026-11-27.
>
> **IMPLEMENTATION RECORD — FIRST CODE-WRITING WORK UNIT OF ECOS-F:8.**
> This deliverable supersedes the zero-code posture of :8:2–:8:7, which was
> correct for those specification/integration commissions. It produces the
> CR-9 classification register for every admission-affecting delta
> introduced by the realisation (commission §4 UUC/admission obligation;
> commission §6 AC-8-9-3 support), extending the specification-grade
> register of :8:3 (`ECOS-F-8-3-d3-cr9-classification-register.md`,
> Δ1..Δ8) into realisation. It classifies deltas; it introduces no
> behaviour, amends no doctrine, no ADR and no D-CON register, and
> reopens no accepted determination.

---

## 1. Commission question answered

CR-9 (D-CON-1) is the conformance principle **conformance ≠ total
realisation**: consuming a certified surface conforms to it without
totally realising it, and every delta a class introduces against
certified machinery is classified rather than silently assumed. :8:3 D-3
classified the eight admission deltas at specification grade (Δ1..Δ8).
ECOS-F:8:9 realised the class in code; realisation necessarily
introduces concrete deltas against the certified estate that no
specification-grade record covers. This register classifies each such
delta. Every entry states: classification, **revision impact** (none —
the register stays Revision 14, additive in-14 only), and **fail-closed
impact** (no weakening of any fail-closed posture, no new failure
class). Every file fact was verified by direct reading before citation.

## 2. Register construction rule and classification values

The delta set is enumerated from what the realisation actually touched:
the two substrate prefix lists, the generated contract surface, the
family contract authoring, the corpus-constant test maintenance, the
digest mechanism, the scan vocabularies, the F-12 admission/replay
posture, the generated fixture estate and the new package/CLI. No delta
is unclassified; no classification introduces behaviour. Classification
values are consumed from ECOS-CON-ADM-01 §3/§4 and the :8:3 precedent
(none invented): **Conformant**, **Conformant-by-absence**,
**Authorised-behavioural-delta candidate → conformant, no widening**,
**Consumption posture**, plus the realisation-grade value **Realisation
of an accepted obligation** (the delta is the concrete mechanism chosen
for an obligation the accepted corpus already imposes, per :8:1 D-2
§5 posture: a requirement is never a mechanism).

## 3. CR-9 classification register (ΔR-1..ΔR-9)

### ΔR-1 — `ECOS-` added to the two familyPrefix lists

| Field | Classification record |
|---|---|
| Delta | `ECOS-` appended to the recognised family-prefix vocabulary in the Registry Seam's constructor-side prefix resolver and in registergen's validation-side prefix resolver, admitting the ECOS family to seam designation resolution and register validation |
| Surfaces | `internal/registryseam/seam.go` L254–255 (`func familyPrefix`; prefix list carrying `"ECOS-"` at L255; function block L253–261); `internal/registergen/generate.go` L1978–1987 (list carrying `"ECOS-"` at L1981) |
| Classification | **Authorised-behavioural-delta candidate → conformant, no widening** — the :8:1-ratified register family is being admitted to machinery whose per-family behaviour is otherwise unchanged; the additive token is exactly the act the ratified register requires of its consumers. No existing prefix, class or scheme is altered |
| Revision impact | **None.** Register stays **Revision 14, additive in-14**: the seam construction succeeds at Revision 14 (live resolutions report `RG-1 at revision 14`, D-9 §2); `go run ./cmd/registergen -verify` → `REGENERATION GATE: PASS (empty diff)`; no existing class reclassified |
| Fail-closed impact | **No weakening.** The unknown-prefix refusal path is preserved verbatim ("carries no recognised family prefix; fail closed" / "arbitration would not be total"); no new failure class. Every pre-existing prefix resolves exactly as before |
| Provenance | :8:1 D-1 (family ratification); D-1 §3 of this work unit; verified live (seam constructed and resolving at Rev 14) |

### ΔR-2 — `Authority` realised as top-level Text (no Layer-A claim surface)

| Field | Classification record |
|---|---|
| Delta | The `Authority` field is realised as a top-level `Text` (string) declaration rather than a `StructuredRecord` claim surface: generated contract field `{Name: "Authority", Type: "Text", ExactlyOne: true}` (`latticecontracts_gen.go` L872; type field `Authority string` L102) and family contract `type: Text` (`f-ecos-understanding.yaml` L138–142, notes L143–148) |
| Surfaces | Rev 14 `authority_trust` declaration (consumed via :8:3 D-3 Δ8); ECOS-CON-TRUST-01 §3/§4 D2; INV-8-29 |
| Classification | **Conformant-by-absence** — the :8:1 settled posture (preserved through :8:3 Δ8) holds: the class carries no `Authority` StructuredRecord surface, so no Layer-A authority-claim surface is created and the Layer-A gate has no claim to evaluate for this class. Realisation confirms the specification posture rather than departing from it |
| Revision impact | **None** — Revision 14, additive in-14; Layer-A machinery untouched for the authority-claim classes (FA-ASSERTION, FA-RELATIONSHIP, FA-ENGRAM) |
| Fail-closed impact | **No weakening.** The field is required `ExactlyOne` non-empty (PR-1 answerability, `provenance.go` L22–32; empty → F-3, FF-3, fail closed); absence of the StructuredRecord surface removes nothing enforced |
| Provenance | :8:1 D-1 §3.1; :8:3 D-3 Δ8; `f-ecos-understanding.yaml` L138–148; generated contract L102/L872 — all read and verified |

### ΔR-3 — YAML authoring fix in the family contract (backtick-leading rule single-quoted)

| Field | Classification record |
|---|---|
| Delta | The INV-8-2 invariant rule value, which begins with a backtick, is single-quoted in `contracts/families/f-ecos-understanding.yaml` L225–226 (`rule: '`namespace(record) == "ecos/understanding"` for every record of the class (mechanism S; failure typed; trace SP-2 AD-7).'`) — a YAML parse error ("found character that cannot start any token") is repaired by quoting |
| Surfaces | `contracts/families/f-ecos-understanding.yaml` L225–226; the registergen YAML loader |
| Classification | **Conformant (authoring-format fix)** — the rule text itself is unchanged; only the YAML scalar style is corrected so the already-ratified rule parses. No semantic value, invariant or field is altered |
| Revision impact | **None** — Revision 14, additive in-14; the rule content is identical to the ratified text |
| Fail-closed impact | **No weakening; no behavioural effect whatsoever.** A parse-failure-to-parse-success transition of the authoring surface; zero runtime semantics |
| Provenance | File read and verified; regeneration gate PASS (the file loads and generates an empty diff) |

### ΔR-4 — Corpus-constant test maintenance (44-class register population)

| Field | Classification record |
|---|---|
| Delta | Hardcoded corpus constants in three test files updated for the new 44th class family: `internal/behaviour/integration_test.go` L165–174 (`44 / 43 / 1` classes/implemented/determined at L168–170; `288` invariants at L172–173); `internal/semantic/engine_test.go` L65–110 (`44/43/1` at L69; `288` at L73; `KindDoctrineBound: 238` at L82; matrix `rows != 288` at L108); `internal/registergen/generate_test.go` L24–31 (full 44-class register population at L29) |
| Surfaces | The three test files cited; the realised corpus they assert |
| Classification | **Conformant (assertion maintenance, behavioural no-op)** — the tests assert the realised state of the corpus; the constants track the corpus, the corpus does not track the constants. No production code, no register content and no doctrine is touched |
| Revision impact | **None** — Revision 14, additive in-14; the 44/43/1, 288 and 238 counts are the realised in-14 corpus state |
| Fail-closed impact | **No weakening.** The assertions are strengthened coverage of the additive state (a wrong count fails the suite loudly); no failure class changes |
| Provenance | All three files read and verified line-by-line (figures cited above are the verified values); suites pass (`internal/semantic`, `internal/behaviour`, `internal/registergen` all `ok`, D-9 §4) |

### ΔR-5 — Digest mechanism choice: SHA-256 hex over a canonical 18-field digest input

| Field | Classification record |
|---|---|
| Delta | PR-6's change-detectability requirement is realised as SHA-256 (hex) over the canonical YAML rendering of an 18-field digest-input surface — all semantic fields, excluding the digest field itself (self-reference) and `Metadata` (operational, non-semantic, ADR-0140 D-2): `internal/understanding/admission.go` L304–327 (`canonicalDigestInput`, 18 fields) and L329–362 (`ComputeDigest`) |
| Surfaces | ADR-0157 D-4 (the requirement is change-detectability, never a mechanism); ADR-0157 D-8 classification; INV-8-22 (comparison anchor); :8:1 D-2 §R-C5 |
| Classification | **Realisation of an accepted obligation** — the accepted admission contract obliges a verifiable canonical production digest; this is the concrete mechanism chosen, provider-independent (CP4-C6), deterministic (sorted YAML map keys), and consumed by replay comparison. The obligation was already accepted; the mechanism choice is exactly the realisation freedom D-2 §5 of this work unit records |
| Revision impact | **None** — Revision 14, additive in-14; the digest is computed over class content, not over register machinery |
| Fail-closed impact | **No weakening.** Verification fail-closed: a carried-but-unverifiable digest is F-11, FF-9 (`verifyDigests`, `admission.go` L364–379; live negative test `TestAdmitF11DigestUnverifiable`); a replay digest divergence is FM-2, never retried/degraded/repaired (`replay.go` L169–174). No new failure class — F-11 and FM-2 are catalogue classes |
| Provenance | D-2 §5 (this work unit); mechanism verified live — digest `e38956dac9b81ce1…` stable across runs and provider rides (E-1/E-5, D-9 §3) |

### ΔR-6 — V-4 trustMarkers and V-5 machineryMarkers scan vocabularies realised

| Field | Classification record |
|---|---|
| Delta | The accepted V-4/V-5 scan obligations are realised as concrete deterministic token lists: `trustMarkers` (`admission.go` L179–184 — trust verdict/grant, authority grant, acceptance decision, trust interpretation/evaluation/outcome/state/posture) and `machineryMarkers` (L189–192 — engram, governance, lifecycle, trust, re-evaluate, reevaluate, scheduling, projection, stimulus, visibility); scans run over every carriage surface (`checkMustNotTravel` L197–206; `checkAbsenceGuarantees` L210–219; `carriageSurfaces` L228–241) |
| Surfaces | V-4 must-not-travel (F-5, FF-9; INV-8-8; ADR-0157 D-5); V-5 absence guarantees (F-6, FF-8; INV-8-15..8-17, INV-8-26); :8:1 D-6 I-D/I-F |
| Classification | **Realisation of an accepted obligation** — the obligations (no trust content travels; no machinery fields present) were accepted at :8:1/:8:3 grade; the token lists are the realised scan mechanism (key-vocabulary based, deterministic, never evaluating values semantically beyond the marker set). Negative demonstrations exist: `TestAdmitF5MustNotTravel`, `TestAdmitF6AbsenceGuarantee` |
| Revision impact | **None** — Revision 14, additive in-14; class-local scan policy |
| Fail-closed impact | **No weakening.** The scans are additive fail-closed refusals on prohibited content (F-5, FF-9; F-6, FF-8 — catalogue classes); a clean artefact passes unchanged; no failure class added |
| Provenance | `admission.go` L174–219 read and verified; D-2 §3 V-4/V-5 rows (this work unit) |

### ΔR-7 — F-12 admission/replay posture split (pinability presence at admission; FM-1 at replay)

| Field | Classification record |
|---|---|
| Delta | The F-12 replay-input obligation is realised as a two-layer split: at admission, pinability **presence** is enforced (the `Replay Pins` field is contract-required `ExactlyOne` — generated contract L880; `Canonical Input Digests` required at Validate, `provenance.go` L90–100 via `pr6IntegrityContext` L95–98); at replay, each of the nine R-2 required inputs must be pinable to provenance or canonical digest, else typed FM-1 refusal (`replay.go` L92–110, `readPins` L186–236). The split is recorded on the class surface: `F12ReplayUnpinable` (`admission.go` L401–405) |
| Surfaces | :8:1 D-6 I-E (INV-8-21, INV-8-23); :8:5 D-6 FM-1; :8:3 D-2 §4 (admission never resolves references — predecessor/pinability matching is use-time) |
| Classification | **Conformant** — the accepted contract itself separates admission-realisable posture (carriage present, well-formed) from use-time behavioural obligation (each input actually pinable): :8:3 D-2 §4 already fixed that admission never resolves or matches, so predecessor matching — and by the same discipline, per-input pinability matching — is use-time. Both halves are fail-closed typed; nothing is approximated or substituted |
| Revision impact | **None** — Revision 14, additive in-14 |
| Fail-closed impact | **No weakening.** Admission refuses absent carriage (contract ExactlyOne; F-11, FF-9 for digests); replay refuses every unpinable input typed FM-1 (live tests `TestReplayUnpinableInputIsFM1`, `TestReplayNoPinsIsFM1`; E-4 records the path). No new failure class — FM-1 and FF-9 are catalogue classes |
| Provenance | D-2 §2 step 2 (V-6 posture note, this work unit) and D-2 §4 F-12 row; `admission.go` L401–405; `replay.go` L92–110 — all read and verified |

### ΔR-8 — Generated fixture estate: 13 ECOS-UNDERSTANDING fixtures + index rows

| Field | Classification record |
|---|---|
| Delta | The generated validator-fixture estate gained the ECOS-UNDERSTANDING class: **13** generated fixtures (`tests/fixtures/generated/ecos-understanding-*.yaml`) — 2 positive (`positive-full`, `positive-ref-layers`), 11 negative (`unknown-field`, `missing-required`, `cardinality`, `ref-untyped`, `ref-wrong-type`, `ref-embedding`, `ref-locator-malformed`, `ref-designation-vocabulary`, `malformed-value`, `yaml-profile-alias`, `version-violation`) — plus 13 corresponding index rows in `tests/fixtures/generated/index_gen.yaml` L2–38 (expected accepted/rejected with `expected_rule` per row) |
| Surfaces | The generated estate produced by `cmd/registergen`; the fixture corpus consumed by validator/certification/layering tests |
| Classification | **Conformant (generated, verify-clean)** — the fixtures are register-derived generation output, not hand-authored semantics; the regeneration gate passes with empty diff (`REGENERATION GATE: PASS (empty diff)`, D-9 §4) |
| Revision impact | **None** — Revision 14, additive in-14; generated at Rev 14 (each fixture carries `revision: 14`) |
| Fail-closed impact | **No weakening.** The 11 negative fixtures are fail-closed demonstrations of the existing rejection rules (E-UNKNOWN-FIELD, E-MISSING-REQUIRED, E-CARDINALITY, E-REF-TYPING, E-ENUM-MEMBERSHIP, E-MALFORMED-VALUE, E-YAML-PROFILE, E-VERSION); no rule is relaxed and no failure class added |
| Provenance | **Discrepancy recorded:** the commission brief and D-1 §3 describe "12 fixtures"; direct enumeration verifies **13** fixture files and **13** index rows. The verified count (13) is recorded here as governing; D-1's "12" is a count discrepancy in the sibling record, not a semantic difference — the full enumerated set is listed above and is exactly what the index carries |
| Evidence obligation | M6-5 support; regeneration-gate evidence (D-9 §4) |

### ΔR-9 — New `ecos/understanding` package and demonstration CLI

| Field | Classification record |
|---|---|
| Delta | New capability package `internal/understanding/` (11 files: `identity.go`, `provenance.go`, `admission.go`, `artefact.go`, `trust.go`, `resolve.go`, `boundary.go`, `provider.go`, `replay.go`, `evidence.go`, `understanding_test.go`) plus demonstration CLI `cmd/understanding/main.go` (D-8/D-9 execution surface) |
| Surfaces | The layering consumed unchanged: generated contract layer (`internal/contract/gen` — `gen.Understanding`, L94–114), provider layer (`internal/store`, `internal/store/fs` — certified pipeline Construct → Ingest → Validate → Arbitrate → Coerce), seam layer (`internal/registryseam` — consumed, never widened) |
| Classification | **Authorised-behavioural-delta candidate → conformant, no widening** — a new class path attached to the canonical stage names (D-1 §2 layering discipline): no new pipeline stage, no new resolution pathway, no new failure class; every class check is a typed narrowing addition. No existing semantic is altered; the substrate files touched are confined to ΔR-1's additive prefix tokens |
| Revision impact | **None** — Revision 14, additive in-14; the package sources the revision from the seam (`registryseam.RegisterRevision`, `main.go` L63) and never invents one (`artefact.go` L74–82 refuses unsourced revisions) |
| Fail-closed impact | **No weakening.** The package's entire failure surface is typed and fail closed (ET-1/ET-2 taxonomy; F-1..F-12; FM-1..FM-5; FF-x; IX/BV refusals) with denials persisting nothing (INV-8-13); the full-suite run shows zero regressions in any substrate package (D-9 §4) |
| Provenance | D-1 §2/§5 (this work unit); commission §4 UUC-1..UUC-5 → REAL-1..REAL-5; 40/40 package tests and live CLI execution verified (D-9 §2, §4) |

## 4. Register completeness statement

- **Every admission-affecting delta classified.** The delta set is
  exactly ΔR-1..ΔR-9: the two additive prefix tokens (ΔR-1), the
  Authority realisation posture (ΔR-2), the authoring-format fix (ΔR-3),
  the corpus-constant test maintenance (ΔR-4), the digest mechanism
  choice (ΔR-5), the scan vocabularies (ΔR-6), the F-12 posture split
  (ΔR-7), the generated fixture estate (ΔR-8) and the new
  package/CLI (ΔR-9). No other admission-affecting behaviour was
  introduced by ECOS-F:8:9; any future admission behaviour outside this
  set is new Realisation Activity under D-CON-1 and requires separate
  authority commissioning.
- **No stage extension anywhere.** The certified pipeline stages were
  consumed unchanged (D-2 §1); no delta constructs candidate sets,
  selects, consults authority, evaluates compatibility or invokes
  capability.
- **Register stays Revision 14, additive in-14** — verified by the live
  seam resolutions at revision 14, the regeneration gate PASS, and the
  in-14 corpus constants (ΔR-1, ΔR-4, ΔR-8).
- **No fail-closed weakening, no new failure class** — verified per
  entry above and by the live F-7 refusal and E-4 failure-path evidence
  (D-9 §3).
- **Relation to the :8:3 register:** ΔR-1..ΔR-9 are the realisation-grade
  deltas; the :8:3 Δ1..Δ8 specification-grade records remain valid and
  are consumed unchanged. ΔR-2 confirms :8:3 Δ8 in realisation; ΔR-7
  realises the admission/use-time split :8:3 Δ3 anticipated; ΔR-1 is the
  additive act that makes the ratified class reachable at all. Nothing
  in this register reclassifies a :8:3 record.

## 5. Explicit non-claims

- This register classifies; it does not authorise, certify or validate.
  Classification is conformance evidence for Authority review (M6-5
  CR-9 discipline; :8:1 D-7 §4).
- No routed concern is proceeded against or resolved here; the settled
  corpus (SP-1..SP-7, V-1..V-9, PR-1..PR-6, CS-1..CS-10, RP-1..RP-6,
  FM-1..FM-5, B-1..B-5, IP/IX/BV, INV-8-1..INV-8-29) was consumed
  unchanged.
- Nothing herein is Certified or Validated; final certification and
  ECOS-F:8:V-01 remain the Authority's and the validation stage's acts.

*End of D-3-equivalent CR-9 register (ECOS-F:8:9).*
