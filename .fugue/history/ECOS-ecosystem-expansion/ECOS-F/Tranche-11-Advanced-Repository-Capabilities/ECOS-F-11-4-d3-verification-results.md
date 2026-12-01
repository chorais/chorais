# ECOS-F:11:4 — D-3: Verification Results

> Work unit: ECOS-F:11:4 — Repository Capability Verification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11.
> Executed 2026-12-01 against lattice `56e0536`, tree clean,
> Register Revision 14. Verification grade only — Implemented ≠
> Validated. No certification, validation or milestone determination
> is made or claimed here.

## 1. Gate precondition

All gates PASS on a clean tree before any disposition was issued
(D-2 §1): build, vet, uncached full suite (30 packages), REGENERATION
GATE (empty diff), BEHAVIOURAL CORPUS GATE (0 orphans), CERTIFICATION.
Repository truth precondition satisfied.

## 2. Verification-Target Determinations (VT-11-1 .. VT-11-12)

| Target | Determination | Basis |
|---|---|---|
| VT-11-1 Update supersession correctness | **PASS** | Supersession chains, single-current invariant, history retrievability and current-view resolution demonstrated (`TestUpdateSupersessionChain`; corpus `rep-pos-update-*`, `rep-doc-asrt-rep-succ-001..005`, `rep-doc-asrt-rep-succ-unbound-001`) with refusal estate fail-closed and ET-typed (dark `rep-dark-update-*`, `rep-dark-lens-update` — F11-UPS-BINDING ET-2, COMPETING, absent-predecessor, TERMINAL, CARRIER). UPS-1..UPS-10; INV-11-1/2/6. |
| VT-11-2 Retirement correctness | **PASS** | Tombstone admission, terminal state, per-identity lineage and no-physical-purge demonstrated (`TestRetireTombstoneModel`; corpus `rep-pos-retire-*`, `rep-doc-asrt-rep-tomb-001/001-b/002/003`); conflation/unmarked/malformed/terminal-retirement attempts refused fail-closed (dark `rep-dark-retire-*`; `rep-doc-tomb-malformed`, `rep-doc-tomb-unmarked`). DEL-1..DEL-10; INV-11-3/6. |
| VT-11-3 General enumeration correctness | **PASS** | Class-agnostic listing with canonical order, read-only doctrine, retirement disclosure and empty-population behaviour demonstrated (`TestGeneralEnumeration`; `rep-pos-enumerate-multi-class`, `rep-pos-enumerate-empty`); query separation GE-12 held (no query semantics on the repository surface). GE-1..GE-14; INV-11-9. |
| VT-11-4 Pagination correctness | **PASS** | Canonical-order cursor walk deterministic across pages (`TestPagination`; `rep-pos-page-walk`); bounds and cursor discipline enforced — zero page size, over-bound size and malformed cursor refused fail-closed (dark `rep-dark-page-*`; `TestPaginationScopeRefusals` for scope). Declared PAG-6 posture (a) ratified at review (AD-11-3-R3). PAG-1..PAG-10; INV-11-9. |
| VT-11-5 Index discipline | **PASS** | Derived/rebuildable/non-authoritative posture demonstrated; build==rebuild equivalence asserted (IDX-5/IDX-7); store divergence fail-closed with F11-IDX-DIVERGENCE (`TestRepositoryIndex`; `rep-pos-index-consume`; dark `rep-dark-index-divergence`). IDX-1..IDX-10; INV-11-4. |
| VT-11-6 Registry-mode conformance | **PASS** | Revision and class gating verified — stale revision → F11-RM-REVISION, unknown class → F11-RM-CLASS, invented register revision refused at construction (`TestRegistryModeGates`; `TestNewRefusesInventedRegisterRevision`; `TestLayerRegistryModeDeclaration`; corpus `rep-pos-registry-admit`, `rep-doc-stale-revision`; dark `rep-dark-registry-*`). RM-5/RM-6/RM-12 doctrine holds: no registry operation mutates the register; registry posture grants no authority; posture disclosure RM-11. RM-1..RM-12; INV-11-5. |
| VT-11-7 Three-provider equivalence | **PASS** | `TestCrossProviderEstateEquivalence` asserts equal estate digests across filesystem, sqlite and postgres for identical populations and inputs; every corpus scenario (positive and dark) executed and passed on all three providers with the postgres leg live. INV-11-7; UPS-10, DEL-9, GE-14, PAG-3, RM-10. |
| VT-11-8 Non-assessment separation | **PASS (structural)** | The realised repository layer emits no operational records — no audit, telemetry or observability surface exists in `internal/repository`; operations return typed values/errors only. AUP-5/INV-11-10 therefore hold by structural absence: no operational record can become assessment input because none is generated. Basis recorded as finding VF-V-1 for Authority review. AUP-5; INV-11-10. |
| VT-11-9 Single-node posture | **PASS** | No realised operation introduces execution topology, replay recomputation or runtime drift (AUP-7/CB-4); read paths are in-process O(n) scans consistent with SI-1 (AD-11-3-R6); restart-chain discharge by actual execution at realisation, evidence by recorded reference (AD-11-3-R1; D-5 digests in D-2 §4); `internal/restart` suite PASS in the uncached run. CB-4; AUP-7; GE-13. |
| VT-11-10 Cornerstone preservation | **PASS** | All repository operations execute through certified Store surfaces (AUP-3; no certified-surface bypass — dark corpus demonstrates no bypass path); operations create no governance-equivalent records (AUP-6 — outputs are records, never authority acts or determinations); no secrets/trust/identity semantics introduced (CB-6; PB-2/3/4/5 preserved; M8-11 zero-grant posture undisturbed — capability declarations are declarative only). CB-6; AUP-3/AUP-6; CC-11-3. |
| VT-11-11 Store-seam preservation | **PASS** | Certified `Persist`/`Retrieve`/`Exists`/`Enumerate` semantics unchanged: the pre-existing certification corpus re-executes clean (`certify` PASS; `internal/store/*`, `tests` packages `ok`); Store-semantics change limited to the additive CR-8 capability declaration (realised, reviewed and accepted at AD-11-3-R10); SSI-1 additive interaction held. CB-1; SSI-1. |
| VT-11-12 Repository truth | **PASS** | REGENERATION GATE PASS (empty diff) at Register Revision 14; register-maintenance pathway remains the only register-change path (CB-7); no repository operation mutates the register (RM-12, structural — no register write path in the layer); record truth resolves register divergence (RM-6); index divergence from store truth fails closed (F11-IDX-DIVERGENCE). CB-7; RM-6/RM-12. |

**Summary: 12 PASS · 0 FAIL · 0 blocker findings** (1 non-blocking
structural-basis observation, VF-V-1, recorded in D-6).

## 3. Verification-Obligation Dispositions (VO-11-1 .. VO-11-10)

| Obligation | Disposition | Basis |
|---|---|---|
| VO-11-1 Fixture corpus extension | **DISCHARGED** | 48-fixture repository corpus exercises every specified semantic on all three providers; fixtures-not-providers held; no hand-edited generated artefacts (REGENERATION GATE empty diff). |
| VO-11-2 Dark corpus completeness | **DISCHARGED** | 17/17 dark scenarios fail-closed, correctly ET-typed, provider-uniform (D-4). |
| VO-11-3 Equivalence demonstration | **DISCHARGED** | Per-scenario three-provider execution plus dedicated estate-digest equivalence test (D-5). |
| VO-11-4 Restart-chain discharge | **DISCHARGED (by recorded reference)** | Discharged by actual execution at realisation (AD-11-3-R1, D-5 digests); no Store-semantics change since — RC-11-1 re-trigger unmet; `internal/restart` suite clean. |
| VO-11-5 Regression preservation | **DISCHARGED** | Pre-existing certification corpus (42-fixture lineage) re-executes clean on the extended seam: `certify` PASS, `tests` and `internal/store/*` `ok`, behavioural corpus 0 orphans. |
| VO-11-6 Atomic-refusal evidence | **DISCHARGED** | INV-11-5 estate-digest taken before every refusal attempt and asserted unchanged after — every refusal path, every provider. |
| VO-11-7 Determinism evidence | **DISCHARGED** | Read paths asserted deterministic (canonical ordering; pure functions of stored population + declared posture); repeated suite executions produced identical outcomes; determinism across process restart covered by RESTART EQUIVALENCE PASS. |
| VO-11-8 Repository-truth evidence | **DISCHARGED** | REGENERATION GATE + register-verify lineage clean at Revision 14; rebuild equivalence (IDX-5/IDX-7) and divergence fallback (IDX-2, dark scenario) demonstrated. |
| VO-11-9 Non-assessment evidence | **DISCHARGED (structural)** | No operational records are generated by repository operations (D-2 §5); nothing exists to consume as assessment input; separation holds by structural absence — VF-V-1 basis. |
| VO-11-10 Evidence-class separation | **DISCHARGED** | EV-11-O artefacts remain operational-plane; this verification estate remains verification-plane; no certification-estate merge (PB-11 precedent). |

**Summary: 10 DISCHARGED · 0 outstanding.**

## 4. Findings

- **VF-V-1 (non-blocking, observation)** — VT-11-8/VO-11-9 are
  verified on a structural-absence basis: the realised F:11 layer
  generates no operational records, so no SP-4-pattern typed marker is
  exercised. If a future commission introduces an observability or
  audit surface for repository operations, the SP-4 precedent pattern
  (mandatory, typed, detectable non-assessment marker) becomes a
  realisation obligation of that commission. Recorded for Authority
  review; does not block any verification outcome.
- **VF-V-2 (informational)** — dark corpus of record remains 12
  positive + 17 dark scenarios (48 files) as realised and reviewed; no
  additional dark obligation was identified during verification.
- **VF-V-3 (informational)** — restart chain not re-executed at
  verification; obligation not re-triggered (no Store-semantics change
  since AD-11-3-R1 discharge). Discharge evidence consumed by reference.

## 5. Verification Gate Model (D-5 §5 of the ratified obligations)

1. All VT-11-1..12 carry explicit determinations — **met** (§2).
2. Dark corpus complete (VO-11-2) — **met**.
3. Three-provider equivalence per specified operation — **met**.
4. SD-1 restart chain discharged on the store-semantics change —
   **met** (by actual execution at realisation; no re-trigger).
5. Pre-existing certification corpus re-executes clean — **met**.
6. Evidence assembled into EV-11-B/X/I/O without modification of the
   realised estate — **met** (tree clean at `56e0536` throughout).
