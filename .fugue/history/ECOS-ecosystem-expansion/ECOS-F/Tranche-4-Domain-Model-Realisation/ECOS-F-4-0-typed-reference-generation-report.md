# ECOS-F:4:0 — D-3 Typed Reference Generation Report

Status: Execution Deliverable (D-3)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening

---

## 1. Purpose

Evidence for activity A-3: typed-reference generation support, typed-target resolution infrastructure, and validation of the reference-generation pathways.

## 2. Delivered Infrastructure

### 2.1 Register model

`Field.TypedTargets []string` carries each field's ratified typed targets. Register Revision 6 contains cross-family typed references (e.g. F-F family fields targeting `FA-ENGRAM`) — these exercised the resolution pathway against real register data.

### 2.2 Resolution validation (pre-generation, fail-loud)

`validateRegister` resolves the known-class set from `AllClasses()` and
requires every `typed_targets` entry on every field of every class to resolve.
Any unresolved target aborts generation with an error naming the offending
`<class>.<field> -> <target>` edges. Silent dangling references cannot reach
emission.

### 2.3 Fixture pathways

The adaptive fixture engine emits reference-pathway negatives where a class
surface carries reference fields (anchors `refKey`/`refIdent`/`wrongTarget`):

- `negative-ref-untyped.yaml` — reference missing `target_class` (E-REF-TYPING, IR-4);
- `negative-ref-wrong-type.yaml` — reference target outside the field's typed targets (E-REF-TYPING);
- `negative-ref-embedding.yaml` — reference embedding content (E-REF-TYPING, IR-3, ADR-0116 D-4).

These were exercised and certified against the realised FA-ASSERTION
population; the pathway is class-general and will engage automatically for
later cohorts whose fields carry references.

## 3. Test Evidence

- `TestValidateRegisterTypedTargetsResolve` (`internal/registergen/generate_test.go`): for every field in the register carrying typed targets, an appended `FA-DOES-NOT-EXIST` target is rejected with `unresolved typed-reference` naming the field; removal restores validity. All PASS.
- Canonical register validation passes with its genuine cross-family targets — the resolution pathway is exercised against real register data every generation run.
- Certified fixture battery: the three reference negatives are rejected by validator and provider alike (`PASS` rows in certification output).

## 4. Scope Note

No new typed-target class was generated under ECOS-F:4:0 (prohibited). The
resolution pathway is validated at two levels: register-scope (generation
fails loudly on dangling targets) and document-scope (generated validator
rejects untyped, wrong-target and embedding references). No unresolved
typed-reference pathway remains (AC-10).

## 5. Result

AC-8, AC-9, AC-10 satisfied.
