# ECOS-F-11-3-d1-realisation-plan.md

> Work unit: ECOS-F:11:3 — Repository Capability Realisation, executed under **AUTHORITY-ECOS-F-11-3-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Executor: Fugue executor session. Programme: ECOS (ECOS-ecosystem-expansion). Tranche: ECOS-F:11 — Advanced Repository Capabilities.
> Status: realisation. PROVISIONAL pending AUTHORITY-ECOS-F-11-3-REVIEW-01.

## 1. Purpose

Record the realisation plan for the F:11 repository-capability estate: entry-gate satisfaction, implementation sequence, and disposition of every mandated realisation-checklist item (RCHECK-1 .. RCHECK-10).

## 2. Entry Gates

### RG-1 Constitutional Gate — SATISFIED

Preservation obligations confirmed before any edit:

- CR-5 provenance monotonicity: Update is supersession-only; no in-place mutation path exists in the realised layer.
- CR-8 versioned contract change only: the certified Store seam was extended additively (capability declaration fields); no existing contract was altered.
- SI-1: no topology, distribution or concurrency primitive introduced; all operations are single-node, synchronous calls.
- PB-2 / PB-3 / PB-4 / PB-5: no secrets, identity, trust or certified-surface-bypass semantics exist in the realised estate.
- CB-1 .. CB-7 and INV-11-1 .. INV-11-10: enforced by admission refusals, read-path conflict detection and test assertions (see D-3).

### RG-2 Scope Gate — SATISFIED

Implementation scope exactly matched the operative baseline of AUTHORITY-ECOS-F-11-REVIEW-01 (AD-11-1) and the governing specification estate of AUTHORITY-ECOS-F-11-2-REVIEW-01 (AD-11-2-R6): OP-1 Update, OP-2 Delete, OP-3 General Enumeration, OP-4 Indexing, OP-5 Pagination, Registry Mode, Repository Operations Authority posture. No capability outside this set was implemented.

### RG-3 Exclusion Gate — SATISFIED

Nothing was implemented for OP-6, OP-12 (deferred), OP-13, OP-14 (record-envelope coupled), OP-15, OP-16 (future candidates) or OP-7..OP-11 (F:12-routed). Routing remains identification-only; no pause was lifted; no F:12 authority was exercised.

### RG-4 Repository Truth Gate — SATISFIED

Repository-truth-first and fail-closed-by-default posture adopted throughout. Register Revision 14 unchanged. Working tree clean at completion; realisation committed as a single commit (`56e0536`) with `REGENERATION GATE: PASS (empty diff)` recorded pre-commit and tree verified clean post-commit.

### RG-5 Restart Obligation Gate — SATISFIED

RC-11-1 .. RC-11-3 adopted: Store-semantics capability declarations constitute Store-semantics changes and restart-chain re-execution was performed in full after the change (see D-5 and the actual discharge record therein). Restart-chain re-execution was performed, not assumed.

### RG-6 Readiness Gate — SATISFIED

READY WITH CONDITIONS (AD-11-2-R22) remained accepted; no new architectural discovery was required during realisation. The single design question that surfaced during implementation (tombstone carrier form, see D-3 §Design Decisions) was resolved within the ratified specification vocabulary and is flagged for Authority review rather than treated as new discovery.

## 3. Realisation Sequence

Executed in the mandated order:

1. **PS-2-equivalent: Store capability declaration** (Store-seam additive extension; prerequisite for all capabilities).
2. **OP-1 Update** (UPS-1 .. UPS-10).
3. **OP-2 Delete** (DEL-1 .. DEL-10).
4. **OP-3 General Enumeration** (GE-1 .. GE-14).
5. **OP-4 Indexing** (IDX-1 .. IDX-10).
6. **OP-5 Pagination** (PAG-1 .. PAG-10).
7. **Registry Mode** (RM-1 .. RM-12) — gating layer applied across admission surfaces.
8. **Provider equivalence verification and fixture expansion** (RCHECK-8, RCHECK-9).
9. **Verification preparation** (RCHECK-10) — corpus estate and test surfaces prepared; no verification determination performed.

## 4. Realisation Checklist Dispositions

| Item | Disposition |
|---|---|
| RCHECK-1 Update Capability | DISCHARGED — `Layer.Update` implements UPS-1..UPS-10: provenance-monotonic supersession, exactly-one `Supersedes` binding (F11-UPS-BINDING), same-class binding (F11-UPS-CLASS), single-current invariant via graph scan (F11-UPS-COMPETING), terminal-refusal (F11-DEL-TERMINAL), carrier refusal (F11-DEL-CARRIER), predecessor-existence via ET-2 (UPS-3), history retention (UPS-2), provider equivalence (UPS-10). See D-3 §2. |
| RCHECK-2 Delete Capability | DISCHARGED — `Layer.Retire` implements DEL-1..DEL-10: tombstone model with mandatory marker binding (F11-DEL-BINDING), terminal retirement (DEL-3/INV-11-3), no physical purge (retire persists the tombstone record and never erases admitted history), per-identity retirement (DEL-4), retirement disclosure (DEL-10). See D-3 §3. |
| RCHECK-3 General Enumeration | DISCHARGED — `EnumerateAll`/`EnumerateClass` implement GE-1..GE-14: class-agnostic composition over provider Enumerate surfaces, canonical ordering via `SortRecordRefs`, read-only doctrine, skip-on-ET-2 per-class tolerance (GE-6), posture disclosure (RM-11). See D-3 §4. |
| RCHECK-4 Indexing Capability | DISCHARGED — `BuildIndex`/`RebuildIndex`/`EnumerateAllIndexed` implement IDX-1..IDX-10: derived artefact posture (IDX-2), rebuild equivalence (IDX-5), Store-truth precedence, fail-closed divergence (F11-IDX-DIVERGENCE on nil index or digest mismatch). See D-3 §5. |
| RCHECK-5 Pagination Capability | DISCHARGED — `Layer.Page` implements PAG-1..PAG-10: base64url-JSON cursors over canonical order, determinism, page-size discipline (F11-PAG-SIZE, `DefaultMaxPageSize=256`, `WithMaxPageSize`), cross-scope cursor refusal (F11-PAG-CURSOR), provider equivalence. Declared PAG-6 posture (a). See D-3 §6. |
| RCHECK-6 Registry Mode | DISCHARGED — `WithRegistryMode` + admission gates implement RM-1..RM-12: revision conformance (F11-RM-REVISION, RM-1), class conformance against the generated contract registry (F11-RM-CLASS, RM-2), no authority expansion (RM-5), no register mutation (RM-12), posture disclosure (RM-11). See D-3 §7. |
| RCHECK-7 Boundary Preservation | DISCHARGED — CB-1..CB-7, INV-11-1..INV-11-10, AR-1..AR-14, FP-1..FP-5 preserved through design and asserted by tests, including INV-11-5 atomicity (estate digest unchanged across every refusal) and INV-11-7 cross-provider estate equivalence. See D-3 §8. |
| RCHECK-8 Provider Equivalence | DISCHARGED — filesystem, SQLite and PostgreSQL legs all execute the complete table-driven test suite and the corpus runner; cross-provider outcome equivalence and estate-digest equivalence asserted; no provider-specific semantic divergence exists. See D-3 §9. |
| RCHECK-9 Fixture Expansion | DISCHARGED — `tests/fixtures/repository/` estate (48 files) extends the corpus pattern so new semantics cost fixtures, not providers; scenario documents and expectations are provider-neutral. See D-4. |
| RCHECK-10 Verification Readiness | DISCHARGED (preparation only) — implementation outputs sufficient for future discharge of VT-11-1..VT-11-12 and VO-11-1..VO-11-10 are in place (corpus estate, dark corpus, equivalence assertions, restart reports). No verification, certification or validation determination was performed. |

## 5. Restrictions Compliance

- Certified Store contract modified only within CR-8 (additive capability declaration).
- No standing pause lifted; no F:12 authority exercised; no topology, federation or identity architecture introduced.
- Provider count unchanged (three providers; no expansion).
- No milestone determination, certification or validation performed. **Completion of this work unit does not satisfy M-11.** Implemented ≠ Validated remains governing.

## 6. Success Criteria Assessment

- Approved specification estate implemented: YES (D-2, D-3).
- All checklist items dispositioned: YES (§4).
- Required deliverables exist: D-1 .. D-6 and the execution record.
- Verification may begin: YES, subject to AUTHORITY-ECOS-F-11-3-REVIEW-01.
