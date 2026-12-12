# WSG-IR01 - Iceberg Preservation Stewardship Realisation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 (+ Addendum A1)
Byte-faithful concatenation of IR-D1..IR-D11. Verification hash recorded in session-log, not here.

---

# IR-D1 — Preservation Catalogue Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has the Preservation Catalogue — the authoritative preservation index of record (IR-1; IPD-D3 §6) — been realised as operational code, tracking class, policy level, trigger, transition history, rehydration entitlements and replay obligations for all preserved artefacts, with integrity and fail-closed admission?

## 2. Realisation of record

The Preservation Catalogue is realised in `internal/iceberg/catalogue.go` (282 lines) of the Lattice runtime (`github.com/chorais/lattice`), composed into the preservation service by `internal/iceberg/service.go`.

### 2.1 The catalogue entry (IR-1 field requirements)

Each `Entry` carries, with explicit JSON field tags (wire-grade portability, DR-5):

| Catalogue field (IR-1) | Realised as |
|---|---|
| Class | `Entry.Class` — the accepted IPD-D1 preservation class (A–F), derived from the artefact kind through the fail-closed profile map (`taxonomy.go ProfileOf`; unknown kind → typed ET1 refusal, never a guessed class) |
| Policy Level | `Entry.Level` — PL-0..PL-3 of record (IPD-D3 §3) |
| Trigger | `Entry.Transitions[].Winner` — the winning trigger type of each resolution, plus the **full input set** (`TriggerInputs`: type, instruction ID, directions, precedence) so every custody state is attributable to its governing instruction |
| Transition History | `Entry.Transitions` — ordered `TransitionRecord`s (below) |
| Rehydration Entitlements | `Entry.Rehydration` — the RH-class entitlement set from the accepted IPD-D4 profile map; rehydration requests outside entitlement are refused INVALID |
| Replay Obligations | `Entry.ReplayTier` — RP-1..RP-4 of record (IPD-D7) |
| Integrity anchor | `Entry.Digest` — SHA-256 hex of the admitted material (`Content` is deliberately excluded from the JSON view: the catalogue indexes and anchors content, it does not republish it) |

Custody postures (`Level`, `Access` OPEN/HELD, `Lifecycle` ACTIVE/SUPERSEDED/RETIRED/TOMBSTONED) are catalogued per artefact and recomputed deterministically.

### 2.2 Transition records (no information loss — IRT-32)

Every resolution — applied, denied or invalid — is recorded (`Catalogue.Record` appends unconditionally; `service.go ApplyTriggers` records before surfacing any typed failure). Each `TransitionRecord` captures:

- `Seq` (monotonic per-entry sequence), `From`/`To` policy levels, `AccessBefore`/`AccessAfter`, `LifecycleBefore`/`LifecycleAfter`;
- the complete `TriggerInputs` set that produced the decision;
- the `Winner` (empty for INVALID — ambiguity is never fabricated), the `Outcome` (APPLIED / DENIED / INVALID) and the full `Reason`.

This satisfies the addendum requirement that the catalogue record "All Trigger Inputs, Winning Trigger, Resulting State, Transition History … with no information loss" (IRT-32; `trigger_test.go TestIRT32CatalogueCapturesTriggerResolutionLineage`).

### 2.3 Admission (fail closed)

`Catalogue.Admit` refuses, as typed ET1 failures under `op = "iceberg"`, `rule = "IPD-D1"`: empty identity; empty content; unknown artefact kind (no profile, no class — an unclassifiable artefact cannot be preserved under a guessed class); and duplicate identity (a chain identity is admitted at most once — DR-1 single-custodian rule). Admission anchors the initial posture at PL-1/OPEN/ACTIVE with the content digest.

`Service.AdmitStore` admits store-resident material (Class D) by retrieving the stored bytes and anchoring their digest, so rehydration integrity checks verify against the *stored* estate rather than a private copy (IRT-13 coupling).

### 2.4 Catalogue integrity (IRT-14)

`Catalogue.RebuildCustody()` reconstructs every entry's custody state purely from the recorded transition history and **fails closed** on any divergence between the rebuilt posture and the recorded posture: "custody reconstruction … diverges from the recorded posture … catalogue integrity failure, fail closed (IRT-14)". The catalogue is itself preserve-forever under the accepted model (IPD-D3 §6); loss of divergence detection would be loss of the preservation model's own memory, so the check is unconditional, not opt-in (`iceberg_test.go TestIRT14CatalogueRebuildsFromTransitions`).

### 2.5 Wire-grade export (DR-5)

`Catalogue.ExportWireGrade()` renders the catalogue as canonical JSON: identity-sorted entries, fixed struct-field key order, deterministic transition arrays — byte-stable across invocations and expressible across the Chorais↔Lattice boundary without Go-runtime assumptions (OSSD-PD-2; SCD-PD-4). Live export byte counts are carried as DR-5 readiness evidence (`readiness.go`).

## 3. Doctrine conformance

- IPD-PD-1 (Iceberg stewardship DEFINED): the catalogue is the stewardship's memory of record.
- IPD-PD-2 (taxonomy accepted): classes and profiles are consumed, not redefined — `taxonomy.go` cites IPD-D1 and admits no kind outside the accepted profile map.
- IPD-PD-3 (trigger hierarchy accepted): transitions record the precedence winner exactly as `ResolveTriggers` resolved it (IR-D2).
- "Nothing is deleted" (IPD-D3 §3): the catalogue has no delete, no eviction and no elision path; transitions accumulate; PL-0 is a posture, not a purge.
- AG-4 / explicit non-goals: no listeners, no service processes, no transport; the catalogue is an in-process library type with a wire-grade export function.

## 4. Evidence

`internal/iceberg/catalogue.go`; `internal/iceberg/service.go`; `internal/iceberg/taxonomy.go`; tests `TestIRT1PreservationClassificationCompleteness`, `TestIRT14CatalogueRebuildsFromTransitions`, `TestIRT32CatalogueCapturesTriggerResolutionLineage`, `TestIRT13CorruptionDisclosedNotReconstructed` (digest anchoring), `TestIRT15ReadinessReport` (DR-5 export evidence). `go build ./...`, `go vet ./internal/iceberg/...`, `go test ./internal/iceberg/...` — clean.

## 5. Determination

The Preservation Catalogue is **REALISED**: every IR-1 required tracking dimension (class, policy level, trigger, transition history, rehydration entitlements, replay obligations) is carried per artefact; admission, recording and reconstruction are fail-closed; the full trigger-resolution lineage is preserved without information loss; and the catalogue exports at the wire-grade boundary for future WS-I consumption. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D2 — Trigger Engine Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has the archival trigger engine — T1..T6 evaluation and resolution under the accepted precedence hierarchy (IR-2; IPD-PD-3) — been realised deterministically, fail-closed and replayably?

## 2. Realisation of record

The trigger engine is realised in `internal/iceberg/trigger.go` (499 lines) as a **pure** resolution function: `ResolveTriggers(class Class, current PolicyLevel, set TriggerSet) (Resolution, error)` contains no wall clock, no randomness and no environment reads — the same input set against the same class and current posture always yields the same resolution (IRT-2, IRT-31, IRT-26).

### 2.1 The trigger vocabulary

`TriggerType` carries exactly the six accepted triggers, mapped to the ATP hierarchy of record: `T1ManualPreservation` (ATP-1), `T2GovernanceHold` (ATP-2), `T3Retirement` (ATP-3), `T4Supersession` (ATP-4), `T5Closure` (ATP-5), `T6PolicyRetention` (ATP-6), with the fixed precedence T1 > T2 > T3 > T4 > T5 > T6. `ParseTriggerType` is fail-closed: any string outside the vocabulary is a typed error — there is **no fallback classification** (IRT-29).

### 2.2 Instruction well-formedness (IRT-30)

An `Instruction` must carry: a non-empty ID; at least one direction; and **mandatory precedence metadata that exactly equals its trigger type's precedence**. An instruction with zero or mismatched precedence is refused as ill-formed before any evaluation — "Trigger set lacking precedence metadata → INVALID, fail closed" is enforced structurally, not by convention (IRT-30; `trigger_test.go TestIRT30MissingPrecedenceInformation`).

### 2.3 Direction vocabularies

Each trigger type admits exactly its lawful directions: T1 all nine preservation directions; T2 hold/release; T3 retire; T4 supersede; T5 archive; T6 expire. A direction outside its type's vocabulary is a typed refusal. This is what makes contradictory-duplicate cases *impossible to express lawfully* for T3/T4/T5/T6 (each has a single direction), confining genuine direction conflicts to T1 and T2 — where the engine still refuses them explicitly (T2 hold + release → INVALID; IRT-26).

### 2.4 Validation order (deterministic, fail closed)

`ResolveTriggers` evaluates in fixed order, each stage refusing before the next:

1. **Unknown type** → INVALID (IRT-29).
2. **Missing/incorrect precedence metadata** → INVALID (IRT-30).
3. **Empty directions** → INVALID.
4. **Direction vocabulary violation** → INVALID.
5. **Intra-instruction contradiction** → INVALID: T1 preserve-forever + not-preserved (IRT-28); T2 hold + release (IRT-26 variant).
6. **Dependency cycles** (`DependsOn`) → INVALID: circular or self-referential preservation instructions are refused, never unwound heuristically (IRT-27).
7. **Duplicate same-type instructions**: byte-identical duplicates deduplicate to a single instruction (IRT-26 determinism); conflicting duplicates → INVALID.
8. **Winner selection**: highest-precedence surviving trigger wins (IRT-21: T1..T6 all active → T1 wins; same input → same result).

### 2.5 Composition semantics

The winner composes with suppressed triggers, never silently discarding them:

- **T2 governance hold** ⇒ `Access = HELD`, policy level unchanged (hold is an access act, not a level act), and any T5/T6 in the same set is recorded as `Suppressed` (IRT-22, IRT-23: closure cannot override a hold — the archival action is suppressed, the hold remains effective).
- **T1 manual preservation** ⇒ all lower triggers recorded as `Overridden` (IRT-21 dominance).
- **T3 retirement / T4 supersession** ⇒ lifecycle transitions (RETIRED / SUPERSEDED) with a structural preservation floor: the posture cannot descend below PL-2 by composition (retirement deletes nothing — DEL-3; IPD-D3 §6 retired floor).
- **T6 expiry** ⇒ level resolution by class: Class F → PL-0 (the taxonomy floor, IPD-D3 §3); Class E → PL-2 archival-reference; **Classes A–D → typed refusal** (an authority act, ADR, determination or runtime record cannot be expired into non-preservation — only Class F can reach Not Preserved, per the accepted IPD-D1 taxonomy).
- **T2 hold + T3 retirement** compose without state collapse: lifecycle becomes Retired while access remains Held — both postures preserved simultaneously (IRT-24). **T2 hold + T4 supersession** likewise produce a single effective preservation state carrying both the superseded posture and the hold (IRT-25).

## 3. Doctrine conformance

- IPD-PD-3: precedence ATP-1 > ATP-2 > ATP-3 > ATP-4 > ATP-5 > ATP-6 is enforced, not documented.
- Addendum A1 IP-G9: every malformed, unknown, contradictory and ambiguous instruction scenario produces an explicit typed failure with **no silent action** — proven by the dedicated negative battery IRT-27..IRT-30 and the composition battery IRT-21..IRT-26.
- "Archival precedence shall be deterministic and replayable" (IPD-PD-3): purity plus mandatory precedence metadata makes resolution a pure function of recorded inputs (IRT-31).
- AG-4: no transport, no listeners; the engine is an in-process library function consumed by `Service.ApplyTriggers`.

## 4. Evidence

`internal/iceberg/trigger.go`; `internal/iceberg/policy.go` (composition into lawful transitions); tests `TestIRT2TriggerPrecedence`, `TestIRT3MalformedInstructionFailsClosed`, and the addendum battery `TestIRT21TriggerPrecedenceDominance` through `TestIRT32CatalogueCapturesTriggerResolutionLineage` in `trigger_test.go`. All passing; `go vet` clean.

## 5. Determination

The archival trigger engine is **REALISED**: T1..T6 resolve deterministically under the accepted precedence hierarchy; every ill-formed, contradictory, circular, unknown and ambiguous instruction is refused explicitly with no archival action; composition preserves rather than collapses concurrent postures; and resolution is a pure function of recorded inputs, making archival decisions replayable with zero variance. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D3 — Archival Policy Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the PL-0..PL-3 archival policy transitions (IR-3) been realised with proof of no silent loss, no silent downgrade and no trigger ambiguity?

## 2. Realisation of record

The policy engine is realised in `internal/iceberg/policy.go` (96 lines) as a pure decision function: `Apply(class, current PolicyLevel, access, lifecycle, res Resolution, resolutionErr error) Decision`. Every decision — applied, denied or invalid — is returned as data for unconditional catalogue recording (IR-D1 §2.2); nothing is mutated implicitly and nothing is refused silently.

### 2.1 The transition model

PL-0..PL-3 are carried as the accepted vocabulary of record (IPD-D3 §3; `taxonomy.go`), with an explicit rank order making descent and ascent machine-checkable. Custody postures move only through evaluated decisions.

### 2.2 De-escalation lawfulness (no silent downgrade)

Preservation descent is lawful **only** via a T1 manual act or the governing T2 instruction — every other descent is DENIED with a reason that cites the doctrine line ("policy de-escalation … is lawful only via expiry of the governing T2 instruction or a new T1 act (IPD-D2 §6); no silent downgrade").

**Doctrine-carved exception (disclosed):** the accepted IPD-D3 §3 model determines that a Class F derived artefact "enters as PL-1 temporary; PL-0 on window expiry; PL-2 only by T1/T2 override". Acceptance testing (IRT-14) exposed that the initial de-escalation guard denied this doctrine-lawful T6 descent. The fix was applied at the model root, not the test: the guard now admits exactly one carved exception — winner T6, class F, current PL-1, target PL-0 — grounded verbatim in IPD-D3 §3. A Class F artefact raised to PL-2 by T1/T2 override may **not** descend by mere window expiry (the carve-out is scoped to the PL-1 temporary posture). This correction is recorded here and in IR-D11 as an execution-time conformance fix, not a doctrine amendment: the doctrine was right and the first implementation was narrower than the doctrine.

### 2.3 The retired floor (retirement deletes nothing)

Once `Lifecycle == RETIRED`, no decision may descend the posture below PL-2 — enforced as an explicit DENIED with reason ("retired floor: a retired chain never descends below PL-2 … retirement deletes nothing, retirement closes"). This is the executable form of DEL-3 and IPD-PD-6: **retirement closes, nothing deletes**.

### 2.4 No trigger ambiguity

`Apply` never chooses between candidate readings: the resolution layer (IR-D2) yields exactly one winner or a typed INVALID, and INVALID resolutions produce `OutcomeInvalid` decisions with the winner field cleared — ambiguity is disclosed, never averaged.

### 2.5 No silent loss

Because `Catalogue.Record` appends every decision (applied, denied, invalid) with full inputs, winner and reason, a denied instruction is preserved evidence rather than discarded noise. The catalogue replay reconstruction (IRT-14) then proves that recorded history alone reproduces recorded custody — the demonstration material for IRT-32.

## 3. Doctrine conformance

- IPD-PD-2/PL model accepted: PL-0..PL-3 consumed verbatim; `canReachNotPreserved` admits only Class F (IPD-D1 taxonomy floor).
- IPD-PD-6: "Retirement deletes nothing. Retirement closes." — enforced as the retired floor.
- IRT-3 (fail-closed resolution): malformed trigger instructions surface as typed INVALID decisions with no archival action executed (`TestIRT3MalformedInstructionFailsClosed`).
- AG-4: policy evaluation is pure library logic; no runtime exposure.

## 4. Evidence

`internal/iceberg/policy.go`; `internal/iceberg/trigger.go` (t-level resolution); `internal/iceberg/catalogue.go` (unconditional recording, rebuild); tests `TestIRT2TriggerPrecedence`, `TestIRT3MalformedInstructionFailsClosed`, `TestIRT14CatalogueRebuildsFromTransitions`, `TestIRT22GovernanceHoldOverridesRetention`, `TestIRT23ClosureCannotOverrideHold`, `TestIRT24RetirementAndHoldComposition`, `TestIRT25SupersessionAndHoldComposition`. All passing; `go vet` clean.

## 5. Determination

The archival policy model is **REALISED**: PL-0..PL-3 transitions execute under explicit, doctrine-cited lawfulness rules; de-escalation is lawful only through governing acts plus the disclosed, doctrine-grounded Class F taxonomy floor; the retired floor is enforced structurally; and no decision path permits silent loss, silent downgrade or trigger ambiguity. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D4 — Rehydration Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the five rehydration paths RH-1..RH-5 (IR-4; IPD-PD-4) been realised as first-class, fail-closed capability — with the four rehydration states distinguished exactly as the accepted model requires?

## 2. Realisation of record

Rehydration is realised in `internal/iceberg/rehydrate.go` (338 lines) as `Service.Rehydrate(id, rh RehydrationClass, at ...store.RecordRef) RehydrationResult`, plus the separately governed `Service.Restore(id)`.

### 2.1 The outcome model (fail closed, fully typed)

Every rehydration returns exactly one of five explicit outcomes — **REHYDRATED / PARTIAL / DENIED / UNRECOVERABLE / INVALID** (the accepted IPD-D4 outcome model) — each carrying a reason string that cites the governing doctrine. There is no silent success, no partial-without-disclosure and no error-swallowing path.

### 2.2 The four states (IPD-D4 discipline)

Rehydration outcomes carry their `State` explicitly: **REFERENCE** (RH-4: evidence retrieved without operational state), **REPLAY** (RH-3: deterministic replay material), **RECONSTRUCT** (RH-2: point-in-time state rebuilt from the spine) and **RESTORE** (the governed return to operational liveness). The Reference→Replay→Reconstruct→Restore escalation discipline of the accepted model is structural, not narrative.

### 2.3 Entitlement and access gates (fail closed before any read)

1. **Entitlement gate:** the requested RH class must appear in the entry's catalogue entitlements (`Entry.Rehydration`); an entitled-class violation is INVALID before any store access.
2. **Access gate:** material at PL-3 (Dark Tier) or under HELD access requires the historical-access seam. The default seam is `DenyAllHistoricalAccess` (`hooks.go`), whose refusal cites ISR-4 — so pre-WS-S, all Dark-Tier and held rehydration is denied by construction. No permissive default exists (TSP-2; "a trust seam that cannot fail closed shall not exist").

### 2.4 RH-1 — Current state

Current-state rehydration first performs an **integrity precheck**: the stored bytes are retrieved and their SHA-256 digest compared against the admission-anchored `Entry.Digest`. A mismatch — or a store-level typed failure — returns **UNRECOVERABLE**: corruption is disclosed, never reconstructed around (`TestIRT13CorruptionDisclosedNotReconstructed`; RAT-B2-F-1 explicit corruption failure). If the artefact's chain resolves **RETIRED**, RH-1 returns **DENIED** with the doctrine reason: "retirement closes: a retired chain is disclosed as RETIRED, never served as current truth (DEL-3; PD-IPD-6a)" — historical truth is disclosed but never served as current truth (IR-D7). A retired chain is likewise never **restorable** (`Restore` denies on catalogue lifecycle *and* on registry chain posture — terminality holds whichever surface discloses it).

### 2.5 RH-2 — Historical state

Point-in-time rehydration requires **exactly one** `at` revision reference resolving inside the artefact's lineage; zero or multiple references, or a reference outside the spine, is INVALID. The returned material carries `State: RECONSTRUCT` — a reconstruction from chain disclosure, never a forked second history (IPD-D3 §5 posture 3).

### 2.6 RH-3 — Replay

Replay rehydration materialises the replay projection and verifies it through the accepted verifiers before returning: registry-backed artefacts through `VerifyRegistryReplay` (IR-D6), understanding artefacts through `VerifyUnderstandingReplay`. Replay material that cannot verify does not return as success.

### 2.7 RH-4 — Evidence

Evidence rehydration returns the admission-anchored content as `State: REFERENCE` — supporting evidence retrieved without recovering operational state (`TestIRT9EvidenceRehydration`).

### 2.8 RH-5 — Lineage

Lineage rehydration reconstructs the causality chain: for registry-backed artefacts a full lineage disclosure (identifier, verdict, state, superseded posture, derived-from chain, current tip, retired-by, tombstone binding, ordered lineage spine); for standalone artefacts a **PARTIAL** outcome whose omissions are enumerated per-item — partial results disclose per-omission lists, never silent elision (SP-5) (`TestIRT10LineageRehydration`).

## 3. Doctrine conformance

- IPD-PD-4: RH-1..RH-5 realised as the official model, each test-covered.
- IRT-6..IRT-10 acceptance tests: all passing against the realised paths.
- ISR-4 routed: historical access control exists as a fail-closed seam consumed at the access gate, not as an implemented authorisation engine (IR-D9).
- AG-4 / non-goals: rehydration is library functionality over the certified store and registry; no listeners, no service processes, no network.

## 4. Evidence

`internal/iceberg/rehydrate.go`; `internal/iceberg/hooks.go` (access seam); `internal/iceberg/catalogue.go` (entitlements, digest anchor); tests `TestIRT6CurrentStateRehydration`, `TestIRT7HistoricalStateRehydration`, `TestIRT8ReplayRehydrationRegistry`, `TestIRT9EvidenceRehydration`, `TestIRT10LineageRehydration`, `TestIRT13CorruptionDisclosedNotReconstructed`, `TestIRT16HooksFailClosed`. All passing; `go vet` clean.

## 5. Determination

The rehydration model is **REALISED**: five entitlement-gated, access-gated, integrity-checked paths with a fully typed five-outcome failure surface; the four rehydration states are structurally distinguished; corruption is disclosed rather than reconstructed; retired truth is denied as current truth at every path; and the default posture denies historical access until WS-S realises the trust seams. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D5 — Historical Reconstruction Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have reconstruction capabilities for Registry, Relationship, Understanding and Governance state (IR-5; consistent with PD-IPD-6a..e) been realised without forking a second history mechanism beside the spine?

## 2. Realisation of record

Historical reconstruction is realised through **chain disclosure rather than duplication** — the authoritative pattern determined by IPD-D3 §5: Iceberg never reconstructs what Registry Resolve already discloses deterministically. The realisation consumes the certified registry machinery (`internal/registry` spine, `Resolve`, lineage disclosure) and the understanding replay machinery (`internal/understandingevent` ReplayLoad/Reconstruct).

### 2.1 Registry state

Past registry state reconstructs through the resolution spine. `Rehydrate(id, RHHistoricalState, at)` rebuilds a point-in-time posture from exactly one lineage reference; `Rehydrate(id, RHLineage)` discloses the full causality chain — ordered lineage spine, superseded postures, derived-from chain, current tip, retired-by and tombstone binding — as a typed disclosure structure, complete with per-revision addressing. Every disclosure is a *reconstruction from the chain*, never a stored copy of history (chain-disclosure posture 3 of record).

### 2.2 Relationship state

Relationship records are Class D runtime records admitted through the same catalogue path; their historical state reconstructs through the same spine machinery and RH-2/RH-5 entitlements. Relationship stewardship doctrine is consumed, not redefined: provenance and lineage visibility arrive through the chain disclosure, and contradiction visibility remains the Synaptic surface's responsibility (P3-PD-4 preserved).

### 2.3 Understanding state

Understanding state reconstructs through the accepted replay machinery: `VerifyUnderstandingReplay` (IR-D6) loads the completed event via ReplayLoad and reconstructs it twice, requiring DeepEqual identity — so RH-3 replay rehydration of understanding material returns only verified, deterministically reproducible state. Replay metadata carriage and provenance completeness arrive from the accepted understandingevent doctrine (AC-B2-6), not re-implemented.

### 2.4 Governance state

Governance posture reconstructs as disclosure, not re-execution: custody transitions in the Preservation Catalogue record the full trigger-input → winner → outcome lineage (IR-D1 §2.2), so any past preservation decision is reconstructable — its inputs, its governing act, its outcome and its reason — by catalogue replay (`RebuildCustody`, IRT-14). Governance state is therefore historically reconstructable *as evidence*, while governance *decisions* remain WS-S ownership (NG-5 honoured: nothing here modifies governance stewardship, routing or decisions).

### 2.5 Terminality in reconstruction

Reconstruction obeys terminality: retired chains disclose as RETIRED (RH-1 denied as current truth; RH-2/RH-5 lineage disclosure still serves the historical truth — disclosed, not served as current). "Retirement deletes nothing. Retirement closes." is preserved at the reconstruction layer: the closed chain remains fully addressable and disclosable, permanently.

## 3. Doctrine conformance

- PD-IPD-6a..e: current truth served only through the active posture; historical truth disclosed through RH-2/RH-5; superseded and retired truth disclosed with their posture labels (the disclosure structure carries verdict, state and superseded flags verbatim).
- IPD-D3 §5: posture 3 (chain disclosure) is the authoritative pattern — no second history mechanism, no duplicated estate.
- IPD-PD-5 (historical reconstruction model accepted): RH-2 and RH-5 realise the model's two reconstruction paths; IRT-7 and IRT-10 verify them.
- NG-1..NG-6: no listeners, no service processes, no discovery or governance behaviour touched.

## 4. Evidence

`internal/iceberg/rehydrate.go` (RH-2/RH-5 paths, lineage disclosure); `internal/iceberg/replay.go`; `internal/iceberg/catalogue.go` (governance-lineage replay); `internal/registry` resolve machinery consumed as-is; tests `TestIRT7HistoricalStateRehydration`, `TestIRT10LineageRehydration`, `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`, `TestIRT12UnderstandingReplayVarianceNone`. All passing; `go vet` clean.

## 5. Determination

Historical reconstruction is **REALISED** for Registry, Relationship, Understanding and Governance state through the accepted chain-disclosure pattern: point-in-time and lineage reconstruction are entitlement-gated and fully disclosed; terminality is honoured at every reconstruction surface; and no second history mechanism exists beside the spine. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D6 — Replay Preservation Realisation

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the RP-1..RP-4 replay preservation obligations (IR-6) been realised with acceptance proof that **Equivalent Inputs → Equivalent Replay Outputs** for all RP-1 artefacts, at variance NONE?

## 2. Realisation of record

Replay preservation is realised in `internal/iceberg/replay.go` (142 lines) plus the RH-3 rehydration path, and is test-anchored at the doctrine surface rather than re-implemented: the accepted registry and understandingevent replay machinery is consumed and *verified*, never duplicated.

### 2.1 RP-1 — Registry replay (perpetual)

`RegistryReplayFingerprint` renders a resolution result as canonical JSON and reduces it to a SHA-256 fingerprint. `VerifyRegistryReplay(reg, identifier)` resolves the identifier twice and requires fingerprint identity. Non-existence is itself a stable projection: a never-existed identifier produces identical NOT_FOUND fingerprints on repeated verification — dark identifiers replay with variance NONE too (`TestIRT11RegistryReplayVarianceNone`). Perpetuality follows from the accepted replay ladder (Registry Replay **Perpetual**, IPD-PD-6 disposition record) and the fact that fingerprints derive purely from resolution outputs — nothing decays with age.

### 2.2 RP-1 — Understanding replay (perpetual)

`VerifyUnderstandingReplay(st, eventID)` loads the completed Understanding Event through the accepted `understandingevent.ReplayLoad` and reconstructs it twice through `Reconstruct`, requiring `reflect.DeepEqual` identity between reconstructions. RH-3 replay rehydration of understanding material additionally requires DeepEqual identity between successive rehydration payloads (`TestIRT12UnderstandingReplayVarianceNone` — failure text names IRT-12/IRT-19 jointly). Understanding Replay is **Perpetual** per the accepted ladder.

### 2.3 RP-2 — Tension replay (preserved)

Tension artefacts carry the RP-2 tier in the catalogue (`taxonomy.go` profiles) with RH-1/RH-2/RH-5 entitlements. Tension doctrine remains advisory-only and untouched (P3-PD-5 preserved); its replay obligation is preserved as classification and entitlement, realisable through the same catalogue/rehydration machinery when tension material is admitted.

### 2.4 RP-3/RP-4 — Evidence and derived replay

Evidence (Class E) carries RP-3 with RH-4/RH-5 entitlements: evidence is reference-rehydratable and lineage-disclosable without operational restoration. Derived artefacts (Class F) carry RP-4 with lineage entitlement: the derived artefact's own replay identity rests on its preserved Class E inputs (the IPD-D3 §3 Class E/F split) — PL-0 expiry of a Class F output is lawful precisely because its inputs, provenance carriage and replay metadata survive (replay identity survives persistence, AC-B2-6; corruption fails explicitly, RAT-B2-F-1).

### 2.5 Variance NONE as an executable property

No wall clock, randomness or environment reads exist anywhere in the replay verification paths: fingerprints are pure functions of resolution outputs; reconstruction is a pure function of persisted event material. Variance NONE is therefore a structural property, demonstrated empirically by repeated verification and rehydration with DeepEqual/fingerprint comparison (IRT-8, IRT-11, IRT-12, IRT-19).

## 3. Doctrine conformance

- IPD-PD-6 disposition record: Registry Replay Perpetual; Understanding Replay Perpetual; Tension Replay Preserved — the realised tier assignment matches the accepted ladder verbatim (`taxonomy.go` profile map).
- DR-3 (perpetual replay floor travels): the local variance-NONE floor is proven before any cross-node participation; DR-10 readiness rows carry the live fingerprints as WS-I gate inputs (IR-D8).
- AG-4 / non-goals: replay verification is library functionality; no mesh, no federation, no transport.

## 4. Evidence

`internal/iceberg/replay.go`; `internal/iceberg/rehydrate.go` (RH-3); `internal/iceberg/taxonomy.go` (RP tier profiles); tests `TestIRT8ReplayRehydrationRegistry`, `TestIRT11RegistryReplayVarianceNone`, `TestIRT12UnderstandingReplayVarianceNone`; readiness live evidence `TestIRT15ReadinessReport` (DR-3/DR-10 fingerprint rows). All passing; `go vet` clean.

## 5. Determination

Replay preservation is **REALISED**: RP-1 registry and understanding replay verify at variance NONE through doctrine-surface verifiers; RP-2 tension obligations are preserved as realised classification and entitlement; RP-3/RP-4 evidence and derived replay rest on the accepted Class E/F split; and Equivalent Inputs → Equivalent Replay Outputs holds structurally, not merely empirically. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D7 — Current vs Historical Truth Verification

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Has policy enforcement preventing **historical truth** from being served as **current truth** (IR-7) been realised, with acceptance exercised over Superseded / Retired / Tombstoned / Active chains?

## 2. Realisation of record

The current-truth boundary is enforced structurally across the registry resolve surface, the rehydration paths and the restore path — three independent enforcement points, so the boundary does not depend on any single surface behaving correctly.

### 2.1 Chain-posture enforcement at resolution

Registry resolution materialises `Document` bytes only for the **active tip** (and tombstone posture where bound): interior (superseded) revisions resolve with `Current` = tip and disclose their historical posture, but the served document is the current truth. Historical truth is *disclosed* (verdict, state, lineage, superseded flags) and never substituted for the current document at the resolution surface.

### 2.2 Enforcement at rehydration (PD-IPD-6a executable)

RH-1 current-state rehydration of an artefact whose chain resolves RETIRED is **DENIED** with the doctrine reason verbatim: "retirement closes: a retired chain is disclosed as RETIRED, never served as current truth (DEL-3; PD-IPD-6a)" (`rehydrate.go`; `TestIRT4CurrentTruthProtection` passes on a seeded superseded-then-retired chain). No federated read can merge historical truth into current truth at this node because the denial is posture-based, not access-based: no hook configuration, no credential and no future federation flag can flip it — only the chain posture itself determines it.

### 2.3 Enforcement at restore (DEL-3 terminality)

`Restore` — the only path that returns material as operationally live (`State: RESTORE`) — is denied for retired chains at both possible disclosures: the catalogue lifecycle (a T3 custody act) and the registry chain posture (DEL-4 tombstone binding). Whichever surface knows the chain is terminal, restore is doctrine-denied: "a retired chain can never be restored (DEL-3 terminality, IPD-D4 §3); retirement closes". Restore otherwise requires a recorded governing act (an applied T1/T2 transition) in the catalogue — there is no ungoverned restore path.

### 2.4 The four chain postures (acceptance coverage)

| Chain posture | Current truth | Historical truth | Enforcement |
|---|---|---|---|
| Active | Served (tip document; RH-1 rehydratable) | Disclosed via lineage spine | Resolution surface |
| Superseded | Served as the *successor's* tip (interior resolve discloses `Current` = tip) | Disclosed with superseded posture; RH-2 point-in-time reconstruction available | Resolution surface + RH-2 |
| Retired | **Never served** — RH-1 DENIED (PD-IPD-6a) | Disclosed as RETIRED; RH-2/RH-5 available; restore DENIED (DEL-3) | Rehydrate + Restore, dual-surface |
| Tombstoned | Addressable, never current | Disclosed with tombstone binding | Registry resolve + lineage disclosure |

### 2.5 Catalogue-side reinforcement

Custody transitions record lifecycle postures (ACTIVE/SUPERSEDED/RETIRED/TOMBSTONED) with their governing triggers, and the retired floor (IR-D3 §2.3) prevents any preservation downgrade of retired material — so the truth boundary cannot be eroded by a preservation-side posture change either.

## 3. Doctrine conformance

- IPD-PD-6: "Retirement deletes nothing. Retirement closes." and "historical truth shall be disclosed but shall not be served as current truth" — both are executable denials with doctrine-cited reasons, not comments.
- PD-IPD-6a..e: the enforcement map above realises each determination's posture discipline.
- IRT-4 / IRT-5 acceptance tests pass against seeded superseded and retired chains.
- Registry Resolve doctrine (RR-PD-1..PD-10) consumed unamended; RegistryHub semantics untouched.

## 4. Evidence

`internal/iceberg/rehydrate.go` (RH-1 retired denial; dual-surface Restore denial); `internal/iceberg/policy.go` (retired floor); `internal/registry` resolve surface (tip-only document materialisation, consumed unamended); tests `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`, `TestIRT15ReadinessReport` (DR-6/DR-7 live retired-chain denial evidence). All passing; `go vet` clean.

## 5. Determination

Current-vs-historical truth enforcement is **REALISED**: historical truth is disclosed but never served as current truth, at resolution, at rehydration and at restore; retirement and tombstone terminality are enforced on both the catalogue and registry surfaces; and the Superseded/Retired/Tombstoned/Active posture matrix is acceptance-covered. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D8 — Distributed Registry Readiness Evidence

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does the implementation produce preservation outputs sufficient for DR-1..DR-10 consumption (IR-9), proving Distributed Registry readiness **through local evidence** — without realising any distributed behaviour?

## 2. Realisation of record

WS-I readiness is realised in `internal/iceberg/readiness.go` (256 lines) as `Service.ReadinessReport() []ReadinessRow`: a **read-only, live** assessment executing no custody transition, admitting nothing and mutating nothing. Each row carries the DR identifier and title of record (IPD-D9 §3), a posture (READY / DEFERRED / BLOCKED) and grounded evidence combining the doctrine statement with live local demonstration.

### 2.1 The DR-1..DR-10 evidence floor

| Requirement | Live local evidence |
|---|---|
| **DR-1** Node-authoritative custody | All chains admitted under exactly one node custodian (DEL-4 tombstone binding); catalogue custody of every artefact reconstructs purely from recorded transitions with zero divergence; duplicate admission refused ET1 |
| **DR-2** Chain-identity invariance | Every catalogued chain identity resolves to itself — identity, never re-chained, re-keyed or re-ordered (RR-PD-3) |
| **DR-3** Perpetual replay floor travels | RP-1 tiers carried per artefact; live registry replay verification with fingerprints and variance NONE |
| **DR-4** Addressability survives preservation | Resolution locates active, superseded **and retired (tombstoned)** chains today; future addressability schemes (`lattice://node/identifier` — PRESERVED, UNDEFINED, NOT AUTHORISED FOR IMPLEMENTATION) inherit the duty to address archived and dark-tier material as readily as active material |
| **DR-5** Catalogue portability | Wire-grade canonical JSON export (byte count reported): sorted identity order, fixed key order, deterministic transitions — cross-runtime without Go-runtime assumptions (OSSD-PD-2; SCD-PD-4) |
| **DR-6** Truth-kind framing travels | Live RH-1 denial on retired chains ("historical truth is disclosed but never served as current truth", PD-IPD-6a) — no federated read may merge historical truth into current truth at any hop |
| **DR-7** Terminality is global | Live Restore denial on retired chains (DEL-3 terminality); retirement closes, nothing deletes — no future federation mechanism may soften this lifecycle invariant |
| **DR-8** Fail closed across the boundary | The fully typed five-outcome rehydration model, with the catalogue's recorded DENIED/INVALID refusals counted as evidence; partial results disclose per-omission lists, never silent elision (SP-5) |
| **DR-9** Trust seams at every preservation boundary | All four seams named, fail-closed and live-probed (Access/Encryption/Retention/Audit); cross-node preservation access out of scope by AG-4 pre-WS-S, not merely unimplemented |
| **DR-10** Cross-node replay equivalence as WS-I gate input | Local replay equivalence verified with variance NONE before any WS-I gate consumes it; WS-I must consume this doctrine rather than invent a weaker one (ratified charter) |

### 2.2 Readiness is computed, not asserted

The report's evidence strings are generated from live probes at report time: custody reconstruction is actually executed (DR-1), resolutions actually performed (DR-2/DR-4), replay verifiers actually run with fingerprints returned (DR-3/DR-10), retired-chain denials actually exercised (DR-6/DR-7), the export actually rendered (DR-5), and the access seam actually probed with its refusal captured (DR-9). A `BLOCKED` posture is emitted whenever any probe diverges or fails — the report cannot claim readiness it did not observe (`TestIRT15ReadinessReport` asserts completeness of DR-1..DR-10 and the presence of live DENIED evidence on DR-6/DR-7).

### 2.3 Scope discipline

The report defines **no** mesh behaviour, no cross-node semantics and no addressability syntax (IR-9's explicit boundary). It produces exactly what the ratification records require: the local preservation floor that future WS-I commissions must consume (`WSG-IPD01-ALL_DELIVERABLES.md` IPD-PD-7; WS-I charter "design in Lattice, validate in Chorais, refine in both"). Mesh Topology, Federation and family-aware addressing remain PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION.

## 3. Doctrine conformance

- DR-1..DR-10 (IPD-D9 §3) consumed verbatim as the requirement set.
- IPD-PD-7: WS-I shall consume these requirements — the report is the consumption interface, realised as data.
- IRT-15 passes; IRT-20 (preservation follows consequence) separately guards scope classification.
- AG-4: a read-only report method over in-process state; no listener, endpoint or service process.

## 4. Evidence

`internal/iceberg/readiness.go`; `internal/iceberg/catalogue.go` (wire-grade export); `internal/iceberg/replay.go`; tests `TestIRT15ReadinessReport`, `TestIRT11RegistryReplayVarianceNone`, `TestIRT4CurrentTruthProtection`, `TestIRT5RetiredChainPreservation`. All passing; `go vet` clean.

## 5. Determination

Distributed Registry readiness evidence is **REALISED**: DR-1..DR-10 are each answered with live, computed local evidence through a read-only readiness report; retired-chain truth-kind and terminality denials are demonstrated, not described; and no mesh, federation or addressability behaviour was realised. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D9 — Security Integration Readiness

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Have the WS-S security integration points (IR-10) been realised **as placeholders only** — Encryption Hooks, Protected Retention Hooks, Historical Access Hooks and Audit Hooks, all fail-closed, granting no permission and implementing no cryptography — such that ISR-1..ISR-5 are supported without being implemented?

## 2. Realisation of record

The four trust seams are realised in `internal/iceberg/hooks.go` (102 lines) as narrow interfaces with **fail-closed default implementations**, composed into every `Service` by `NewService` (there is no way to construct a Service without its four seams).

### 2.1 Historical access hook (ISR-4)

`AccessHook.AllowHistorical(subject, rh) (bool, reason)` is consulted at the rehydration access gate for PL-3 (Dark Tier) and HELD material. The default is `DenyAllHistoricalAccess`, whose refusal text cites ISR-4 and the WS-S routing: no historical access is granted pre-WS-S by anyone, for any rehydration class. No permissive default exists; a trust seam that cannot fail closed shall not exist.

### 2.2 Encryption hook (ISR-1/ISR-2)

`EncryptionHook.Protect` exists as a reserved seam. The default is `NoEncryptionHook`, which refuses as a typed ET1 citing ISR-1/ISR-2: **no cryptography, no keys, no key management** exists in this commission. The seam is wired where protected retention will consume it (WS-S realisation), and nothing else may reach it.

### 2.3 Retention hook (ISR-3)

`RetentionHook.PermitDowngrade` is the single lawful gate through which any preservation downgrade of protected material could ever pass. The default is `NoRetentionDowngrade`, refusing as typed ET1 citing ISR-3. The policy engine's de-escalation lawfulness (IR-D3) is independent of this hook — the hook is an *additional* gate reserved for WS-S protected-retention policy, not a bypass of the policy engine.

### 2.4 Audit hook (ISR-5)

`AuditSink.Record(AuditEvent{Op, ID, Detail})` receives events at every stewardship operation: admission, store admission, trigger resolution (with outcome and winner), rehydration and restore (with outcome and reason). The default `MemoryAuditSink` provides local evidence capability; governance integration of audit remains ISR-5 / WS-S scope — the sink contract reserves the integration point without realising any governance behaviour.

### 2.5 Why these are placeholders, not implementations

Each hook interface exposes the *minimum* surface its ISR requirement needs and nothing more: no credential types, no principal models, no policy languages, no cryptography. The defaults grant nothing and refuse with doctrine citations. WS-S can realise the seams by supplying hook implementations without any change to the preservation engine — the integration points exist; the trust does not.

### 2.6 Structural proof of non-realisation

IRT-17 scans every `.go` file's imports in the package for cipher/key material (`crypto/aes`, `crypto/cipher`, `crypto/rsa`, `crypto/ecdsa`, `crypto/ed25519`, `crypto/dsa`, `crypto/des`, `crypto/rc4`, `crypto/tls`, `crypto/x509`, `crypto/rand`, `crypto/md5`, `crypto/hmac`) and fails the battery on any presence. IRT-18 scans for network and federation surface (`net`, `net/http`, `net/rpc`, `crypto/tls`) with the same zero-tolerance posture. SHA-256 appears solely as an integrity digest over preserved content — an integrity anchor, not a confidentiality mechanism (defensible under IPD-D10: integrity is preservation scope; confidentiality is WS-S scope).

## 3. Doctrine conformance

- IPD-PD-8 / ISR-1..ISR-5: encryption, key management, protected retention, historical access control and auditability remain WS-S responsibilities — PRESERVED · ROUTED · NOT REALISED.
- TSP-1..TSP-3: every seam fails closed; no permissive defaults; no pass-through trust behaviour.
- IRT-16 (hooks present and fail-closed), IRT-17 (no cryptography), IRT-18 (no network/federation) all pass.
- AG-4 preserved: no trust enforcement, no listeners, no sockets.

## 4. Evidence

`internal/iceberg/hooks.go`; `internal/iceberg/service.go` (mandatory seam composition); `internal/iceberg/rehydrate.go` (access-gate consumption); `internal/iceberg/iceberg_test.go` (`TestIRT16HooksFailClosed`, `TestIRT17NoCryptography`, `TestIRT18NoNetworkNoFederation`); readiness DR-9 row (live seam probe). All passing; `go vet` clean.

## 5. Determination

Security integration readiness is **REALISED**: all four WS-S hooks exist as fail-closed placeholders composed into every service instance; the defaults grant nothing and refuse with ISR citations; no cryptography, keys, trust-fabric logic, network surface or federation exists anywhere in the package; and the seams are shaped so WS-S can realise ISR-1..ISR-5 without amending the preservation engine. Implementation-ready posture is the executor's self-assessment; acceptance authority remains with the Authority.

# IR-D10 — Acceptance Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

Does the realisation satisfy the full acceptance battery IRT-1..IRT-32 and discharge the release gates IP-G1..IP-G9, with no architectural constraint breached?

## 2. Acceptance battery — executor self-assessment

All tests reside in `internal/iceberg/iceberg_test.go` (IRT-1..20) and `internal/iceberg/trigger_test.go` (IRT-21..32) and run under `go test ./internal/iceberg/...` — **all passing**. These results are the *executor's evidence*; acceptance authority remains with the Authority.

| Test | Requirement exercised | Result |
|---|---|---|
| IRT-1 | Preservation classification completeness: classes A–F assigned and persisted per artefact kind through the fail-closed profile map | PASS (`TestIRT1PreservationClassificationCompleteness`) |
| IRT-2 | Trigger precedence: conflicting triggers resolve by ATP precedence; same input → same result | PASS (`TestIRT2TriggerPrecedence`) |
| IRT-3 | Fail-closed resolution: malformed instruction → explicit typed failure, no archival action | PASS (`TestIRT3MalformedInstructionFailsClosed`) |
| IRT-4 | Current truth protection: superseded chain — historical truth disclosed, current truth served | PASS (`TestIRT4CurrentTruthProtection`) |
| IRT-5 | Retired chain preservation: retirement closes, nothing deleted | PASS (`TestIRT5RetiredChainPreservation`) |
| IRT-6 | RH-1 current-state rehydration accurate | PASS (`TestIRT6CurrentStateRehydration`) |
| IRT-7 | RH-2 historical state reconstruction accurate | PASS (`TestIRT7HistoricalStateRehydration`) |
| IRT-8 | RH-3 replay rehydration: replay identity preserved, variance NONE | PASS (`TestIRT8ReplayRehydrationRegistry`) |
| IRT-9 | RH-4 evidence rehydration without operational state | PASS (`TestIRT9EvidenceRehydration`) |
| IRT-10 | RH-5 lineage rehydration complete | PASS (`TestIRT10LineageRehydration`) |
| IRT-11 | RP-1 registry replay: equivalent inputs → equivalent resolution (incl. dark identifiers) | PASS (`TestIRT11RegistryReplayVarianceNone`) |
| IRT-12 | RP-1 understanding replay: equivalent inputs → equivalent understanding | PASS (`TestIRT12UnderstandingReplayVarianceNone`) |
| IRT-13 | Corruption detection: tampered artefact → UNRECOVERABLE explicitly, no reconstruction | PASS (`TestIRT13CorruptionDisclosedNotReconstructed`) |
| IRT-14 | Preservation catalogue integrity: custody fully reconstructs from transitions, fail-closed on divergence | PASS (`TestIRT14CatalogueRebuildsFromTransitions`) |
| IRT-15 | WS-I readiness: DR-1..DR-10 complete, live DENIED evidence on DR-6/DR-7 | PASS (`TestIRT15ReadinessReport`) |
| IRT-16 | Trust seams present and fail-closed (no hook grants anything) | PASS (`TestIRT16HooksFailClosed`) |
| IRT-17 | No encryption implemented: no cipher/key imports anywhere in the package | PASS (`TestIRT17NoCryptography`) |
| IRT-18 | No federation introduced: no net/network imports | PASS (`TestIRT18NoNetworkNoFederation`) |
| IRT-19 | Replay variance: registry variance NONE and understanding variance NONE | PASS — exercised by the same assertions as IRT-11/IRT-12; the in-test annotations name IRT-8/IRT-19, IRT-11/IRT-19 and IRT-12/IRT-19 jointly (`iceberg_test.go`) |
| IRT-20 | Preservation follows consequence: all artefact classes obey taxonomy rules | PASS (`TestIRT20PreservationFollowsConsequence`) |
| IRT-21 | Trigger precedence dominance: T1..T6 simultaneous → T1 wins, deterministic | PASS (`TestIRT21TriggerPrecedenceDominance`) |
| IRT-22 | Governance hold overrides retention: hold effective, no archival downgrade | PASS (`TestIRT22GovernanceHoldOverridesRetention`) |
| IRT-23 | Closure cannot override hold: held artefact remains held, archive suppressed | PASS (`TestIRT23ClosureCannotOverrideHold`) |
| IRT-24 | Retirement + hold composition: lifecycle Retired, access Held — no state collapse | PASS (`TestIRT24RetirementAndHoldComposition`) |
| IRT-25 | Supersession + hold composition: single effective preservation state | PASS (`TestIRT25SupersessionAndHoldComposition`) |
| IRT-26 | Duplicate trigger determinism: identical duplicates deduplicate; conflicting duplicates refused | PASS (`TestIRT26DuplicateTriggerDeterminism`) |
| IRT-27 | Circular preservation instruction: INVALID, explicit refusal, no archival action | PASS (`TestIRT27CircularPreservationInstruction`) |
| IRT-28 | Contradictory authority instruction (preserve-forever + not-preserved): INVALID, fail closed | PASS (`TestIRT28ContradictoryAuthorityInstruction`) |
| IRT-29 | Unknown trigger type: INVALID, fail closed, no fallback classification | PASS (`TestIRT29UnknownTriggerType`) |
| IRT-30 | Missing precedence information: INVALID, fail closed | PASS (`TestIRT30MissingPrecedenceInformation`) |
| IRT-31 | Trigger replay consistency: equivalent trigger set → equivalent archival outcome, variance NONE | PASS (`TestIRT31TriggerReplayConsistency`) |
| IRT-32 | Catalogue captures trigger-resolution lineage: all inputs, winner, resulting state, transition history | PASS (`TestIRT32CatalogueCapturesTriggerResolutionLineage`) |

## 3. Release gates

| Gate | Discharge evidence |
|---|---|
| **IP-G1** Preservation Catalogue operational | Catalogue admits, records, rebuilds and exports wire-grade (`IR-D1`; IRT-1, IRT-13, IRT-14, IRT-32) |
| **IP-G2** Trigger Engine operational | T1..T6 deterministic, fail-closed resolution with full negative battery (`IR-D2`; IRT-2, IRT-3, IRT-21..IRT-31) |
| **IP-G3** Rehydration operational | RH-1..RH-5 entitlement-gated, access-gated, integrity-checked (`IR-D4`; IRT-6..IRT-10, IRT-13, IRT-16) |
| **IP-G4** Replay Preservation operational | RP-1 verified at variance NONE; RP-2..RP-4 tiers carried (`IR-D6`; IRT-8, IRT-11, IRT-12, IRT-19) |
| **IP-G5** WS-S hook points present | Four fail-closed seams composed into every Service (`IR-D9`; IRT-16, IRT-17, IRT-18) |
| **IP-G6** DR readiness demonstrable | Live DR-1..DR-10 readiness report with computed evidence (`IR-D8`; IRT-15) |
| **IP-G7** Acceptance battery passing | `go build ./...`, `go vet ./internal/iceberg/...`, `go test ./internal/iceberg/...` clean; broader `go test ./internal/... ./sdk/...` green |
| **IP-G8** Trigger conflict battery | IRT-21..IRT-32 all passing (`trigger_test.go`) |
| **IP-G9** Fail-closed preservation engine | Every malformed/unknown/contradictory/ambiguous scenario yields explicit failure, no silent action (IRT-3, IRT-26..IRT-30) |

## 4. Execution-time conformance corrections (disclosed)

Two defects were found *by the acceptance battery itself* and fixed at the model root; both are recorded because the Authority should see exactly what changed and why:

1. **De-escalation guard vs Class F taxonomy floor (IRT-14).** The initial `Apply` guard denied the doctrine-lawful T6 descent of a Class F PL-1 temporary to PL-0. IPD-D3 §3 is explicit ("PL-0 on window expiry; PL-2 only by T1/T2 override"), so the fix narrowed the guard with a scoped carve-out (winner T6 ∧ class F ∧ current PL-1 ∧ target PL-0) — doctrine was right, implementation was narrower than doctrine. No test was weakened; the test exposed an implementation defect.
2. **Terminality surface gap (IRT-15).** `Restore` and the DR-6/DR-7 readiness probes initially consulted only the catalogue lifecycle, missing registry-posture terminality (DEL-4 tombstone binding). `Restore` now denies on both surfaces, and the readiness probes gate on a `terminalChain` check covering both. Terminality is now enforced whichever surface discloses it.

Neither correction amends doctrine, semantics or any accepted determination; both strengthen conformance to accepted doctrine.

## 5. Architectural boundary review

- **No AG-4 violations:** no listeners, sockets, endpoints, transport instantiation or trust enforcement anywhere in the package (IRT-17/IRT-18 prove the import surface; the code is library-only).
- **No non-goal breaches:** no encryption, key stores, secrets management, authentication, authorisation, federation, mesh routing or distributed-registry runtime (IR-D9 §2.6).
- **Doctrine unamended:** Registry Resolve, Current Truth, Relationship Stewardship, Discovery, Tension and Trust/WS-I ownership all consumed unamended; Discovery Influence remains NOT ESTABLISHED; Tension remains advisory-only.
- **P5-D/P5-R boundary:** service contracts and trust seams referenced by identity only; no realisation beyond the preservation scope of this commission.

## 6. Determination

The executor's self-assessment is: **IRT-1..IRT-32 PASS · IP-G1..IP-G9 DISCHARGED** · architectural constraints preserved · two disclosed execution-time conformance corrections, both grounded in accepted doctrine. The commission is complete within scope. Final acceptance authority remains with the Authority; this report is evidence, not acceptance.

# IR-D11 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What is the complete, reproducible evidence corpus for this realisation — code, tests, verification runs and doctrine bindings — such that the Authority (or any successor executor) can independently re-derive every determination in IR-D1..IR-D10?

## 2. Realised code (the primary evidence)

Package `internal/iceberg` in the Lattice runtime (`github.com/chorais/lattice`) — ten source files, ~2,530 lines:

| File | Lines | Realises | Key doctrine bindings |
|---|---|---|---|
| `doc.go` | 42 | Package posture: AG-4 preserved; single runtime, single node | IPD-PD-1; commission non-goals |
| `taxonomy.go` | 250 | Classes A–F; nine artefact kinds with fail-closed `ProfileOf`; PL-0..PL-3; RH-1..RH-5; RP-1..RP-4; StateKind REFERENCE/REPLAY/RECONSTRUCT/RESTORE | IPD-D1; IPD-D3 §3; IPD-D4; IPD-D7 |
| `trigger.go` | 499 | T1..T6, lawful direction vocabularies, mandatory precedence metadata, pure `ResolveTriggers` with eight-stage validation order and composition semantics | IPD-D2 (ATP-1..6); Addendum A1 |
| `policy.go` | 96 | Pure `Apply` decision engine: de-escalation lawfulness (+ disclosed Class F taxonomy-floor carve-out), retired floor | IPD-D3 §3/§6; DEL-3 |
| `catalogue.go` | 282 | Preservation Catalogue: entries, transition records, fail-closed admission, `RebuildCustody`, wire-grade export | IPD-D3 §6; DR-1/DR-5 |
| `rehydrate.go` | 338 | `Rehydrate` (RH-1..RH-5, five-outcome model, four states, entitlement + access gates, integrity precheck) and governed `Restore` | IPD-D4; PD-IPD-6a; DEL-3/DEL-4; ISR-4 |
| `replay.go` | 142 | `RegistryReplayFingerprint`, `VerifyRegistryReplay`, `VerifyUnderstandingReplay` | RP-1..RP-4; AC-B2-6; RAT-B2-F-1 |
| `hooks.go` | 102 | Four trust seams with fail-closed defaults (`DenyAllHistoricalAccess`, `NoEncryptionHook`, `NoRetentionDowngrade`, `MemoryAuditSink`) | ISR-1..ISR-5 |
| `service.go` | 123 | Composition root: mandatory seams, `Admit`/`AdmitStore`, `ApplyTriggers` (records before surfacing), audit | IR-1..IR-10 |
| `readiness.go` | 256 | Read-only live `ReadinessReport` across DR-1..DR-10 with computed evidence | IPD-D9 §3; IR-9 |

## 3. Test evidence

`internal/iceberg/iceberg_test.go` (775 lines, IRT-1..20) and `internal/iceberg/trigger_test.go` (325 lines, IRT-21..32) — 32 test functions, all passing (IRT-19 exercised jointly with IRT-8/11/12; in-test annotations name the pairing). Fixtures are the **byte-stable** repository/understanding fixtures consumed read-only; no fixture was edited. Seeded chains use the certified registry Create/Update/Remove surface and the full exported understandingevent construction floor, so the tests exercise the same doctrine surfaces production code does.

## 4. Verification runs of record

```
go build ./...                          → clean
go vet ./internal/iceberg/...           → clean
go test ./internal/iceberg/...          → ok (all 32 tests pass)
go test ./internal/... ./sdk/...        → ok (all packages; sdk 52/52 pre-existing tests undisturbed)
```

## 5. Doctrine bindings consumed (unamended)

- **Design package:** IPD-PD-1..PD-8 (Iceberg stewardship DEFINED; taxonomy; trigger hierarchy; rehydration model; historical reconstruction; current/historical truth; DR requirements; ISR handoff).
- **Requirements frameworks:** IR-1..IR-10 (realisation), IRT-1..IRT-32 (acceptance), IP-G1..G9 (+A1's IP-G8/G9), AC-IPR-16..20 (conflict handling, precedence enforcement, fail-closed behaviour, catalogue lineage, zero-variance replay).
- **Inherited doctrine:** DEL-3 (retirement closes), DEL-4 (tombstone chain-identity binding), PD-IPD-6a..e (truth-kind discipline), RR-PD-1..PD-10 (Registry Resolve), RP-1..RP-4 (replay ladder), RH-1..RH-5, ATP-1..ATP-6, PL-0..PL-3, DR-1..DR-10, ISR-1..ISR-5, SP-5 (no silent elision), RAT-B2-F-1 (explicit corruption failure), AC-B2-6 (replay identity survives persistence).
- **Boundaries preserved:** AG-4 (no listeners/transport/trust enforcement); TSP-1..TSP-3 (fail-closed seams); WS-S ownership of trust; WS-I ownership of mesh/federation; Discovery Influence NOT ESTABLISHED; Tension advisory-only; `lattice://node/identifier` style addressing PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION.

## 6. Execution-time corrections (for the Authority's inspection)

1. **`policy.go` de-escalation guard** narrowed with the doctrine-grounded Class F taxonomy-floor carve-out (T6 ∧ Class F ∧ PL-1 → PL-0), exposed by IRT-14; grounded verbatim in IPD-D3 §3 (IR-D3 §2.2).
2. **`rehydrate.go` Restore + `readiness.go` probes** extended to honour registry-posture terminality (DEL-4) alongside catalogue-lifecycle terminality, exposed by IRT-15 (IR-D7 §2.3; IR-D8).

Both corrections strengthen conformance; neither amends doctrine, semantics or accepted determinations. No other production file outside `internal/iceberg/` was modified by this commission.

## 7. Corpus inventory

- Commission instruments: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 + Addendum A1 (Authority record).
- Deliverables: IR-D1..IR-D11 (this set), aggregated byte-faithfully as `WSG-IR01-ALL_DELIVERABLES.md` via `chorais/scripts/regen-ir01-aggregate.py`; verification hash recorded in the session-log (§59), never inside the aggregate.
- Session record: §59 of the Tranche-17 session log.

## 8. Determination

The evidence corpus is **COMPLETE and REPRODUCIBLE**: every determination in IR-D1..IR-D10 traces to named code, named tests, executed verification commands and cited doctrine; the acceptance battery that governed the work is itself part of the corpus; and the two execution-time corrections are disclosed with their doctrinal grounding. The corpus is the executor's evidence for the Authority's acceptance review of AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01.
