# ECOS-F:9:4 — D-6: Replay Integration

> Deliverable of ECOS-F:9:4 (commission §4 D-6). Executor: Fugue agent ·
> Date: 2026-11-27. Commission objectives served: §3 (AC-9-4-6; REQ-9-08
> demonstrably enforced through the certified replay estate).
>
> **Status: REALISATION CANDIDATE** — executable, committed, gated; not
> ratified.

## 0. Position in the estate

D-6 realises REQ-9-08 (replay doctrine; M7-6): the engine consumes the
certified replay doctrine (RP-1..RP-6, FM-1..FM-5 lineage from the
certified ECOS-F:8 replay estate) but recreates no replay machinery of
its own. Re-evaluation replay is the deterministic re-execution of an
evaluated request over its fully pinned replay context, compared
against the Canonical Evaluation Digest.

## 1. The replay context (INV-9-16)

Every record's `Replay Context` is a non-empty mapping carrying,
per the F-ECOS-REEVAL contract:

- **resolver-state** — the explicitly pinned resolver state in which
  **nil-resolver is a valid pinned value** (INV-9-16 as written; the
  AUTHORITY-VL-9-DISPOSITION-01 posture honoured at construction, not
  left to future work). Any pinned value — including `"nil"` — is
  valid; *absence* is the FM-1 failure.
- **trigger-state** — the pinned trigger origin.
- **input-digests** — per-input digest pins (canonical content digest
  for Understanding inputs; identity-carriage pins for non-Understanding
  inputs — CR-9).
- **scope-content** — the pinned requested scope content.
- **rule-set** — `E1-successor,E2-review-due,E3-default@ECOS-F:9:4` (the
  derivation rule set in force at construction).

No unpinned ambient input exists; an unpinable required input fails
closed typed and is never approximated or substituted.

## 2. The replay phases (P-1..P-4)

`Engine.Replay(rec, useInputs)` executes four phases, every one
fail-closed typed:

- **P-1 — carriage pinning validation.** Every replay-context element
  must be present and non-empty (resolver-state, trigger-state,
  input-digests, scope-content, rule-set); a missing element is FM-1.
  The pinned resolver-state value is validated for presence only — nil
  is a valid pinned state.
- **P-2 — deterministic re-execution.** The request is reconstructed
  from the pinned trigger origin (parsed back into a typed reference),
  the pinned inputs and the pinned scope; `derive` and `construct` are
  re-executed **without admission**. Any derivation or construction
  failure is FM-1; an unparseable trigger origin is FM-1.
- **P-3 — trust re-evaluation at the replay use point.** The use-time
  Layer-B evaluation is re-executed with the replay caller's inputs; a
  refusal is FM-4. Verdicts are never replayed (REQ-9-07 posture holds
  at replay).
- **P-4 — comparison and evidence.** The recomputed record's Canonical
  Evaluation Digest is compared against the carried digest; divergence
  is FM-2 with the RO-5-divergence posture wording. Divergence is never
  retried, degraded or repaired (INV-9-9; the VL-10 narrowed digest
  posture — digest *presence* demonstrated, digest *validation*
  partially demonstrated).

The `ReplayReport` carries the identity, the phases completed, the
carried and recomputed digests, the digest-match result and the
trust-re-evaluated-at-replay-use-point flag.

## 3. Boundary postures honoured at replay

- `scanAllCarriage` verifies the admitted record carriage is clean of
  the trust/machinery vocabulary (T-DARK-4 SR-5: the DP-6 posture —
  `dp-6` source-mapping vocabulary absent; boundary identifiers remain
  the canonical B-1..B-5 surface with DP-6-5 as source mapping only).
- Trust is re-evaluated at the replay use point and never carried from
  the original run (P-3; T-DARK-3: a replay over refused inputs is
  FM-4).
- Replay persists nothing: the recomputed record is never admitted
  (P-2 constructs without admission).

## 4. Verification anchors (T-DARK-2; T-INT-5)

- **T-DARK-2** — the replay-corruption corpus: missing resolver-state
  → FM-1; missing scope-content → FM-1; inconsistent pinned inputs
  (recomputation diverges from the carried digest) → FM-2; corrupt
  trigger origin → FM-1. **Nil-resolver proceeds and digest-matches**
  (the VL-9 observation honoured at realisation).
- **T-INT-5** — the replay-compatibility corpus: the engine replays a
  re-evaluation whose pinned inputs are accepted Understanding
  artefacts consumed through the certified understanding replay
  posture — the deterministic producer, seam resolution and
  digest-comparison behaviour are the certified F:8 replay estate's,
  consumed unchanged.

## 5. Finding

**F-9-4-D6-1.** Replay doctrine is fully integrated (REQ-9-08
demonstrably enforced): the replay context is fully pinned with
nil-resolver validity explicit, re-execution is deterministic and
digest-compared, trust is re-evaluated at the replay use point, and
every corruption path fails closed typed (AC-9-4-6, AC-9-4-10). The
VL-10 narrowed digest-claim posture is carried forward verbatim.
