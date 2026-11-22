# ECOS-F:5:3 D-3 — X-12 Estate Policy Pack Behaviour Implementation Report

Work unit ECOS-F:5:3 Trust & Visibility Behaviours; scope S-3 (X-12
Estate Policy Pack Consumption Behaviours). Deliverable D-3 per the
commission. Status: Submitted for Authority Disposition Review (no
self-acceptance).

## 1. Deliverable Identity

| Item | Value |
|---|---|
| Obligation | X-12 Estate Policy Pack (accepted disposition: destination ECOS-F:5:3 Trust & Visibility Behaviours) |
| Register class | FE-HEALTH-RECORDS (Register Revision 11) |
| Owning ADR | X-12 disposition (ECOS-F:5:3); absence doctrine ADR-0138 D-1 |
| Implementation | `lattice/internal/behaviour/estate.go` (150 lines, new) |
| Binding | `behaviour.go` handler: FE-HEALTH-RECORDS ESTATE-POLICY |
| Disposition | DISP-ESTATE-POLICY-CONSUMPTION (`ESTATE-POLICY-CONSUMPTION`) |
| Surface | `estate-policy/consumption` |
| Tests | `estate_test.go` (109 lines, new); 5 tests, all PASS |

## 2. Destination Integrity

The X-12 disposition act (recorded by programme record) determined X-12
INCLUDED IN ECOS-F:5 SCOPE with authoritative destination ECOS-F:5:3
Trust & Visibility Behaviours. This work unit implements exactly that
destination: executable runtime consumption behaviour over the
FE-HEALTH-RECORDS estate-policy surfaces. The obligation was not
silently inherited, silently discarded or left ambient — it is
implemented, tested and evidenced.

## 3. Evaluation Order (deterministic)

`estatePolicyConsume` resolution order:

1. **X12-BASIS-PRESENCE** — basis nil/empty → PASS ("no policy, no
   health record and no obligation (ADR-0138 D-1)") +
   X12-CONSUMPTION-POSTURE OBSERVATION ("surfaces not bound") + return.
   Non-empty → PASS ("%d estate policy entries recorded").
2. **Per-entry consumption** (document order; fixed detection order
   vitality → retention → decay; case-insensitive detection over keys
   and scalar values via `policySurfaceText`/`walkMappingScalars`):
   - vitality declared → **X12-VITALITY-CONSUMED** OBSERVATION (vitality
     evaluation governance-configured).
   - retention declared → **X12-RETENTION-CONSUMED** OBSERVATION
     (per-estate retention referenced through the record's Record
     Classification under governance policy).
   - decay declared → **X12-DECAY-CONSUMED** OBSERVATION (decay
     consequences bind to relationship (B-3) and lifecycle (B-5)
     behaviours under governance policy).
   - no recognised surface → **X12-POLICY-UNRESOLVED** OBSERVATION
     (entry index; surface set governance-owned; nothing silently
     dropped).
3. **X12-CONSUMPTION-POSTURE** (OBSERVATION) — policy values never
   evaluated into grants (Engines Propose, Governance Decides);
   consumption binds to this event and is never cached.

## 4. Structural Notes

- `estatePolicyEntries` returns basis entries in document order for
  mapping or sequence form; a nil/empty node yields zero entries; any
  other non-empty node is returned as a single entry so it cannot
  disappear silently.
- The shared `consumeEstatePolicyHook` (trust.go) additionally records
  X12-CONSUMED on trust and visibility evaluations when an
  `estate_policy` action parameter is supplied — the accepted
  disposition's consumption surfaces are reachable from both B-6 and
  B-7 evaluation events, and consumption is always event-bound.

## 5. Governance Posture

No X-12 outcome grants anything. All consumption outcomes are
OBSERVATIONs; zero proposals are emitted by the estate-policy surface
(tested). Layer-1 authority, register content and governance boundaries
untouched.

## 6. Verification

- `TestEstatePolicyEmptyBasis` — accepted fixture; empty basis lawful.
- `TestEstatePolicyConsumesDeclaredSurfaces` — all three surfaces
  consumed, no grants proposed.
- `TestEstatePolicyUnresolvedSurface` — unknown surface recorded, never
  dropped.
- `TestEstatePolicyDeterminism` — byte-identical evidence across runs.
- `TestEstatePolicyRetentionReferencesClassification` — retention detail
  references the record's Record Classification.
- `TestTrustEstatePolicyHook` — X12-CONSUMED hook on trust evaluation.
