# WSG-PF-E1..E3 — Pathfinder Evidence Matrices

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (ADDENDUM-01 §5 PF-E1/PF-E2; ADDENDUM-02 §10 PF-E1..E3)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Rows marked **EXERCISED** were executed at session time against a throwaway estate (`/tmp/pf-exercise`, binary `/tmp/pf-lattice`) with no repository modification; rows marked **GATED** await Pathfinder realisation. Every failure observed was captured verbatim in WSG-PF3 §6; that capture is the failure evidence of record.

## PF-E1 — Discovery Evidence Matrix

Per ADDENDUM-01 §5 / ADDENDUM-02 §10: *Scenario × Discovery ID × Replay × Outcome* — extended with
Lineage per ADDENDUM-01 §4 (Discovery / Traversal / Lineage / Replay evidence classes).

| # | Scenario / Command | Realised surface | Discovery Evidence | Replay Evidence | Lineage Evidence | Outcome | Status |
|---|---|---|---|---|---|---|---|
| E1-1 | `lattice discovery` (B-8) — provider-scoped discovery | CLI, realised | Session record persisted; rendered trace | `Rendered` byte-identical trace; record `round_trip_verified: true` | Chain/trace digest; register revision disclosed | Deterministic result set over scoped classes | **EXERCISED** |
| E1-2 | `lattice discover` (DM-1 chain) — 6-stage governed discovery | CLI, realised | Full chain trace (WSG-PF3 §1): per-stage in/out counts, decisions, digest; `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)` | Chain trace is the replay artefact; monotonic narrowing checked per stage | Register revision 18 pinned + disclosed per stage | Governed, narrowing-verified discovery | **EXERCISED** |
| E1-3 | SDK `Session.Discover` — executor-seam discovery | SDK, realised | `DiscoverResult` with `Rendered` trace | Byte-identical to CLI (`TestSDKDiscoverCLIParity` passes) | Same chain lineage as E1-2 | Parity-guaranteed discovery | **EXERCISED** |
| E1-4 | Collection-narrowed discovery (DM-8 accelerator) | CLI/SDK, realised | Chain trace with COLLECTION-FILTER stage counts | Chain trace | Register revision + accelerator decision disclosed | Scope-narrowed result set | **EXERCISED** |
| E1-5 | Zero-result discovery (PF-NR1 contract) | CLI, realised | Persisted record `FD-DISCOVERY-RESULT-RECORDS/pf-nr1-zero`; `record_sha256: 399d76c5…`; `results: 0`; `ordering_digest: e3b0c442…` (empty set) | Record round-trip verified; exit 0 | Digest lineage of empty result set | **Valid completion** — Search Completed, No Matching Results, explainable | **EXERCISED** |
| E1-6 | B-8 corpus conformance — 28 fixtures | Tests, realised | Per-fixture determinism evidence | Byte-determinism across runs | Fixture-pinned revision (13) vs executor (18) — tension recorded as observation (WSG-PF7 §4) | Deterministic cross-provider behaviour | **EXERCISED** (filesystem / SQLite / PostgreSQL, all green) |
| E1-7 | Goal-oriented discovery (`discover goal=…`, Q-1) | Not realised | — | — | — | Gated on realisation (no goal input in closed B-8 key set) | **GATED** |
| E1-8 | Collection-constrained discovery with membership filtering (`collection=governance`, Q-2) | Partially realised (class-level only) | Class-level exercised (E1-4) | Class-level exercised | — | Membership-level constraint gated on realisation | **GATED (membership level)** |
| E1-9 | Family/perspective/lens/confidence-filtered discovery (F-1..F-7 composition) | Not realised for discovery | Query-plane analogue exercised (see E1-10) | — | — | Gated on filter-dimension realisation | **GATED** |
| E1-10 | `lattice query` governed read (analogue) | CLI, realised | `from: [FA-ASSERTION]` → `count: 0`, `results: []`, exit 0 (valid completion) | Verified-field refusals are typed and replayable | Capability advertisement (IA-04 §18) governs accepted fields | Fail-closed governed query | **EXERCISED** |

## PF-E2 — Traversal Evidence Matrix

Per ADDENDUM-01 §5: *Traversal × Reason × Replay × Classification*. **Fact:** no traversal
mechanism exists in the operational runtime (only the collection-parent cycle walk and the
fidelity walk; traversal exists as lens vocabulary only — WSG-PF3 §2). All traversal rows are
therefore **GATED**; the DM-1 chain is recorded as the realised *path-evidence analogue*.

| # | Traversal | Reason (why this traversal class) | Replay | Classification | Status |
|---|---|---|---|---|---|
| E2-1 | Depth-bounded relationship traversal (`traverse from=… depth=…`, Q-3) | Core PF command contract | Gated — traversal trace must be a replay artefact per WSG-PF3 §2 conditions | Gated | **GATED** |
| E2-2 | Relationship-type traversal (`relationships target=… relationship=…`, Q-4) | Relationship stewardship command | Gated | Gated — participation vocabulary must be registry/contract-driven, never invented (WSG-PF3 §4) | **GATED** |
| E2-3 | Open exploration (`explore seed=…`, Q-5/PF-CS5) | Exploratory discovery contract | Gated | Gated | **GATED** |
| E2-4 | Collection traversal (`collections`, PF-CS3) | Collection-scoped discovery contract | Gated — class-level analogue exercised (E1-4) | Gated at membership level | **GATED (class analogue EXERCISED)** |
| E2-5 | Traversal dead end (NR-3: depth=5, no further paths) | Valid completion, not failure | Gated — must complete with explanation, replayable | Valid completion | **GATED** |
| E2-6 | DM-1 chain as path-evidence analogue | Realised per-stage path evidence with decisions and digests | Chain trace replayable | Realised analogue of traversal explanation | **EXERCISED** |

**Lineage note (Fact):** every GATED traversal row inherits the SP-5 fail-closed posture and the
SP-3 read-only constraint by contract of record (WSG-PF3 §2): traversal walks immutable certified
relationship records, refuses unknown relationships/collections (PF-E100/E101), and treats dead
ends as valid completions. The acceptance conditions are already of record; only execution remains.

## PF-E3 — Failure Evidence Matrix

Per ADDENDUM-02 §10: *Failure × Classification × Replay × Resolution*. All rows below were
**exercised** and captured verbatim (WSG-PF3 §6). Failure classification maps the commission's
PF-E10x codes onto the realised `store.Error` ET-1/ET-2 classes — the PF-E10x codes are a **naming
layer** of record, not a new mechanism (WSG-PF3 §6).

| # | Failure exercised | Commission code | Classification observed | Replay | Resolution |
|---|---|---|---|---|---|
| E3-1 | Content-free denial on scope violation | PF-E107 Scope Violation | Denial record: `denial: true` + `denial_reason: request scope contains classes outside the ratified discovery scope set (ECOS-F:6 Scoped Read-Path Enumeration); no content evaluated…` | Denial record persisted + round-trip verified | Request narrowed or resubmitted with ratified classes |
| E3-2 | Unknown request key | PF-E105 Invalid Query | `LATTICE: FAIL (dispatch discovery): ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key): request key bogus_key is outside the closed B-8 request key set (IA-04 query documents belong to B-9, ECOS-F:6:3)` — exit 1 | Typed refusal, deterministic | Remove unknown key; closed key set is `request`/`scope.classes`/`materialisation` |
| E3-3 | Unknown register class | PF-E100 (class-level) | `DISCOVER: FAIL (chain): chain: authority consultation for FA-UNICORN: registry seam: invalid-target (E-UNKNOWN-FIELD): FA-UNICORN: FROM target FA-UNICORN is not a register class` — exit 1 | Typed refusal, deterministic | Use a registered class; registry seam is authoritative |
| E3-4 | DM-8 accelerator widening attempt | PF-E107 (accelerator form) | `DISCOVER: FAIL (chain): chain: collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)` — exit 1 | Typed refusal, deterministic | Request the class in scope first; accelerator only narrows |
| E3-5 | Query field outside capability advertisement | PF-E104 Invalid Filter | `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField): field … outside the IA-04 §18 capability advertisement` — exit 1; identical refusal for unadvertised valid field `Lifecycle=Draft` | Typed refusal, deterministic | Use advertised fields (e.g. `"Fact Status"`, `"Canonical Confidence"` — verified exercised) |
| E3-6 | Bare `lattice discover` without provider/location | Operational misuse | `provider root must not be empty` — exit 1 | Typed refusal | Supply `-provider filesystem -location <dir>` |
| E3-7 | Non-mapping query document | PF-E105 (query-plane) | `query root must be a mapping` — exit 1 | Typed refusal | Supply IA-04 mapping shape (`from:` / `where:`) |
| E3-8 | Zero-result query | PF-NR contract (query-plane) | `count: 0`, `results: []`, exit 0 — **valid completion** | Replayable, deterministic | No resolution required; explained absence |

**Fact:** no silent failure was observed in any exercised path. Every refusal classified, named its
governing doctrine (ET-1/ET-2, DM-8, IA-04, ECOS-F:6 scope set) and remained replayable.

**Gap note (Fact):** dedicated typed codes for PF-E101 (Unknown Relationship), PF-E102 (Unknown
Assertion at resolution plane), PF-E103 (Traversal Failure), PF-E106 (Unsupported Combination) and
PF-E109 (Replay Failure) require traversal/import realisation or dedicated naming-layer realisation
— registered in WSG-PF7 §3. PF-E108 (Governance Refusal) is realised today as the content-free
denial form (E3-1).
