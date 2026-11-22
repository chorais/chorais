# ECOS-F:4:0 — D-2 Revision Envelope Validation Report

Status: Execution Deliverable (D-2)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening

---

## 1. Purpose

Evidence that the generation and validation pathways are revision-aware (activity A-2): revisions inside the ratified envelope are accepted and processed correctly; out-of-envelope revisions are rejected with evidenced behaviour; register-scope envelope malformation fails loudly before generation.

## 2. Envelope Definition

Register Revision 6 declares `supported_revisions: [1, 2, 3, 4, 5, 6]` with compatibility support for Register Revisions 1–5 records (ECOS-F:3 acceptance record).

## 3. Generator-Scope Validation (`validateRegister`, pre-generation)

Enforced before any artefact is emitted; violation aborts generation entirely (fail-loud, never partial output):

| Check | Rule |
|---|---|
| Empty envelope | `supported_revisions` empty → reject |
| Envelope floor | any supported revision < 1 → reject |
| Ordering | `supported_revisions` must be strictly ascending → reject otherwise |
| Containment | the register revision itself must appear in `supported_revisions` → reject otherwise |

## 4. Validator-Scope Enforcement (generated)

The generated validator enforces the envelope at admission time via
`revisionSupported(rev)`: a document declaring a revision outside the
supported set is rejected with rule `E-VERSION`, field `revision`. This is
independent of generator state and holds for every document, not only
generated fixtures.

## 5. Test Evidence

### 5.1 Generator tests (`internal/registergen/generate_test.go`)

`TestValidateRegisterRevisionEnvelope` — against the canonical register:

- canonical envelope `[1..6]` passes (baseline assertion);
- envelope `[1..5]` missing the current revision 6 → rejected (`not within supported_revisions`);
- envelope `[0, 6]` below floor → rejected (`below the envelope floor`);
- envelope `[1, 3, 2, 6]` non-ascending → rejected (`strictly ascending`);
- empty envelope → rejected;
- restored envelope re-validated → passes.

### 5.2 Integration tests (`tests/revision_envelope_test.go`)

Documents are mechanical revision-variants of the generated positive fixture
(no hand-authored contract assets):

- `TestRevisionEnvelopeAcceptsRatifiedRevisions` — revisions 1, 2, 3, 4, 5, 6 accepted (six subtests, all PASS);
- `TestRevisionEnvelopeRejectsOutsideRevisions` — revisions 0 (below floor), 7 (above register revision), 99 (generated version-violation probe revision) rejected, each rejection carrying an `E-VERSION` violation (three subtests, all PASS).

### 5.3 Certified fixture corroboration

`negative-version-violation.yaml` (rendered at revision 99) — certification
output: `expected=rejected validator=rejected provider=rejected PASS`.

## 6. Result

All envelope acceptance/rejection pathways evidenced. AC-5, AC-6, AC-7 satisfied.
