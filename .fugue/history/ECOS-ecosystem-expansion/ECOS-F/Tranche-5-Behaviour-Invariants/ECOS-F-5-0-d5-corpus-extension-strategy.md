# ECOS-F:5:0 — D-5 Corpus Extension Strategy

## Status

Submitted for Authority Acceptance Review (Commission S-5; AC-15).

Strategy only. No fixture is created or modified by this work unit;
behavioural fixture population is ECOS-F:5:4 under separate commission
(with per-family populations at 5:1..5:3 acceptance evidence).

## 1. Inherited Corpus Architecture (preserved, not modified)

The ECOS-F:4 conformance corpus — verified at CP-1 and V-01 — is:

```text
lattice:tests/fixtures/generated/   401 fixture files + index_gen.yaml
                                    (402 files; 401 index entries;
                                    0 orphans)
   42 positives  — one per implemented class
   359 negatives — rejection paths incl. 42 version-violation
                   negatives (one per class, revision 99)
Generation        mechanical, via the registergen machinery; outputs
                  never hand-edited (ECOS-F:4 discipline)
Certification     cmd/certify gates: REGISTER LINKAGE · INDEX ·
                  REGENERATION · ERROR TAXONOMY · PATH · DRIFT ·
                  CERTIFICATION (CP-1 C-7 battery)
Byte stability    regeneration empty-diff; deterministic reruns
```

## 2. Representation

```text
RE-1  Behavioural fixtures are register-shaped records exercising
      recorded semantics: positive evaluation populations, negative
      evaluation populations (expected semantic rejection per
      owning doctrine), fail-closed populations (per ADR-0134 D3–D4
      trust doctrine and ADR-0133 visibility doctrine), and
      boundary populations (ladder transitions, lifecycle states,
      collection membership/split/merge, relationship acceptance
      states).
RE-2  Each behavioural fixture carries provenance metadata binding
      it to: the behaviour inventory entry (INV-B-1..B-12, INV-X-12),
      the owning ADR, and the register class(es) exercised. No
      fixture exists without inventory traceability.
RE-3  Expected outcomes are recorded as fixture-declared evaluation
      expectations (propose/reject/fail-closed), not as executable
      assertions inside fixtures — evaluation logic remains engine
      code, never fixture content.
RE-4  Ghost-identifier and untyped-reference populations
      (OBS-V-01-B/D posture) are represented only as evaluation
      populations; they never alter layer-1 admission fixtures.
```

## 3. Generation

```text
GE-1  Fixtures are generated mechanically by extending the existing
      registergen-based machinery; hand-editing of generated output
      remains prohibited (ECOS-F:4 discipline preserved).
GE-2  Generation is deterministic: identical inputs produce
      byte-identical fixtures; corpus-extension runs are rerun and
      diff-verified like the CP-1 C-2 regime.
GE-3  The extension machinery ADDS fixtures and index entries and
      never alters existing layer-1 outputs (charter E-3; CP-2 C-3).
      Layer-1 surfaces — generated contracts, existing fixtures,
      docs, manifests — remain byte-identical throughout ECOS-F:5
      (empty-diff regeneration is the standing proof).
GE-4  Where extension machinery touches generator or store
      internals, charter Constraint C-9 applies: direct tests
      supplement indirect coverage within that work unit's evidence
      (OBS-V-01-F / SI-4).
```

## 4. Organisation

```text
OR-1  Behavioural fixtures join the generated corpus under
      tests/fixtures/generated/ with behaviour-scoped naming that
      keeps layer-1 structural fixtures and layer-2 behavioural
      fixtures distinguishable at a glance and by tooling.
OR-2  Organisation mirrors the D-1 inventory: per behaviour
      (INV-B-1..B-12, INV-X-12), per family where family-scoped
      (5:2 family behaviours; 5:3 trust/visibility/X-12), per
      provider where provider-scoped (restart populations).
OR-3  Cross-component populations (RA-1 constraint) are organised
      and labelled as such; untyped-reference populations (RA-2)
      likewise.
```

## 5. Indexing

```text
IN-1  index_gen.yaml remains the single index; every behavioural
      fixture gains an index entry at generation time; 0 orphans is
      a standing invariant of every expansion (CP-2 C-3; AC-19).
IN-2  The INDEX certification gate continues to run unchanged; a
      behavioural expansion that breaks index integrity fails the
      gate and fails CP-2 via the CP-1 floor (X-3).
```

## 6. Certification

```text
CE-1  Behavioural fixtures certify through the CP-2 battery (C-1..
      C-8) with the CP-1 battery standing as the floor (C-5): the
      full CP-1 gate set re-executes over the expanded corpus at
      every behaviour advance (charter O-5).
CE-2  Per-family behavioural suites (positives, negatives,
      fail-closed) certify at 5:1..5:3 acceptance evidence and
      consolidate at 5:4 conformance and 5:5 CP-2 execution (X-1:
      once, complete, non-sampled).
CE-3  Provider-scoped populations feed pairwise provider equivalence
      and SD-1 restart validation per provider (CP-2 C-6; P-CON-05).
```

## 7. Tracing

```text
TR-1  Fixture ↔ inventory entry ↔ owning ADR ↔ register class is a
      closed traceability chain for every behavioural fixture
      (RE-2); the chain is machine-checkable from index metadata.
TR-2  Routed-obligation fixtures (OBS-4:3-C/4:4-C
      Sequence-of-ClosedEnumValue membership; TemporalInstant) trace
      explicitly to their D-3 reconciliation entries and to M3-3.
TR-3  No fixture is created without a recorded behaviour-inventory
      entry; the D-1 inventory is the expansion authority.
```

## 8. Preserved Discipline Properties

| Property | Mechanism | Consistency with CP-1 discipline |
|---|---|---|
| 0 Orphans | IN-1/IN-2 single-index invariant | CP-1 C-4 discipline (401/401, 0 orphans) |
| Determinism | GE-2 deterministic generation + rerun diff verification | CP-1 C-2 byte-stability regime |
| Traceability | RE-2 + TR-1..TR-3 closed chains | CP-1 C-1 crosswalk/manifest reconciliation regime |
| Byte Stability | GE-3 add-only extension; layer-1 empty-diff standing proof | CP-1 C-2/C-3 envelope discipline |

## 9. Disposition

**Corpus Extension Strategy — ESTABLISHED.** Execution of the strategy
begins at ECOS-F:5:1 acceptance evidence and consolidates at 5:4/5:5,
each under separate commissions.
