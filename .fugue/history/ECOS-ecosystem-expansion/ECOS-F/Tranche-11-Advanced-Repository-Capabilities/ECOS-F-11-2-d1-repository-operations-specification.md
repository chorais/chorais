# ECOS-F:11:2 — D-1: Repository Operations Specification

> Work unit: ECOS-F:11:2 — Repository Capability Specification, executed
> under **AUTHORITY-ECOS-F-11-2-COMMISSION-01** (EFFECTUAL UPON ISSUE).
> Deliverable: D-1 Repository Operations Specification.
> Programme: ECOS (ECOS-ecosystem-expansion) · Tranche: ECOS-F:11 —
> Advanced Repository Capabilities · Executed 2026-12-01.
> Status: specification-only. PROVISIONAL pending Authority review at
> AUTHORITY-ECOS-F-11-2-REVIEW-01 (act SD-11-2-1).

## 1. Scope and Mandate

This deliverable specifies the **repository operation classes** of the
ratified F:11 operative baseline
(AUTHORITY-ECOS-F-11-REVIEW-01 AD-11-1): **OP-1 Update**, **OP-2
Delete**, **OP-4 Indexing**, **OP-5 Pagination**, and the **Repository
Operations Authority posture**, on the certified Store seam. OP-3
(general enumeration) is specified in D-3; Registry Mode in D-2;
boundaries, invariants and failure posture across all operations in
D-4; verification obligations in D-5; milestone obligations in D-6.

Constitutional constraints (act §8) bind throughout:

- **CC-11-1** — the certified Store seam is consumed, not redefined;
  D-CON-1 binds: **CR-5** provenance monotonicity (chains extend,
  never rewrite) and **CR-8** versioned contract change only.
- **CC-11-2** — SI-1, CP4-C1..CP4-C8, PB-2..PB-5 and all applicable
  programme doctrine preserved.
- **CC-11-3** — no identity architecture, distributed execution,
  federation or cross-estate topology may be introduced.

## 2. Grounding — the Certified Store Seam (consumed, not redefined)

The certified substrate (E2 contract-freeze lineage; Register Revision
14; ECOS-F:2 certification posture):

| Element | Posture |
|---|---|
| `store.Store` interface | `Capabilities()`, `Persist`, `Retrieve`, `Exists`, `Enumerate` (F:6 addition, read-only) |
| Capability declaration | `store.Capabilities` — declared, never implied (IA-01 §14) |
| Record identity | `store.RecordRef{Class, ID}` (IR-1); identity independent of storage location (IA-01 §2.1) |
| Error doctrine | ET-1 fail-closed structural; ET-2 explicit degradation, never success-shaped |
| Provider set | P-1 Filesystem, P-2 SQLite, P-3 PostgreSQL — three-provider equivalence maintained; **no provider-set expansion** (ECOS-G scope) |
| Envelope | WP-04 interchange envelope (`revision`, `type`, `object`); conformance decided exclusively by the generated validator |
| Canonical Contract Register | CCR (`contracts/register.yaml`), derived artefact, Revision 14; divergence resolves to the record (ADR-0140 Determination 11) |
| Write path | The only permitted write path is validated admission (`Persist`) |

The F:6 Scoped Read-Path Enumeration contract bounds the *current*
read path: it "never indexes (OP-4 excluded), never mutates, updates or
deletes (OP-1/OP-2 excluded), and never paginates (OP-5 excluded)".
That exclusion posture was the F:6 realisation posture — the
commissioned purpose of F:11 is to lift those exclusions **by
specification and, later, realisation under separate Authority
commission**. The F:6 contract itself remains governing until F:11
realisation amends it through a versioned contract change (CR-8); no
in-place semantic swap occurs (D-CON-1).

## 3. Operation Class Model

All F:11 repository operations partition into four normative classes.
Every operation belongs to exactly one class; class membership
determines its failure posture, evidence class and authority posture.

| Class | ID | Operations | Write discipline |
|---|---|---|---|
| Mutation (monotonic) | OC-1 | OP-1 Update, OP-2 Delete | Extend the record estate; never rewrite admitted history |
| Read (stateless) | OC-2 | OP-3 General Enumeration, OP-5 Pagination | Writes nothing; consults nothing derived-authoritative |
| Derived (rebuildable) | OC-3 | OP-4 Indexing | Maintains derived artefacts only; never authoritative |
| Registry (conformance) | OC-4 | Registry Mode | Validates against the Canonical Contract Register; grants nothing |

**OC-0 (exhaustive posture).** The repository operation surface is
exhaustively enumerated by this specification estate. **Any operation
not specified here is refused** — deny-by-default at the surface
(fail-closed structural refusal, ET-1). No surface grants itself
admission, resolution or trust powers (registry-authority-expansion
constraint, POST-7-RESTART §3.3 lineage).

## 4. Update Semantics (OP-1)

**Model: supersession-based monotonic update.** The repository is a
provenance-monotonic estate (CR-5). In-place mutation of an admitted
record would rewrite history and is **refused**. Update is realised as
the validated admission of a successor record that supersedes its
predecessor.

| Req | Requirement | Normative content |
|---|---|---|
| UPS-1 | Supersession model | Update is the validated admission of a successor document bound to a predecessor `RecordRef`. The successor and predecessor are distinct admitted records; the predecessor is never modified or removed by an update. |
| UPS-2 | Successor validation | The successor document passes the full admission contract (envelope shape, generated-validator conformance, class admission rules) before any supersession state is written. Failed validation is ET-1 fail closed; no supersession state is created. |
| UPS-3 | Predecessor existence | Updating a non-existent predecessor is ET-2 explicit degradation (absence), never a success-shaped outcome and never an implicit create. |
| UPS-4 | Provenance monotonicity | For provenance-bearing classes, the successor's provenance chain **extends** the predecessor's chain (derived-from linkage); no provenance element of the predecessor is rewritten, reordered or deleted (CR-5; INV-8-7 lineage). |
| UPS-5 | Single-current invariant | At any observed state, at most one record per record identity is in the *current* state (INV-11-1). Supersession is a total order per identity: each record supersedes at most one predecessor and is superseded by at most one successor. |
| UPS-6 | Retrievability of history | Superseded records remain retrievable (`Retrieve` on the predecessor `RecordRef` succeeds with the predecessor's admitted bytes). Update never degrades retrieval of admitted history. |
| UPS-7 | Current-view semantics | Current-view reads resolve the latest record in the identity's supersession order. Current-view resolution is deterministic and provider-independent for identical stored populations. |
| UPS-8 | Idempotent refusal | Updating an already-superseded predecessor with a further successor chains forward (extends the order); two competing successors for one predecessor constitute a structural conflict and are refused ET-1 fail closed (INV-11-2). |
| UPS-9 | Class discipline | Update applies only to contract classes whose owning contract declares update semantics. Classes whose owning determination admits no successor model are update-refused (ET-1) — capability posture is declared, never implied (IA-01 §14). |
| UPS-10 | Fixtures not providers | Update semantics are provider-neutral: realised once on the seam, exercised through the generated fixture corpus on all three providers. *New semantics cost fixtures, not providers* (TRANCHE-REFORMULATION-01 §3.4). |

## 5. Delete Semantics (OP-2)

**Model: recorded retirement.** A provenance-monotonic repository does
not erase admitted history. Delete is realised as the validated
admission of a **retirement record (tombstone)** bound to the target
record.

| Req | Requirement | Normative content |
|---|---|---|
| DEL-1 | Tombstone model | Delete writes a retirement record bound to the target `RecordRef`. The target record's admitted bytes are never modified, reordered or erased by a delete. |
| DEL-2 | Target existence | Deleting a non-existent record is ET-2 explicit degradation. Deleting an already-retired record is ET-2 (idempotent-absent posture): retirement state is terminal per identity (INV-11-3). |
| DEL-3 | Terminal state | Retirement is terminal: a retired identity accepts no further update successor (UPS chain closed; attempt is ET-1 fail closed). |
| DEL-4 | Lineage completeness | Retired records remain retrievable; enumeration reports retirement state (GE linkage, D-3). Current-view semantics exclude retired identities. |
| DEL-5 | Provenance carriage | The tombstone is itself an admitted record under the admission contract; where its class carries provenance, the tombstone's provenance answers the retirement (CR-5 discipline applies to tombstones as to all records). |
| DEL-6 | No physical purge in F:11 | Physical erasure/purge semantics are **not specified and not realised** in F:11. Any purge capability routes to lifecycle/preservation governance (F-C family lineage) under separate Authority commission. This exclusion is recorded, not silently implied. |
| DEL-7 | Delete declared per class | Delete applies only to contract classes whose owning contract declares retirement semantics; undeclared classes are delete-refused (ET-1). |
| DEL-8 | Tombstone uniqueness | At most one terminal tombstone per identity (INV-11-3); a second tombstone for a retired identity is refused ET-1. |
| DEL-9 | Fixtures not providers | Delete semantics are provider-neutral, exercised through the fixture corpus on all three providers (UPS-10 discipline). |
| DEL-10 | No silent absence conflation | Retirement state is distinguishable from never-existed absence in every read path that reports it; retirement is never collapsed into ET-2 absence where the operation's contract promises state visibility. |

## 6. Indexing Semantics (OP-4)

**Model: derived, rebuildable, never-authoritative index artefacts.**
An index is a derived artefact computed from the primary store,
rebuildable in full from store truth, and never consulted as a source
of truth (repository-truth-first posture; SP-3 precedent, BC-11-1).

| Req | Requirement | Normative content |
|---|---|---|
| IDX-1 | Derived-artefact posture | An index is a derived artefact: computed from primary store state, deterministically rebuildable, and never authoritative. Divergence between index and store resolves **to the store**, always. |
| IDX-2 | Fail-closed divergence | Consumption of a divergent index is refused fail closed (ET-1 typed as an index-integrity violation); the consumer falls back to the primary read path or aborts. Silent use of a divergent index is prohibited (INV-11-4). |
| IDX-3 | No admission authority | An index never extends admission, resolution or trust authority to any surface (registry-authority-expansion constraint; PB-2..PB-5 cornerstones preserved: no index state creates trust, authenticates anything, or bypasses a certified surface). |
| IDX-4 | Versioned structure | Index structures are versioned artefacts under CR-8: structural change enters via owning-record amendment → register amendment → regeneration; never an unversioned contract change. |
| IDX-5 | Determinism and equivalence | Index construction is deterministic: identical stored populations yield identical index state on all three providers (three-provider equivalence; equivalence-specification lineage). |
| IDX-6 | Monotonic maintenance | Index maintenance under update/delete preserves the monotonic model: indexes track supersession and retirement state, never overwrite admitted history. |
| IDX-7 | Rebuild completeness | A full rebuild from primary store state reproduces the index exactly (byte-comparable rebuild equivalence); rebuild is the recovery path for any integrity failure. |
| IDX-8 | Read-path discipline | Index consumption never bypasses admission-time conformance: retrieval of a document still revalidates through the generated validator (F:6 retrieval-revalidation doctrine preserved). |
| IDX-9 | Declared capability | Index support is declared via `store.Capabilities` posture (declared, never implied); absent index support is an explicit declaration, and consumers degrade ET-2 — never success-shaped. |
| IDX-10 | No distributed topology | Index artefacts are single-node (SI-1). No index design introduces sharding, replication or cross-estate placement (CC-11-3; F:12-routed concerns remain excluded). |

## 7. Pagination Semantics (OP-5)

**Model: order-locked cursor pagination over the canonical enumeration
order.**

| Req | Requirement | Normative content |
|---|---|---|
| PAG-1 | Canonical order basis | Pagination operates over the canonical enumeration order (ascending byte-wise lexicographic by `RecordRef`, `LessRecordRef` — the F:6 comparator, reused unchanged; consumed, not redefined). |
| PAG-2 | Cursor model | A cursor is a position token derived from the canonical order at the last returned record. A cursor carries no stored server-side state; pages are computed from primary store state at read time. |
| PAG-3 | Stability | For an unchanged stored population, identical cursor and page-size inputs yield identical pages on all three providers (byte-comparable; three-provider equivalence). |
| PAG-4 | No write, no index | Pagination writes nothing and neither creates nor requires an index structure (OP-4 independence; F:6 read-path discipline preserved for the un-indexed posture). |
| PAG-5 | Malformed cursor | A malformed or unsafe cursor is ET-1 fail closed (structural refusal). An exhausted page range is an empty page — a legitimate deterministic outcome, distinct from ET-2. |
| PAG-6 | Population change | If the stored population changed since cursor issuance, pagination either (a) returns the deterministic page over the current population or (b) refuses ET-2 with explicit invalidation — the realised contract declares which, per versioned contract change (CR-8); it never returns a success-shaped page that silently mixes stale and current semantics. |
| PAG-7 | Page-size discipline | Page size is bounded by a declared maximum; oversized requests are refused ET-1. Bounds are declared, never implied (IA-01 §14). |
| PAG-8 | Class scoping | Pagination scopes are declared per contract class or across classes per the enumeration contract (D-3 linkage); undeclared scopes are refused ET-1. |
| PAG-9 | Fixtures not providers | Pagination semantics are provider-neutral, exercised through the fixture corpus on all three providers (UPS-10 discipline). |
| PAG-10 | No mutation coupling | Pagination results are computed read-only; paginating a class in the middle of an update/delete sequence observes the store's admitted state at read time — pagination never triggers, blocks or defers mutation. |

## 8. Repository Operations Authority Posture

| Req | Requirement | Normative content |
|---|---|---|
| AUP-1 | Authority locus | The Repository Operations Authority for the platform is held by the ECOS programme authority chain (this tranche's commissioning acts), never by client code, provider implementations or derived surfaces. |
| AUP-2 | Exhaustive surface | The repository mutation surface is exactly: validated admission (`Persist`), specified update (§4), specified delete (§5). No other mutation path exists or may be added without Authority commission and CR-8 versioned contract change. |
| AUP-3 | Certified-surface preservation | Repository operations execute only through certified surfaces. No operation bypasses a certified surface (PB-5 cornerstone; CP4-C4 zero-grant posture preserved). |
| AUP-4 | Provenance carriage | Every repository operation that creates a record (admission, update successor, tombstone) carries the admission contract's provenance requirements; operations never weaken provenance floors (CR-5). |
| AUP-5 | Operational records non-assessment | Records generated by repository operations as operational artefacts (audit/telemetry lineage) never become assessment input without a detectable, typed violation (SP-4 precedent; PB-11 evidence-class separation precedent — applied as doctrine, BC-11-1). |
| AUP-6 | Governance-equivalence prohibition | Repository operations create no governance-equivalent records: no operation output is an authority act, determination or acceptance decision (PB lineage; authority mutation remains outside F:11). |
| AUP-7 | Single-node topology | All repository operations execute single-node (SI-1). No operation introduces execution topology, replay recomputation or runtime drift (F:10 D-3 deployment doctrine preserved). |
| AUP-8 | Fail-closed default | Every unspecified, undeclared or out-of-posture operation attempt is refused fail closed with a typed structural error (OC-0 exhaustive posture). |

## 9. Store-Seam Interaction Rules

| Req | Requirement | Normative content |
|---|---|---|
| SSI-1 | Additive extension | All F:11 operations extend the Store seam additively: new interface methods/capabilities alongside the certified surface. The certified `Persist`/`Retrieve`/`Exists`/`Enumerate` semantics are consumed unchanged. |
| SSI-2 | Versioned contract change | Where seam extension touches the contract register or generated layer, change enters only via owning-record amendment → register amendment → regeneration (CR-8; S-4/D2-5 lineage). Register Revision changes only through the recorded register-maintenance pathway; this specification pre-authorises none. |
| SSI-3 | Provider-neutral realisation | Operations are realised once on the seam and inherited by all providers; provider-specific behaviour beyond the equivalence standard is prohibited. |
| SSI-4 | Envelope discipline | All documents crossing the seam carry the WP-04 envelope (revision, type, object); envelope shape rules are consumed unchanged (Registry Mode, D-2, governs revision conformance). |
| SSI-5 | ET typing uniformity | All operations classify failures through the uniform ET-1/ET-2 doctrine; no operation introduces a third failure shape or success-shaped degradation. |
| SSI-6 | Restart-chain binding | Any store-semantics change introduced by F:11 realisation re-runs the recorded SD-1 restart chain — mandatory re-execution, never assumed (formalised in D-6 RC-11-*). |

## 10. Risk Linkage (act §9)

| Risk | Disposition in this deliverable |
|---|---|
| F11-R-1 Scope Concentration | Constrained — the operative baseline is closed (AD-11-1); OC-0 exhaustive posture + AUP-2 prevent silent absorption of further operations |
| F11-R-2 Store-Seam Contract Drift | Mitigated — SSI-1/SSI-2 (additive only; CR-8 versioned change only; no in-place swaps) |
| F11-R-3 Pause-Boundary Erosion | Constrained — IDX-10/AUP-7 refuse topology; OP-7..OP-11 concerns excluded (act §6) |
| F11-R-4 IC-1 Reintroduction | Constrained — no collection/relationship (OP-15/OP-16) semantics specified; exclusions restated in D-4 |
| F11-R-5 Packaging-Truth Divergence | Constrained — IDX-1/IDX-2 repository-truth-first posture; SP-3 precedent applied (realisation-phase packaging obligations route to D-5/D-6 evidence) |
| F11-R-6 Observability-to-Assessment Drift | Constrained — AUP-5 non-assessment posture; SP-4 precedent applied |
| F11-R-7 Premature Milestone Ratification | Constrained — M-11 acceptance model (D-6) is candidate-grade; ratification is an Authority act at AUTHORITY-ECOS-F-11-2-REVIEW-01 |
| F11-R-8 Record-Envelope Coupling | Constrained — OP-13/OP-14 excluded (act §6); no record-envelope semantics specified |

---
*End of D-1. PROVISIONAL pending AUTHORITY-ECOS-F-11-2-REVIEW-01.*
