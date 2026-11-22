# ECOS-F:4:0 — D-5 FABRIC Generation Guard Report

Status: Execution Deliverable (D-5)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening

---

## 1. Purpose

Evidence for activity A-5: qualified-label discipline incorporation, FABRIC-family generation pathway validation, and enforcement that the determined-no-derivation class FABRIC-FF-A cannot generate through any generation path.

## 2. Authority Basis

ECOS-F:4:G-2 (IC-2 Final Review & Naming Determination):

- **IC2-1 (OBS-2)** — qualified-label discipline ratified: `FF-*` identifiers and `FABRIC-FF-*` identifiers both stand; `FABRIC-` is the namespace qualifier; machine surfaces use the qualified form; ADR-verbatim provenance may retain `FF-A/FF-B/FF-C`; **no rename is authorised**.
- The ECOS-F:4 opening determination requires FABRIC-FF-A to be verified absent through an explicit generation guard (M-2 clarification: 42 executable classes + 1 determined-no-derivation class verified absent = 43/43 dispositioned-or-better).

## 3. Delivered Controls

### 3.1 Qualified-label discipline (generator scope)

`validateRegister` rejects any class ID matching the unqualified fabric-label
form — an `FF-` prefix followed by a single segment character (`FF-A`,
`FF-B`, `FF-C` form) — with an error citing IC2-1. F-F family classes
(`FF-EVOLUTION-STATE`, `FF-MATURITY-EVIDENCE`, and peers) legitimately carry
the `FF-` family prefix with longer segments and are **not** rejected. The
rule is precise: only the single-character fabric-label form trips it.

### 3.2 Determined-no-derivation generation guard

`validateRegister` rejects any class with
`status: determined-no-derivation` **and** `generation: active`. FABRIC-FF-A
is registered as `determined-no-derivation` with `generation: deferred`; were
any future register mutation to mark it active, generation aborts with an
error naming the ECOS-F:4:0 A-5 guard. The guard is structural (generator
scope), not incidental to a single pathway.

### 3.3 Validator-scope absence (document scope)

FABRIC-FF-A has no generated class surface: no struct, no registry entry, no
fixtures. A document declaring `type: FABRIC-FF-A` is rejected by the
generated validator as an unknown class (`E-ENVELOPE`). Absence is therefore
enforced at both ends of the pipeline: the generator cannot emit it, and the
validator cannot admit it.

### 3.4 FABRIC-family identifier pathway

`GoTypeName("FABRIC-FF-B")` → `FFB` and `GoTypeName("FABRIC-FF-C")` → `FFC`
via the acronym rule (≤2-character segments carried uppercased), validated by
`TestIdentifierDerivation`. The FABRIC family's generation pathway therefore
produces valid Go identifiers when its classes are realised in later cohorts.

## 4. Test Evidence

All in `internal/registergen/generate_test.go` and `tests/revision_envelope_test.go`, all PASS:

| Test | Control exercised |
|---|---|
| `TestValidateRegisterFABRICControls` — FABRIC-FF-A `generation: active` mutation | guard rejects (`determined-no-derivation`); restoration revalidates clean |
| `TestValidateRegisterFABRICControls` — appended `FF-A` class | qualified-label rejection (`IC2-1` form) |
| `TestValidateRegisterFABRICControls` — appended `FF-EVOLUTION-STATE` class | F-F prefix NOT wrongly rejected |
| `TestDeterminedNoDerivationClassNotAdmissible` | `type: FABRIC-FF-A` document rejected with `E-ENVELOPE` |
| `TestIdentifierDerivation` — FABRIC-FF-B/FF-C | valid FABRIC-family identifiers |
| Register scan | FABRIC-FF-A contributes zero artefacts: absent from gen file, docs, fixtures, manifest, index (16-artefact byte-identity confirms) |

## 5. Result

AC-15, AC-16, AC-17, AC-18 satisfied. FABRIC-FF-A cannot generate through any generation path.
