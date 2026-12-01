# ECOS-F-11-3-d3-capability-realisation-record.md

> Work unit: ECOS-F:11:3 — Repository Capability Realisation, executed under **AUTHORITY-ECOS-F-11-3-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Status: realisation. PROVISIONAL pending AUTHORITY-ECOS-F-11-3-REVIEW-01.

Per-capability record of what was realised, with specification traceability and design decisions flagged for Authority review.

## 1. Store-Seam Capability Declaration (prerequisite)

- **Realised**: `Capabilities` extended with `SupportsGeneralEnumeration`, `SupportsRepositoryIndex`, `SupportsRegistryMode` (CR-8 additive change). Providers declare their truth. The repository layer composes a provider and re-declares the composed surface's capabilities.
- **Traceability**: OC-0 exhaustive-surface posture; AR-1..AR-14 dispositions depend on capability truth.
- **Decision**: capability declarations are truth statements about providers, never entitlements — declared capability does not admit behaviour that other refusals prohibit.

## 2. OP-1 Update (UPS-1 .. UPS-10)

- **Realised**: `Layer.Update` — provenance-monotonic supersession. The update record must carry exactly one `Supersedes` binding to a same-class predecessor (F11-UPS-BINDING; cross-class binding refused F11-UPS-CLASS); the predecessor must exist (ET-2, UPS-3); the predecessor must not be retired (F11-DEL-TERMINAL); the update record must not itself be a tombstone-carrier (F11-DEL-CARRIER); a graph scan enforces the single-current invariant (more than one successor of any predecessor → F11-UPS-COMPETING; cycles → F11-UPS-CONFLICT). History is retained (UPS-2); `CurrentRecords`/`CurrentOf` resolve tips (UPS-7).
- **Traceability**: UPS-1..UPS-10; INV-11-1 provenance monotonicity; AR dispositions for OC-1 mutation.
- **Decision**: update binds exactly one predecessor — the AD-11-2-R5 supersession model, not in-place mutation.

## 3. OP-2 Delete (DEL-1 .. DEL-10)

- **Realised**: `Layer.Retire` — tombstone-record model. A retirement record must carry the retirement marker binding `{target_class, target_id}` (absent or malformed → F11-DEL-BINDING, DEL-2); must not carry `Supersedes` (→ F11-DEL-BINDING); the target must exist (ET-2); the target must not already be a tombstone or retired (F11-DEL-BINDING / ET-2, DEL-3 terminal retirement, INV-11-3); retirement is per-identity (DEL-4): retiring one record does not retire its chain siblings; disclosure via `RetiredTargets`/`RefState.RetiredBy` (DEL-10). No physical purge exists — admitted history is never erased.
- **Traceability**: DEL-1..DEL-10; INV-11-3 terminality; OC-1 mutation disposition.
- **Decision (flagged for Authority review)**: tombstone-carrier convention — an update record carrying the retirement marker is refused as F11-DEL-CARRIER (DEL-7) rather than reinterpreted. Marker convention lineage: path-layer metadata marker, AQ-1 precedent, INV-8-8 discipline. The marker is a path-layer convention, not a contract-schema change.

## 4. OP-3 General Enumeration (GE-1 .. GE-14)

- **Realised**: `EnumerateAll` (class-agnostic composition over provider `Enumerate` surfaces with per-class ET-2 skip tolerance, GE-6), `EnumerateClass` (passthrough, GE-10), canonical ordering via `SortRecordRefs` (GE-2; no SQL ORDER BY — ordering is Go-side only), read-only doctrine (GE-4: no enumeration operation mutates anything), state-bearing variants disclosing `Posture` (RM-11), `RetiredTargets`. Capability gate: enumeration requires `SupportsGeneralEnumeration` (ET-2 if absent).
- **Traceability**: GE-1..GE-14; GE-12 preserved — query evaluation remains outside the repository surface; OC-2/OC-3 read and derived dispositions.

## 5. OP-4 Indexing (IDX-1 .. IDX-10)

- **Realised**: `BuildIndex`/`RebuildIndex` produce a derived `Index` (refs, SHA-256 digest over canonical ordering, successor edges, tombstone map). `EnumerateAllIndexed` consumes an index only after re-verifying its digest against the current primary listing — nil index or digest mismatch → ET-1 F11-IDX-DIVERGENCE, fail-closed (IDX-2). Rebuild equivalence asserted (IDX-5: build == rebuild digest). Indexes are rebuildable, non-authoritative, subordinate to repository truth.
- **Traceability**: IDX-1..IDX-10; INV-11-2 (derived-artefact subordination); F11-R-2 mitigation (index divergence is detected fail-closed, never silently consumed).
- **Decision**: index value is derived structural knowledge (edges/tombstones), not listing speed — consumption always re-verifies against primary truth, so an index can never become a shadow authority.

## 6. OP-5 Pagination (PAG-1 .. PAG-10)

- **Realised**: `Layer.Page` over `ScopeAll`/`ScopeClass` (cross-scope cursor → F11-PAG-CURSOR). Cursor = base64url-encoded JSON `{class, index}` into the canonical listing; malformed or unsafe components → F11-PAG-CURSOR. Page size ≤ 0 or > `maxPageSize` (default 256, `WithMaxPageSize`) → F11-PAG-SIZE. Exhausted iteration returns an empty page with `Exhausted` true. Determinism asserted by test (PAG-4).
- **Traceability**: PAG-1..PAG-10; OC-2 read posture.
- **Decision (declared PAG-6 posture (a))**: a page is a deterministic window over the current population at read time, computed over the `EnumerateAll` listing (including tombstones). No durability of cursor position across population change is promised; a cursor landing past the end of a changed population resolves deterministically or reports exhausted. Declared here for Authority ratification at review.

## 7. Registry Mode (RM-1 .. RM-12)

- **Realised**: `WithRegistryMode(registerRevision)` option; `New` refuses non-positive register revisions (RM-3). When enabled, every admission surface (`Persist`, `Update`, `Retire`) passes the registry gate: document revision must equal the register revision in force (RM-1; stale → F11-RM-REVISION) and the document class must be in the declared class set from `gen.ContractClassIDs()` (RM-2; unknown class → F11-RM-CLASS). RM-4 honoured: without registry mode, revision conformance is not gated at this layer (rev-13 documents admit). No registry mode operation ever mutates the register (RM-12); registry posture grants no authority (RM-5); `Posture()` discloses register revision and mode (RM-11).
- **Traceability**: RM-1..RM-12; AD-11-2-R10 doctrine (RM-5, RM-6, RM-12 governing).
- **Decision**: RM-5/RM-6/RM-12 implemented as admission-time gates and disclosure only; register divergence resolution remains a record-truth matter outside this layer.

## 8. Boundary and Invariant Preservation (CB-1..CB-7, INV-11-1..INV-11-10, AR-1..AR-14, FP-1..FP-5)

- All refusal rules are typed (ET-1 with rule label, or ET-2 where the specification assigns it), giving the FP-1..FP-5 failure-posture model a concrete realisation: fail-closed refusals with rule identity (FP-1/FP-2), no silent coercion (FP-3), no partial mutation (FP-4), provider-uniform outcomes (FP-5).
- **INV-11-5 atomicity** is asserted in tests by taking an estate digest before every refusal attempt and asserting it unchanged after — for every refusal path, across every provider.
- **INV-11-7 provider equivalence** is asserted by estate-digest comparison across fs/sqlite/postgres for identical document sequences.
- **AR-1..AR-14** behaviour dispositions are exercised by the corpus estate (D-4), including the lens-document surface (FA-LENS has no `Supersedes` field → F11-UPS-BINDING, the UPS-9 unbound-update posture).
- **Read-path conflict detection**: corruption introduced beneath the layer (raw `st.Persist` of competing successors or duplicate tombstones) is detected on read with F11-UPS-CONFLICT / F11-DEL-CONFLICT — the layer defends its invariants even against out-of-band writes, fail-closed.

## 9. Repository Operations Authority Posture

- The repository layer is a consumer of the certified Store seam; it redefines no Store contract and performs no authority acts. OC-0 exhaustive posture: every repository operation is one of OC-1 Mutation (`Persist`, `Update`, `Retire`), OC-2 Read (`CurrentRecords`, `CurrentOf`, enumeration), OC-3 Derived (`BuildIndex`, `RebuildIndex`, `EnumerateAllIndexed`, `Page`), OC-4 Registry (gates + `Posture`). No fifth operation class exists.

## 10. Honest Findings for Authority Review

1. **F11-UPS-CLASS is fail-closed by construction.** The generated contract lattice restricts `Supersedes` typed_targets to same-class for the classes that carry the field, so a cross-class binding is normally unreachable through `gen.ValidateLatticeDocument`. The layer retains the explicit check as defence-in-depth; a raw-surface test confirms it fires if a cross-class document is injected beneath the layer.
2. **Tombstone-carrier convention** (§3 decision) is a path-layer convention; if the Authority prefers a schema-level marker field, that is a CR-8 contract change and out of F:11:3 authority.
3. **PAG-6 posture (a)** is declared (§6) and requires ratification.
4. **O(n) read-path scans** (graph construction per current/read operation) are consistent with SI-1 single-node doctrine; no caching layer was added (a cache would be an OC-3 derived artefact candidate for a future commission, not assumed here).
5. **Capability-declaration interpretation** (§1) — provider-level `false` for index/registry with layer-level `true` — is recorded for review.
