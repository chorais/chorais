# ECOS-F:7:4
# D-5 Restart & Inheritance Report (S-4; IO-3, IO-4)

## Status

Deliverable of ECOS-F:7:4 "Corpus & CP-4 Preparation" (Part II of the
Combined ECOS-F:7:3 Acceptance Determination & ECOS-F:7:4 Commissioning
Authority Act; third Fugue-Fast AF-2 activity). This report records
(a) the S-4 conclusion that no SD-1 extension was required, (b) the
fresh three-provider preservation re-execution of the certified 11-phase
SD-1 restart chain, (c) the DI-4 trigger analysis and disposition, and
(d) the inherited-obligations and watch-item posture.

## Part A — S-4 Conclusion: No SD-1 Extension Required

This work unit added three certification-corpus estates
(`tests/fixtures/assessment/`, `tests/fixtures/determination/`,
`tests/fixtures/foundation/`) and three corpus runners only — no
production code, no store change, no new invocation surface and **no
new persisted artefact classes**.

Because no new persisted artefact class was introduced, **no SD-1
extension was required**. The existing certified 11-phase chain is
complete and current for the persisted surface.

In place of an extension, the existing chain was **re-executed FRESH
as preservation evidence**: the chain must still exit 0 end-to-end on
the final code state, proving the corpus additions introduced no
regression into the certified persistence behaviour.

## Part B — Fresh Preservation Re-Execution (11 phases, ×3 providers)

The full chain was executed as a fresh-process chain (persist and
verify in separate OS processes — SD-1 EXECUTED, as preservation
re-execution, not extension):

```text
persist → enumerate-verify → discovery-persist → discovery-verify →
determination-persist → determination-verify → foundation-persist →
foundation-verify → query-persist → query-verify → verify
```

All 11 phases exit 0 on all three providers:

```text
filesystem   /tmp/lattice-cp4-restart-fs      all phases exit 0
sqlite       /tmp/lattice-cp4-restart-sqlite   all phases exit 0
postgres     /tmp/lattice-cp4-restart-pg       all phases exit 0
```

Chain verification totals (fresh, per provider):

```text
enumerate-verify       42 classes
discovery-verify       enumerated=7 expected=7
determination-verify   candidates 5/5, governance 3/3
foundation-verify      FD 5/5, 2/2 executions
postgres final verify  /tmp/lattice-cp4-restart-pg/report.yaml
                       pass: true, failed: 0
```

### Foundation Record SHA-256 Cross-Provider Table

Foundation record SHA-256s are identical across all three providers
and identical to the :7:3 recorded values — cross-provider and
cross-tranche byte determinism of the persisted artefact:

| Record | SHA-256 | filesystem | sqlite | postgres | matches :7:3 |
|---|---|---|---|---|---|
| fd-re-evaluation-trigger-det-001 | `faf4b4633ea3da16…` | identical | identical | identical | YES |
| fd-re-evaluation-trigger-det-002 | `01986c4cde0d61d9…` | identical | identical | identical | YES |

### Three-Way Cross-Provider Comparison

`foundation-compare` over the three per-provider reports:

```text
filesystem vs sqlite      AGREE
filesystem vs postgres    AGREE
sqlite     vs postgres    AGREE
FOUNDATION RESTART EQUIVALENCE: PASS
report /tmp/lattice-cp4-compare.yaml
```

2 executions on each provider, identical reproduction and persistence.

### Live CLI Smoke (production command)

`lattice foundation -provider sqlite -location /tmp/lattice-cp4-restart-sqlite`
was executed through the production command with request
`fnd-cp4-smoke-001`:

```text
candidate   ff-evolution-candidate-det-001      realised
subject     FA-ASSERTION/asrt-det-001           resolved
evidence    FF-EVOLUTION-EVIDENCE/ff-evolution-evidence-det-001
transition  Evidenced → Authorised (stored Evidenced, direction
            promotion, drift false)
linkage     determinations 2 (decisions: accepted, accepted)
assessment  proposals 0
trust       consumed / resolved None
visibility  gated / denied false
governance  proposals 1
FD record   fd-re-evaluation-trigger-cp4-smoke persisted
            sha256 50995cd439f530b66212556932c9ad76678f2a40dd50a359d30da7c23a6c0281
            round_trip_verified true
```

The invocation surface remains production-reachable; the smoke outcome
is full (outcome, transition, linkage, assessment, trust, visibility,
persistence).

## Part C — DI-4 Trigger Analysis (IO-4)

DI-4 (store-semantics modification discipline) remains armed. The
trigger analysis was repeated at execution, as required by the
inherited commission:

```text
internal/store/             UNTOUCHED — no file modified
internal/contract/gen/      UNTOUCHED — no file modified
contracts/                  UNTOUCHED — no file modified
```

No internal/store, internal/contract/gen or contracts/ file was
touched by this work unit. All persistence rode the certified Store
seam; the corpus estates introduce no persisted artefact class and
therefore no admission-policy or generated-layer interaction.

**Disposition: DI-4 NOT ACTIVATED.** DI-4 remains armed with the
:7:0 test budget (W-2) unspent; activation is expected on any future
store-semantics work.

## Part D — Inherited Obligations Posture

```text
IO-1  Trust Never Cached binding          PRESERVED (fresh chain and
                                          CLI smoke: trust consumed,
                                          resolved None, per execution)
IO-2  Assessment Never Grants             PRESERVED (corpus read-only,
                                          strict zero-delta; smoke
                                          proposals 0)
IO-3  SD-1 mandatory                      EXECUTED fresh ×3 providers
                                          (preservation re-execution)
IO-4  DI-4 armed                          NOT ACTIVATED (trigger
                                          analysis above)
IO-5  Register Revision 11 authoritative  UNCHANGED (registergen
                                          -verify PASS, empty diff;
                                          42 classes enumerated)
```

## Part E — Watch-Item Posture

```text
W-1  Register boundary discipline   HELD — Register Revision 11
                                    unchanged, empty generator diff,
                                    42-class enumeration intact
W-2  DI-4 test budget               UNSPENT — budget carried forward,
                                    non-blocking
W-3  R-6 wording                    corpus stayed within the
                                    foundation boundary — no new
                                    persisted artefact class, no
                                    boundary excursion
```

## Exclusions Held (E-1..E-10)

All ten exclusions held: no CP-4 certification execution (E-1), no
governance authority (E-2), no automatic record advancement (E-3), no
lifecycle machinery (E-4), no distributed runtime (E-5), no ECOS-F:9
scope (E-6), no ECOS-F:11 operations (E-7), no understanding services
(E-8), no RE-EVALUATE engine (E-9), no tranche certification
determination (E-10). CP-1, CP-2, CP-3 and M-4 remain preserved.

## Conclusion

S-4 is satisfied: no new persisted artefact class was introduced, so
no SD-1 extension was required; the certified 11-phase chain was
re-executed fresh as preservation evidence and exits 0 on filesystem,
sqlite and postgres with three-way foundation equivalence and
:7:3-identical record digests. DI-4 was not activated; IO-1..IO-5 are
honoured.

---

This report is submitted for the ECOS-F:7:4 Disposition Review. All
thirteen standing pauses remain unlifted.
