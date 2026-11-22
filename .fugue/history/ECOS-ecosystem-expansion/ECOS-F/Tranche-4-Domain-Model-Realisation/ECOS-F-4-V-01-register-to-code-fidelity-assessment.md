# ECOS-F:4:V-01 — D-7 Register-to-Code Fidelity Assessment

## Status

Submitted for Authority Disposition Review (ECOS-F:4:V-01 Independent Validation Review). Not self-accepted.

## 1. Objective (AC-21, AC-22, AC-23, AC-24)

Validate the full fidelity chain

```
Register → Generation → Contract → Validator → Fixture → Certification
```

for every realised class, and identify any step where fidelity may degrade.

## 2. Chain Verification

**Register → Generation.** `internal/registergen` generates the entire executable surface from the ratified register (`contracts/register.yaml` + `contracts/families/*.yaml`, Revision 11). Generation is deterministic and byte-stable: `RegenerationGate`, `GenerationDeterministicAcrossRuns` (registergen tests); empty-diff regeneration and byte-identical reruns demonstrated at ECOS-F:4:0 and re-verified at 4:6. Per-field encoding verified non-sampled in D-1 §3 (426/426).

**Generation → Contract.** The contract surface is the generated registry (`latticecontracts_gen.go` L773–1452), registry-as-data; `emitRegistryEntry` (`generate.go:1041–1075`) is the sole emitter. Registry set == register implemented set (D-1 §2). Revision envelope `[1..11]` carried in `supportedRevisions` (gen file L1455) and enforced per document.

**Contract → Validator.** `ValidateLatticeDocument` (L1500) → `validateObject` (L1584) → `validateValue` (L1611) → `validateReference` (L1686–1735). Nine rule families, including `E-MISSING-REQUIRED` (structural presence over all `cc.Fields`, L1604–1608), `E-REF-TYPING` (IR-3 embedding prohibition; IR-4 target-class restriction; reference shape). The validator consumes only registry data — no parallel rule source exists.

**Validator → Fixture.** Fixtures are generated with per-class anchors derived from register authority (`fixtureAnchorsFor`, `generate.go:757`, driven by register `required`/cardinality data). Corpus: 401 fixtures, every realised class carrying one positive and ≥6 rejection families targeted at its own registry entry (D-6 §4); index complete, 0 orphans.

**Fixture → Certification.** Fresh conformance this review: 401/401 PASS on each certified provider (D-5 §2); certification battery (REGISTER LINKAGE, INDEX, REGENERATION, ERROR TAXONOMY, PATH, DRIFT) PASS at ECOS-F:4:6.

**Surface reconciliation (AC-22, AC-23).** Crosswalk 43 rows (42 active + FF-A deferred), manifest 42 class entries + derivation status 42/0/0/1, generated docs 44 files, registry 42 entries — all reconciled against the register (D-1 §2).

## 3. Fidelity Degradation Points (AC-21 — honestly recorded)

Each identified point is assessed for faithfulness; none is a defect:

| # | Degradation point | Nature | Why faithful | Where evidenced |
|---|---|---|---|---|
| 1 | Identity fallback for 5 register-unmarked classes | Register leaves `IdentityField` empty; runtime resolves via unique exactly-one `Identifier` | Previously accepted corrective posture (OBS-4:3-A, OBS-4:4-A); fail-closed on ambiguity | D-1 §6 |
| 2 | Required-ness encoded structurally, not as a registry key | Registry emits no `Required`; presence enforced by `validateObject` over all fields | Register is universally required, so full-responsibility admission (ADR-0116 D-3) is equivalent and omission-proof | D-1 §4 |
| 3 | 9 untyped reference fields accept any target class at runtime | Validator restricts only when `TypedTargets` present | Register itself declares no targets for these fields — runtime cannot exceed register authority | D-2 §2.4 |
| 4 | `RecordReference` + `zero-or-more` effectively caps at zero-or-one | Type shape forbids sequences under `RecordReference` | `RecordReferenceSet` is the register's list form; the pairing is register-ratified | D-2 §3.1 |
| 5 | Revision envelope `[1..11]` | Documents outside the envelope rejected | Ratified envelope, version-violation fixtures evidence rejection per class | D-6 §4 |
| 6 | FABRIC-FF-A guard | Determined-no-derivation class never generates | Binding determination D-FAB-4; guard machinery and admission test | D-1 §2, D-3 §5 |

## 4. Findings

- The chain is single-authority end to end: register → generator → registry → validator → fixtures → certification, with no parallel rule source at any stage.
- 0 fidelity breaks. 6 degradation points recorded, all register-ratified and previously evidenced; each now carries an explicit fidelity assessment rather than implicit acceptance.
- Crosswalk, manifest and certification-path reconciliation complete (AC-22, AC-23, AC-24).

## 5. Acceptance Criteria Dispositions

| AC | Requirement | Disposition |
|---|---|---|
| AC-21 | Register-to-code verification complete | PASS — §2 chain verified per stage; §3 degradation points assessed |
| AC-22 | Crosswalk reconciliation complete | PASS — 43 rows reconciled |
| AC-23 | Manifest reconciliation complete | PASS — 42 entries + status line reconciled |
| AC-24 | Certification-path reconciliation complete | PASS — fixture anchors → registry → certification battery traced |

## 6. Completion-Statement Contribution

Register-to-code fidelity is established across the full chain with all degradation points made explicit and assessed faithful. This assessment feeds D-8.
