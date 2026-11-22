# ECOS-F:3:3
# D-3 — Recovery & Preservation Derivation Report

## Status

Execution Deliverable — Derivation Evidence

## Work Unit

```text
ECOS-F:3:3
F-C Lifecycle & Preservation Cohort Derivation
```

## Scope Of This Report

Field-level derivation evidence for the mandated Phase 2 classes — the
ADR-0137 recovery and preservation cohort:

```text
CCR-STAGE-17   FC-SNAPSHOT-MANIFEST
CCR-STAGE-18   FC-SNAPSHOT-LAYER-RECORDS
CCR-STAGE-19   FC-VERIFICATION-GATE-RECORDS
CCR-STAGE-20   FC-RECOVERY-OUTCOME-RECORDS
CCR-STAGE-21   FC-REHYDRATION-RECORDS
CCR-STAGE-22   FC-DRIFT-OBSERVATION-RECORDS
CCR-STAGE-23   FC-RETENTION-ENFORCEMENT-RECORDS
```

Register location:

```text
lattice/contracts/families/fc-lifecycle-preservation.yaml
```

Phase ordering was honoured: all seven Phase 2 classes were derived only
after Phase 1 (CCR-STAGE-15, CCR-STAGE-16) was completed and registered
(ECOS-F:3:3 mandated order — "no recovery-class derivation may be accepted
before S15 and S16 are completed").

---

# OBS-3 Determination Pins

The ECOS-F:3:1 audit standard requires owning determinations to be pinned
per class. The register's original F-C entries cited the ADR-0137
responsibility table without determination pins. Pins were established at
derivation time against ADR-0137 ratification history:

| Class | Staging ref | Pinned owning determination | Pin basis |
|-------|-------------|------------------------------|-----------|
| FC-SNAPSHOT-MANIFEST | CCR-STAGE-17 | ADR-0137 D-3 (with D-5, Determination 5) | Already D-3-pinned at staging; D-5/Det-5 contribute the restoration-order and completeness-verification duties the manifest fields carry |
| FC-SNAPSHOT-LAYER-RECORDS | CCR-STAGE-18 | ADR-0137 D-3 (six ratified layers) | Already D-3-pinned at staging |
| FC-VERIFICATION-GATE-RECORDS | CCR-STAGE-19 | ADR-0137 D-4 | Previously unpinned (responsibility-table citation); pinned to D-4 backup doctrine |
| FC-RECOVERY-OUTCOME-RECORDS | CCR-STAGE-20 | ADR-0137 D-5 (with ADR-0136 D-8) | Previously unpinned; pinned to D-5 recovery mechanics under D-8 recovery-state doctrine |
| FC-REHYDRATION-RECORDS | CCR-STAGE-21 | ADR-0137 D-7 (executing ADR-0136 D-1, D-2) | Previously unpinned; pinned to D-7 rehydration behaviour |
| FC-DRIFT-OBSERVATION-RECORDS | CCR-STAGE-22 | ADR-0137 D-9 | Previously unpinned; pinned to D-9 drift detection (F12-OQ5 resolved discipline-determined) |
| FC-RETENTION-ENFORCEMENT-RECORDS | CCR-STAGE-23 | ADR-0137 D-10 (executing ADR-0136 D-9 / F12-OQ3) | Previously unpinned; pinned to D-10 retention enforcement |

Each pinned determination is now recorded verbatim in the register entry's
`owning_determination` field with the pin-provenance sentence in
`derivation_source`. No pin was invented: each is grounded in the owning
ADR's own determination text.

---

# CCR-STAGE-17 — FC-SNAPSHOT-MANIFEST

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-3** (the snapshot model — the manifest metadata
block, the six ratified layers, the snapshot negations; snapshots are
lattice-scoped with no bridge-level aggregate posture), with **D-5**
(recovery mechanics — the manifest-ordered restoration sequence and
completeness verification duties the manifest's ordering and count fields
carry) and **Determination 5** (dependency ordering).

Classification grounding: **ADR-0136 D-3 closing rule** — preservation
machinery record material, retained-operational, never ephemeral.

## Derived Field Surface (8 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier; the snapshot identity element of the D-3 manifest metadata. |
| 2 | Snapshot Timestamp | ADR-0137 D-3 manifest metadata (F:12.5) | TemporalInstant, exactly-one. |
| 3 | Scope | ADR-0137 D-3 manifest metadata; snapshot scope paragraph | StructuredRecord, exactly-one. Snapshots are lattice-scoped preservation units (F:12.5); within a bridge lattice (ADR-0135), records are captured inside the bridge estate's own governance boundary and no snapshot construct produces a bridge-level aggregate posture. |
| 4 | Producer | ADR-0137 D-3 manifest metadata | StructuredRecord, exactly-one; producing actor and act provenance. Snapshot creation/scheduling/retention are operational acts — no governance act is required to snapshot (D-3 Not A Governance Act). |
| 5 | Layer Counts | ADR-0137 D-3 manifest metadata; D-5 recovery inputs | StructuredRecord, exactly-one; per-layer artefact counts for the six ratified layers, for completeness verification. |
| 6 | Captured Versions | ADR-0137 D-3 manifest metadata; D-5 | StructuredRecord, exactly-one; recorded-state versions captured — completed layers verify against manifest counts and versions. |
| 7 | Dependency Ordering | ADR-0137 D-3 manifest metadata, Determination 5; D-5 restoration sequence (F:12.8 manifest-ordered) | Sequence of Text, exactly-one; the ratified restoration order Assertions → Relationships → Collections → Engrams → Governance → Exchange State → Operational. |
| 8 | Archive References | ADR-0137 D-3 manifest metadata; D-5 archive-reference eligibility | RecordReferenceSet, zero-or-more; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM]. Archived content is referenced, never inlined; a reference is a recovery input only against preserved archive state — unverifiable references are reported, never silently skipped (D-5). |

## Derived Invariant Surface (4 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Snapshot ≠ authoritative state — the estate's authoritative state is its recorded state; the active estate never defers to a snapshot as its state | ADR-0136 D-8; ADR-0137 D-3 |
| 2 | Snapshot acts are operational — never a governance act, never a state change, never a visibility mechanism, never a trust evaluation; capturing mutates nothing | ADR-0137 D-3 negations |
| 3 | Archived content is referenced, never inlined | ADR-0137 D-3; D-5 archive-reference eligibility |
| 4 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **No bridge aggregate**: the Scope field value-rule carries the D-3
  lattice-scoping paragraph verbatim in intent — snapshots never create a
  bridge-level aggregate posture (F:12.5; ADR-0135 boundary).
- **Manifest completeness fields are recovery duties**: Layer Counts,
  Captured Versions and Dependency Ordering exist because D-5 requires
  recovery to verify layer completeness against the manifest and follow
  the manifest's ordering — the manifest is the recovery contract's
  checkpoint surface, not descriptive decoration.

---

# CCR-STAGE-18 — FC-SNAPSHOT-LAYER-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-3** (the six ratified snapshot layers and their
per-layer owning disciplines; the snapshot negations).

Classification grounding: **ADR-0136 D-3 closing rule** as for the
manifest — retained-operational, never ephemeral; layer contents are
captured as recorded, never re-derived.

## Derived Field Surface (5 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Layer | ADR-0137 D-3 six ratified layers (F:12.5 contents, doctrine-ratified) | ClosedEnumValue, value-carrying; enum [Assertion, Relationship, Collection, Engram, Governance, Exchange] transcribed verbatim. The Operational restoration stage (D-5) is Tier 3/4 operational state — not one of the six layers — and is not enumerated. |
| 3 | Manifest Reference | Derivation-time structural judgment (disclosed below); duties per ADR-0137 D-5 | RecordReference, exactly-one; typed [FC-SNAPSHOT-MANIFEST]; carries target_class (IR-4). Binds each layer record to its governing manifest. |
| 4 | Captured Material | ADR-0137 D-3 per-layer owning disciplines | StructuredRecord, exactly-one; the layer's captured material exactly as recorded — Assertion per ADR-0116/0117, Relationship per ADR-0118/0119, Collection per ADR-0125, Engram per ADR-0122/0123 (Tier 2 where present), Governance per ADR-0136 classification, Exchange with the ADR-0130 provenance floor intact. |
| 5 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (3 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Captured as recorded, never re-derived — capturing never mutates tier assignments, record grades, lifecycle states, governance state, classifications or trust records | ADR-0137 D-3 Not A State Change |
| 2 | Engram Tier 2 material is captured where present and is not guaranteed identical on regeneration — drift detection applies to regenerated Engrams | ADR-0122; ADR-0137 D-8, D-9 |
| 3 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Manifest Reference is a disclosed structural judgment**: the binding
  is not a separately enumerated D-3 manifest element, but D-5 requires
  recovery to follow the manifest's ordering and verify layer
  completeness against the manifest's counts and versions — duties only
  satisfiable if each layer record names its manifest. The judgment and
  its rationale are recorded verbatim in the register entry's notes.
- **Operational is deliberately absent from the enum**: the six-value set
  is exactly the D-3 layer set. The D-5 Operational restoration stage is
  recorded in the enum field's notes as not-a-layer, preventing silent
  set drift at generation time.

---

# CCR-STAGE-19 — FC-VERIFICATION-GATE-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-4** (backup doctrine — verification gates
eligibility fail-closed; an unverified backup is not a recovery input;
eligibility determined by verification, never by recency, convenience or
availability; backup contents include verification data and signatures).

Classification grounding: **full** — D-4 determines the gate's semantics
verbatim (fail-closed eligibility; checked material = the backup's
verification data and signatures). The act record follows the R-2 binding
adopted for preservation act records (ADR-0137 D-12; ADR-0129).

## Derived Field Surface (6 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Backup Reference | ADR-0137 D-4 backup doctrine; ADR-0116 D-5 derived-artefact note precedent | Text locator, exactly-one — not a RecordReference (disclosed below). Locates the verified backup package. |
| 3 | Verification Outcome | ADR-0137 D-4 (verification gates eligibility, fail-closed) | ClosedEnumValue, value-carrying; enum [Pass, Fail]. The binary outcome is the eligibility decision itself; no third outcome is admitted. |
| 4 | Checked Material | ADR-0137 D-4 backup contents | StructuredRecord, exactly-one; the integrity material checked — verification data and signatures (post-restore and pre-restore verification; integrity and origin attestation) — and the checks performed. |
| 5 | Gate Recorded At | ADR-0137 D-12; ADR-0129 (R-2 binding) | TemporalInstant, exactly-one; the act record's timestamp. |
| 6 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (3 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Fail-closed eligibility — a backup whose verification or signature check fails is not a recovery input; eligibility is determined by verification, never by recency, convenience or availability | ADR-0137 D-4 |
| 2 | The gate never confers authority — verification is an operational act creating no governance act, no visibility outcome and no trust evaluation | ADR-0137 D-4 backup negations |
| 3 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Backup Reference as Text locator (disclosed)**: backup packages are
  preservation artefacts, not register record classes, so there is no
  register class to type a RecordReference against. The ADR-0116 D-5
  derived-artefact note precedent (preservation packages sit outside the
  record register) governs. Typed-reference discipline (IR-4) is therefore
  not applicable to this field; the choice and precedent are recorded
  verbatim in the register notes.
- **Binary enum derived from ratified posture (disclosed)**: D-4 names no
  enumerated list, but the fail-closed eligibility doctrine admits exactly
  two outcomes — verified (eligible) and unverified (never a recovery
  input). The enum is the recorded form of that posture, with the
  authority cited in `enum_authority`; no third outcome (e.g. "skipped")
  is admissible because an unverifiable gate result is a Fail, never a
  bypass.

---

# CCR-STAGE-20 — FC-RECOVERY-OUTCOME-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
ADR-0136 — Knowledge Lifecycle and Storage Tiering (D-8 doctrine)
```

Owning determination: **D-5** (recovery mechanics — the restoration
sequence, fail-closed recovery inputs, the ADR-0136 never-recomputes
constraints executed verbatim, the partial-recovery posture, recovery ≠
rehydration), governed by **ADR-0136 D-8** (recovery-state doctrine —
recovery restores recorded state and never recomputes).

Classification grounding: **full** — D-5 determines the recovery record's
semantics verbatim; the outcome record binds act and outcome per the R-2
pattern (ADR-0137 D-12; ADR-0129).

## Derived Field Surface (7 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Recovery Inputs | ADR-0137 D-5 recovery inputs | StructuredRecord, exactly-one; the fail-closed admissible inputs consumed — verified backups (D-4 eligibility), snapshot manifests (ordering + completeness counts), archive references valid against preserved archive state, and recorded state. Recovery never synthesises state to fill a gap. |
| 3 | Restored Layers | ADR-0137 D-5 restoration sequence; D-8 regeneration act records | Sequence of StructuredRecord, zero-or-more (may be empty where nothing restored yet); ordered per the ratified sequence, each element recording one restored layer with restored state and verification result; Engrams restored where recorded and regenerated where absent (regeneration recorded per D-8). |
| 4 | Recovery Outcome State | ADR-0137 D-5 partial-recovery posture | ClosedEnumValue, value-carrying; enum [Complete, Partial]. While recovery is incomplete the estate operates fail-closed and absent layers are absent, never presumed. |
| 5 | Reported Anomalies | ADR-0137 D-5 | StructuredRecord, zero-or-more; may be empty on clean completion. Failures, unverifiable archive references and verification shortfalls are reported, never silently repaired or skipped. |
| 6 | Recovery Recorded At | ADR-0137 D-12; ADR-0129 (R-2 binding) | TemporalInstant, exactly-one. |
| 7 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (4 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | The ADR-0136 never-recomputes list binds the outcome verbatim — no re-evaluation of trust, no re-derivation of status, no re-classification of visibility, no re-acceptance, no resurrection, no silent regeneration | ADR-0137 D-5 executing ADR-0136 D-8; AB-01 |
| 2 | Recovery is not rehydration — recovery restores recorded state including archive state; rehydration is a separate governance-authorised act | ADR-0137 D-5, D-7 |
| 3 | No synthesis — recovery consumes recorded state only; absent layers are absent, never presumed | ADR-0137 D-5 |
| 4 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Binary enum derived from ratified posture (disclosed)**: D-5's
  partial-recovery posture admits exactly two outcome states — Complete
  and Partial — because an incomplete recovery operates fail-closed and
  cannot be recorded as success. The enum is the posture's recorded form;
  no third state is admitted.
- **The never-recomputes list is an invariant, not a field**: D-5 executes
  the ADR-0136 D-8 list verbatim as behavioural constraint; the derivation
  binds it as INV-1 rather than duplicating it as record content.
- **Restored Layers is the R-2 record trail**: the field reproduces the
  record trail, never a new one — restored-layer elements carry restored
  state and verification results as recorded facts, never recomputed
  adjudications.

---

# CCR-STAGE-21 — FC-REHYDRATION-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-7** (rehydration behaviour — the
governance-authorised return of an archived artefact to the active fabric;
act record contents: who authorised, when, what was rehydrated, act and
outcome bound; the rehydration never-list), executing ADR-0136
Determinations 1 and 2.

Classification grounding: **full** — D-7 fixes the act record's contents
verbatim; the record is a governance record of the act. No residual
derivation is owed.

## Derived Field Surface (6 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Rehydrated Artefact | ADR-0137 D-7 act record "what was rehydrated"; D-7 never-list (deleted knowledge never rehydratable) | RecordReference, exactly-one; typed [FA-ASSERTION, FA-RELATIONSHIP, FA-COLLECTION, FA-ENGRAM]; carries target_class (IR-4). Deleted knowledge is never rehydratable — a dark record is terminal with no archive state to rehydrate from. |
| 3 | Authorised By | ADR-0137 D-7 act record "who authorised"; ADR-0136 D-2 (rehydrate ≠ governance-free) | StructuredRecord, exactly-one; the governance authorisation under the estate's recorded policy. Rehydration remains governance-authorised. |
| 4 | Rehydrated At | ADR-0137 D-7 act record "when" | TemporalInstant, exactly-one. |
| 5 | Act Outcome | ADR-0137 D-7 (what changes vs doctrinal standing); R-2 binding (ADR-0129) | StructuredRecord, exactly-one; act and outcome bound — participation restored (ADR-0137 D-6 excluded surfaces re-include the artefact), storage tier moved Archive → estate-policy restored tier, lifecycle resumed as the artefact's records record (ADR-0136 D-8), and everything doctrinal unchanged: identity, canonical content, authority, acceptance and classification exactly as recorded. |
| 6 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (3 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Rehydration re-adjudicates nothing — no re-acceptance, no re-derivation of Fact Status, no re-classification of visibility, no re-evaluation of trust or alignment, no widening of visibility | ADR-0137 D-7 never-list; ADR-0136 D-2 rehydration clause |
| 2 | Rehydration ≠ recovery — nothing in recovery performs rehydration implicitly | ADR-0137 D-5, D-7 |
| 3 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Doctrinal standing is a standing invariant, not a recomputed field**:
  the Act Outcome records what changed (participation, tier, resumed
  lifecycle state) and affirms what did not (identity, canonical content,
  authority, acceptance, classification). The distinction between "what
  changes" and "doctrinal standing" is D-7's own wording and is carried
  verbatim in the register notes.
- **Typed targets follow the D-6/D-7 participant set**: the four FA classes
  are the archived-artefact classes D-6 re-includes; governance records
  are never rehydration subjects.

---

# CCR-STAGE-22 — FC-DRIFT-OBSERVATION-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-9** (Engram drift detection — F12-OQ5 resolved
discipline-determined; admissible evidence is recorded understanding
material only; the recorded drift observation; review routing; the drift
never-list; the comparison method deliberately estate policy).

Classification grounding: **retained-operational** — D-9 states the grade
verbatim: a drift observation is "a recorded operational record of what
was compared, what evidence was consumed and what divergence was
observed", retained per estate policy (ADR-0136's retained-operational
class).

## Derived Field Surface (6 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Compared Engram | ADR-0137 D-9 drift observation ("what was compared") | RecordReference, exactly-one; typed [FA-ENGRAM]; carries target_class (IR-4). |
| 3 | Consumed Evidence | ADR-0137 D-9 admissible-evidence discipline; D-8 preserved material | StructuredRecord, exactly-one; recorded understanding material only — derivation instructions, understanding provenance and Understanding Event records. No comparison against unrecorded state; no inference from confidence or usage signals as drift evidence (those are ADR-0136 D-1 lifecycle signals, consumed read-only and distinct). |
| 4 | Observed Divergence | ADR-0137 D-9 ("what divergence was observed"); comparison method estate policy; CAND-0144-NQ1 deferred unowned | StructuredRecord, exactly-one; the comparison method — similarity models, metrics and thresholds — is deliberately estate policy; formal drift-comparison standards remain deferred unowned as CAND-0144-NQ1. |
| 5 | Review Routing | ADR-0137 D-9 ("what drift may cause" — routing, never correction) | StructuredRecord, exactly-one; routes recorded — review candidacy under the ADR-0136 lifecycle, Synthesis refresh consideration under the ADR-0115 seam, or mesh re-evaluation only where ADR-0132's ratified triggers apply. Never auto-mutation. |
| 6 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (3 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Drift is detected and recorded, never auto-corrected — the observation routes to review and never mutates the Engram or any record | ADR-0137 D-9 |
| 2 | Drift never changes the Engram's acceptance state, Fact Status, knowledge, visibility classifications or trust/alignment records | ADR-0137 D-9 drift never-list; AB-01, AB-02, AB-03 |
| 3 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **CAND-0144-NQ1 recorded, never silently lapsed**: the corpus fixes the
  admissible evidence, the record, the routing and the prohibitions —
  deliberately not the algorithm. The deferral is named (CAND-0144-NQ1,
  deferred unowned) in the field's value-rule and the class deferral note.
- **Lifecycle signals are not drift evidence**: the derivation keeps
  ADR-0136 D-1's confidence/usage signal families out of Consumed
  Evidence, preserving the plane separation D-9 requires.

---

# CCR-STAGE-23 — FC-RETENTION-ENFORCEMENT-RECORDS

## Owning Record

```text
ADR-0137 — Preservation and Recovery
chorais/docs/adr/ADR-0137-preservation-and-recovery.md
```

Owning determination: **D-10** (retention, disposal and dark-tier
enforcement — the pipeline from recorded policy through operational
schedules, evaluation and policy-authorised disposal; enforcement never
decides, never changes doctrine, fails closed toward preservation; dark
records never aged, pruned or expired by enforcement), executing the
ADR-0136 D-9 resolution of F12-OQ3.

Classification grounding: **retained-operational** — ADR-0136 D-3 closing
rule: enforcement act records are operational records of policy execution,
retained under estate retention policy, never ephemeral. Disposal acts
against governance records persist as governance records of those acts
(ADR-0136 D-4, D-9).

## Derived Field Surface (7 fields)

| # | Field | Source locator | Carriage / notes |
|---|-------|----------------|------------------|
| 1 | Id | IR-1 (ADR-0140) | Identifier. |
| 2 | Enforcement Act | ADR-0137 D-10 enforcement pipeline; R-2 binding (ADR-0129) | StructuredRecord, exactly-one; binds the act with its inputs and outcome — the scheduled evaluation performed, against which record classes and recorded policy. |
| 3 | Policy Basis | ADR-0137 D-10; ADR-0136 D-9 (F12-OQ3 policy-determined) | StructuredRecord, exactly-one; the recorded governance policy executed — a faithful execution of policy, never an amendment of it. Absent policy, ambiguous policy or evaluation failure means retention. Retention durations are recorded estate policy; enforcement executes recorded policy and manufactures none. |
| 4 | Act Outcome | ADR-0137 D-10 enforcement boundaries | ClosedEnumValue, value-carrying; enum [Disposal Executed, Candidate Surfaced, Retained]. Disposal executed only where policy authorises; candidates surfaced for governance disposal — enforcement never performs disposal itself; silence retains. |
| 5 | Evaluated Records | ADR-0137 D-10 | StructuredRecord, zero-or-more; may be empty where the evaluation admitted none. Governance-record disposal appears only as references to executed governance acts — never performed by enforcement. Evaluated-record detail is record material, not typed register references (the evaluated population is estate data, not a register class surface). |
| 6 | Evaluated At | ADR-0137 D-12; ADR-0129 (R-2 binding) | TemporalInstant, exactly-one. |
| 7 | Metadata | ADR-0140 D-2 Metadata rule | Metadata, exactly-one; may be empty; operational and carrying only. |

## Derived Invariant Surface (5 invariants)

| # | Invariant | Source |
|---|-----------|--------|
| 1 | Enforcement fails closed toward preservation — absent policy, ambiguous policy or evaluation failure means retain; silence retains; enforcement never defaults to disposal; enforcement errors are recorded, never silent | ADR-0137 D-10 |
| 2 | Enforcement never decides — machinery stages, evaluates and executes; governance-record disposal decisions are governance acts (ADR-0124; ADR-0136 D-4, D-9); enforcement may surface candidates and never performs disposal itself | ADR-0137 D-10; ADR-0124; ADR-0136 D-4, D-9 |
| 3 | Enforcement never changes doctrine — no enforcement act changes grade, storage tier, lifecycle state, visibility classification, trust record or governance state; retention enforcement is not a lifecycle actor | ADR-0137 D-10 |
| 4 | Dark records are never aged, pruned or expired by enforcement-side rules, and no enforcement schedule may dispose a dark record without the governance act behind it | ADR-0137 D-10 dark-tier operational handling |
| 5 | Single canonical identity — exactly one Id field value | IR-1 |

## Derivation Disclosures

- **Ternary enum derived from ratified postures (disclosed)**: D-10 names
  three postures — disposal executed under policy authority, candidates
  surfaced for governance, and retention on failure/silence — and no
  fourth posture exists in the doctrine. The enum is the postures'
  recorded form, with the boundary reasoning cited in `enum_authority`.
- **Evaluated Records deliberately untyped**: the evaluated population is
  estate data, not a register class surface; typing it against record
  classes would imply an enforcement-side register coupling the doctrine
  does not ratify. The choice is recorded verbatim in the register notes.

---

# Cohort Outcome (D-3 Scope)

```text
CCR-STAGE-17  DERIVED  retained-operational  8 fields   4 invariants
CCR-STAGE-18  DERIVED  retained-operational  5 fields   3 invariants
CCR-STAGE-19  DERIVED  full                  6 fields   3 invariants
CCR-STAGE-20  DERIVED  full                  7 fields   4 invariants
CCR-STAGE-21  DERIVED  full                  6 fields   3 invariants
CCR-STAGE-22  DERIVED  retained-operational  6 fields   3 invariants
CCR-STAGE-23  DERIVED  retained-operational  7 fields   5 invariants
```

All seven classes registered as `field-level-derived`, `generation: deferred`
(standing TA-01 D-7/D-8 exclusions preserved — Recovery, Background
Processing, Lifecycle Automation), `staging_ref` retained,
`field_derivation: complete`.

## Enumerated Sets Introduced (Phase 2)

Only value sets with ratified inline authority were enumerated:

```text
Snapshot Layer          ADR-0137 D-3 six ratified layers (verbatim)
Verification Outcome    ADR-0137 D-4 fail-closed eligibility posture
Recovery Outcome State  ADR-0137 D-5 partial-recovery posture
Enforcement Outcome     ADR-0137 D-10 enforcement boundaries (postures)
```

No illustrative or deferred list was promoted to an enum. The comparison
method (D-9) remains estate policy; CAND-0144-NQ1 remains deferred unowned.

Every field and invariant in this report is present verbatim in the
register at `lattice/contracts/families/fc-lifecycle-preservation.yaml`
and carries its source locator in the register entry itself.

## End Of D-3
