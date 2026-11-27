# RA-ADR:1 Session Log — Registry Adoption ADR Discovery

**Programme:** REGISTRY-ARCHITECTURE  
**Tranche:** RA-ADR:1  
**Executor:** ZED  
**Tech Lead:** Authority  

---

# 1. Opening Record (2026-11-25)

## Opening Basis

RA-ADR:1 was opened under TRANCHE COMMISSION RA-ADR:1
(APPROVED TO COMMENCE; §13 "Architecture Adoption COMMENCED",
commissions D-ADR-1 `adr-catalogue-01.md`), filed verbatim as:

```text
programme-history/AUTHORITY-RA-ADR-1-COMMISSION-01.md
```

Opening followed a direct-commission shape (no separate
opening-interview cycle), consistent with the RA-REL:3,
RA-API:4 and RA-FED:5 precedents.

## Opening Character

RA-ADR:1 is the first tranche of the Architecture Adoption
phase (phase transition recorded by AD-PRR-01-01 §7). Its
predecessor event is not a tranche closure but the
post-programme reconciliation ruling:

```text
AD-PRR-01-01
```

`prior-tranche.md` (this state domain) remains the RA-FED:5
closure snapshot, now supplemented by:

```text
programme-history/AUTHORITY-PRR-01.md            (agenda, verbatim)
PRR-01/prr-01-findings-v1.md                     (executor findings)
PRR-01/prr-01-execution-record.md                (execution trail)
programme-history/AUTHORITY-AD-PRR-01-01.md      (ruling, verbatim)
```

## Entry Preconditions

| # | Precondition | State | Evidence |
|---|---|---|---|
| EP-1 | Predecessor state closed/complete with preserved evidence | MET | Programme POST-PROGRAMME; five tranches CLOSED; PRR-01 executed and ruled (AD-PRR-01-01); no drift — `active-tranche.md` correctly recorded CLOSED at RA-FED:5 closure |
| EP-2 | Charter provenance available | MET | Programme charter in force (`programme-charter.md`); the commission itself supplies the tranche mandate, scope, deliverable and acceptance criteria (governing commission) |
| EP-3 | Authoritative input set current | MET | Adopted doctrine (RA-CORE:1 → RA-FED:5); AD-PRR-01-01 (incl. ARM-01 and CRI-LT-1 Validation Plan); PRR-01 findings; future-concern register (ED-29/ED-30 retired entries; ED-33 registered) |
| EP-4 | Programme in inter-tranche state; no active tranche | MET | `active-tranche.md` recorded CLOSED 2026-11-25 at RA-FED:5 closure; no working-state drift detected at this opening |
| EP-5 | Authority commission issued | MET | TRANCHE COMMISSION RA-ADR:1 — APPROVED TO COMMENCE; §13 COMMENCED |
| EP-6 | Standing pauses compatible with tranche scope | MET | No standing pause names RA-ADR:1; B1–B9 carried in force unlifted — B1 (no-implementation) is directly compatible with the tranche's non-purpose §3 (SHALL NOT create implementations or runtime designs) |

## Standing Pauses Carried Forward

None lifted. B1–B9 carried in force unchanged. B1 is
structurally compatible: RA-ADR:1 produces a catalogue, not
implementations.

## DECOR Anchor

```text
DECOR-REGISTRY-ARCHITECTURE.RA-ADR-1
```

## Transition Confidence

Score: 90 (HIGH). Positive signals: clean working state — no
drift, closed marker accurate (+20); direct-commission precedent
consistent with three prior tranche openings (+10); commission
complete with mandate, scope, deliverable, eight acceptance
criteria (+15); predecessor state fully evidenced through the
closure → PRR → ruling chain (+15); all preconditions MET with
cited evidence (+15); B1 compatibility explicit (+5); phase
transition itself is an adopted authority position (AD-PRR-01-01
§7) rather than an inference (+10). Deduction: the tranche sits
outside the original five-tranche completion model (a new phase
instrument), noted and accepted as an authority extension of the
programme shape (−10). All lawfulness gates pass.

## Working-State Regeneration

```text
active-tranche.md  — regenerated for RA-ADR:1 (ACTIVE)
tranche-map.md     — RA-ADR:1 row added (OPENED); sequencing
                     note appended (Architecture Adoption phase)
```

Both regenerations are additive; the previous CLOSED marker and
RA-FED:5 closure record are preserved in place. No historical
record edited (B9).

## Deliverable Commissioned

```text
D-ADR-1   adr-catalogue-01.md
          ADR Inventory · Scope · Dependencies · Ownership ·
          Sequencing · Readiness
```

Mandatory catalogue domains: Identity, Addressability,
Resolution, Federation, Discovery, Trust, Families, Mesh
Participation. Mandatory inventory review: thirteen proposals
(§9). Readiness classification: READY / PARTIAL / PREMATURE with
traceable-doctrine rule (§10).

---

END OF SECTION 1

---

# 2. Submission Review Record (2026-11-25)

## Deliverable Submitted

```text
D-ADR-1   adr-catalogue-01.md — SUBMITTED
```

The deliverable file retains its SUBMITTED header;
acceptance lives in the authority record (tranche
discipline).

## Review Determination

```text
AD-RA-ADR-1-SUBMISSION-01
```

Filed verbatim as:

```text
programme-history/AUTHORITY-AD-RA-ADR-1-SUBMISSION-01.md
```

## Outcomes Recorded

```text
D-ADR-1                 RECEIVED, ACCEPTED
ADR inventory           ADOPTED (10 ADRs)
Wave sequence           ADOPTED (Waves 1–3)
ADR-RES-02              CONFIRMED IN WAVE 1
                        (catalogue recommendation
                        accepted; §8 finding — ED-33
                        creates a direct dependency
                        between resolution semantics,
                        implementation alignment and
                        federation validation)
ADR-RES-02 ownership    CONFIRMED — the ADR captures,
                        analyses and documents the
                        reconciliation outcome; the
                        outcome itself remains an
                        explicit Authority decision
Ownership structure     ADOPTED (doctrine=Authority;
                        authoring=Architecture
                        Adoption; implementation=
                        future alignment/validation
                        activities)
AC-ADR-1..AC-ADR-8      ALL SATISFIED
RA-ADR:1                SUCCESSFUL
ADR Catalogue           ESTABLISHED
Architecture Adoption   ACTIVE
```

## Next Authority Event

```text
ADR-ID-01 Commission

Wave 1 authoring commences with ADR-ID-01
(Registry Identity Model), unless superseded
by future Authority direction.
```

## Tranche State

Submission review complete; no closure
determination has been issued for RA-ADR:1.
`active-tranche.md` remains ACTIVE pending the
Authority's closure direction or next commission.

---

END OF SECTION 2

---

# 3. Closure Record (2026-11-25)

## Closure Determination

```text
AD-RA-ADR-1-CLOSURE-01
```

Filed verbatim as:

```text
programme-history/AUTHORITY-AD-RA-ADR-1-CLOSURE-01.md
```

## Dispositions

```text
D-ADR-1           ACCEPTED (final disposition)
ARM-01            ADOPTED
Wave 1/2/3        ADOPTED
ADR-RES-02        Wave 1 CONFIRMED (as previously
                  determined)
Architecture      COMPLETE
  Discovery
ADR Discovery     COMPLETE
RA-ADR:1          COMPLETE / CLOSED
ADR Catalogue     ESTABLISHED
Architecture      ACTIVE
  Adoption
ADR Authoring     READY — COMMENCES upon
                  commissioning of the first
                  Wave 1 ADR
```

## Successor Activity

On the same date, the Authority issued:

```text
ADR-ID-01-COMMISSION-01
```

(APPROVED TO COMMENCE; filed verbatim as
`programme-history/AUTHORITY-ADR-ID-01-COMMISSION-01.md`)
authorising the Discover → Analyse → Draft sequence
for ADR-ID-01 Registry Identity Model.

Working-state markers updated at closure:

```text
tranche-map.md     — RA-ADR:1 row OPENED → CLOSED
active-tranche.md  — regenerated: RA-ADR:1 CLOSED;
                     active item is now the
                     ADR-ID-01 authoring activity
```

---

END OF SECTION 3

---

# 4. ADR-ID-01 Execution Record (2026-11-25)

## Commission Basis

```text
ADR-ID-01-COMMISSION-01
(APPROVED TO COMMENCE; §10 authorises
 Discover → Analyse → Draft for submission)
```

Deliverables commissioned (§9):

```text
D-ID-1   adr-id-01-discovery.md
D-ID-2   adr-id-01-analysis.md
D-ID-3   adr-id-01-draft.md
```

## Discovery Stage Executed

Discovery completed against the settled identity
corpus:

```text
registry-identity-v1.md          (RA-CORE:1)
ADR-0100                         (read in full this
                                  session — root
                                  ratification, ten
                                  categories, amendments
                                  A1–A5)
ADR-0111                         (read in full —
                                  memory-domain identity
                                  carriage; related, no
                                  scope overlap)
ADR-0096, ADR-0002               (locator-verified)
ED-30 residuals                  (KQ-05, RIA-10,
                                  boundary ADRs 0140/
                                  0142/0143/0144/0119/
                                  0126)
Candidate corpus                 (no registry-identity
                                  collision)
Code verification                (SUCCEEDED this
                                  session — prior
                                  census claims
                                  upgraded Assumed →
                                  Known; divergence
                                  discovered)
```

Code verification outcome: identity machinery
confirmed live in `chorais/core_identity.py` and
`chorais/registry/base_registry.py` (canonical
identity computation, identity-contract hash
commitment, loud typed mismatch failure, namespace
impersonation guard, protected-core gazumping
guard, defaults `workspace`/`1.0`). One divergence
recorded: the implementation's canonical identity
string renders `category:name@version` with
namespace carried in the contract payload — against
the doctrinal grammar `namespace/name@version`.
Recorded as a conformance observation, not
dispositioned.

## Deliverables Filed

Filed to the candidate area under CM-1 naming
(candidate number 0151 reserved: highest existing
corpus entry ADR-0144; highest existing candidate
CAND-0150; no collision), following the
CAND-0146 analysis-package precedent:

```text
CAND-0151-registry-identity-model-discovery-package.md   (D-ID-1)
CAND-0151-registry-identity-model-analysis-package.md    (D-ID-2)
CAND-0151-registry-identity-model.md                     (D-ID-3,
                                                          candidate ADR)
```

Each file header records the commission-deliverable
mapping (D-ID-1/D-ID-2/D-ID-3) alongside its CAND
name.

## Pipeline Discipline

```text
adr-discover   invoked (prior session; carried
               forward)
adr-analyse    invoked this session before D-ID-2
adr-draft      invoked this session before D-ID-3
```

## Decision Content (D-ID-3, awaiting Authority)

The candidate adopts eight decisions (D-1..D-8)
across the commission's mandatory questions
IQ-1..IQ-6: identity = declared tuple
{namespace, name, version} rendered
`namespace/name@version` (D-1); ownership by
reference only (D-2, answering KQ-05);
declared-tuple stability principle deciding all
RIA-10 reorganisation classes (D-3); loud typed
failure + mandatory lineage bridge, no proactive
reference-repair obligation — architecturally
impossible under IP-5/IP-6 (D-4, answering
RIA-10); issuance reaffirmed out of scope with an
IP-5/IP-6 constraint on successors (D-5); retirement
is not an identity event (D-6); identity never
crosses federation boundaries; equivalent identity
reading required (D-7); semantic conformance,
never syntactic (D-8).

## Acceptance Criteria Position (self-assessed,
## non-authoritative)

```text
AC-ID-1  identity definition      → D-1
AC-ID-2  stability defined        → D-3
AC-ID-3  reference churn policy   → D-4
AC-ID-4  federation interaction   → D-7
AC-ID-5  cross-language neutrality→ D-8
AC-ID-6  ED-30 residuals          → KQ-05 (D-2/D-3),
         addressed or routed        RIA-10 (D-3/D-4);
                                    contextual resolution
                                    routed to ADR-RES-01
AC-ID-7  RegistryHub conformance  → assessed (D-ID-1 §8;
                                    divergence recorded)
AC-ID-8  no doctrine reopened     → all decisions ratify
                                    or decide open axes;
                                    grammar untouched
```

## Constraints Compliance

Commission §7 respected: no implementation
authorised, no storage layout, no transport
protocol; consistency maintained with
OC-01/OC-01A/OC-01B, CON-2, TR-LAYER-1.
Candidate-area rules respected: CM-1 naming,
CM-5 provenance, no write to `docs/adr/`, no
disposition recorded.

## Tranche State

```text
D-ID-1, D-ID-2, D-ID-3   SUBMITTED
ADR-ID-01                AWAITING SUBMISSION REVIEW
Next authority event     ADR-ID-01 Submission Review
```

No self-acceptance. The candidate remains in
`.fugue/work/adr-candidates/` pending external
disposition.

---

END OF SECTION 4

---

# 5. Submission Review Record — ADR-ID-01 (2026-11-25)

## Review Determination

```text
AD-ADR-ID-01-SUBMISSION-01
```

Filed verbatim as:

```text
programme-history/
  AUTHORITY-AD-ADR-ID-01-SUBMISSION-01.md
```

## Outcomes Recorded

```text
AC-ID-1 .. AC-ID-8      ALL SATISFIED
D-1 .. D-8              ADOPTED
Identity definition     {namespace, name,
                         version}; canonical form
                         namespace/name@version
Stability               declared-tuple principle
                         ADOPTED (KQ-05 resolved
                         at architecture level)
Reference churn         loud typed failure +
                         mandatory lineage bridge;
                         silent repair REJECTED
                         (aligned INV-2, OC-01B,
                         FR-CAN-1)
Federation identity     identity preserved across
                         federation boundaries;
                         equivalent identity
                         reading required
D-ID-1 / D-ID-2 / D-ID-3  RECEIVED
ADR-ID-01               ACCEPTED
Identity Model          ESTABLISHED
ADR STATUS              COMPLETE
```

## Conformance Observation Determination

The Authority determined the recorded
implementation rendering divergence
(`category:name@version` vs doctrinal
`namespace/name@version`) is NOT an identity
divergence — it concerns addressability,
locatability and reference rendering, not
identity semantics; namespace participates in
identity via the identity contract. No identity
contradiction exists.

## Routed Matter

```text
ID-OBS-01  Classified Identity Rendering
Question:  should canonical registry-reference
           rendering be category:namespace/
           name@version while identity remains
           namespace/name@version?
Routed to: ADR-ADDR-01
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0151-registry-identity-model.md
  — promoted from CAND-0151 with rich corpus
    header (Status/Date/Category/Depends On/
    Blocks/Supersedes/Origin/Ratification);
    provenance preserved per DA-5;
    status section updated to Accepted
docs/adr/README.md
  — ADR-0151 index entry added
.fugue/work/adr-candidates/
  CAND-0151-registry-identity-model.md
  — removed (PWA-6: ACCEPTED candidates leave
    the directory); discovery and analysis
    packages retained as referenced source
    material
```

## Next Authority Event

```text
ADR-ADDR-01 Commission
(Wave 1 continues: Addressability; consumes
 ADR-0151 D-1..D-8 and ID-OBS-01)
```

---

END OF SECTION 5

---

# 6. ADR-ADDR-01 Execution Record (2026-11-25)

## Commission Consumed

```text
ADR-ADDR-01-COMMISSION-01
  Status      APPROVED TO COMMENCE
  Governing   How is registry identity made
  question    addressable and discoverable?
  Questions   AQ-1 .. AQ-6
  Addenda     A URI resolution semantics
              B locator failure modes
              C local addressability
              D mesh addressability
              E namespace model
              F sub-lattice addressability
              G addressability layers
              H AC-ADDR-9 .. AC-ADDR-14
  Constraints §8 (SHALL NOT redefine identity /
              define transport / authorise
              implementation; consistency with
              ADR-0151, CON-2, FED-4, TR-LAYER-1)
  Acceptance  AC-ADDR-1 .. AC-ADDR-14
```

Identity doctrine (ADR-0151) treated as fixed
input throughout; never reopened.

## Pipeline Discipline

```text
adr-discover  invoked  → D-ADDR-1
adr-analyse   invoked  → D-ADDR-2
adr-draft     invoked  → D-ADDR-3
```

No capability bypassed discovery or analysis;
no drafting from raw ideas; no writes outside
`.fugue/work/adr-candidates/`.

## Candidate Reservation

```text
CAND-0152 reserved: highest corpus entry
ADR-0151 (promoted); highest candidate
CAND-0151 (consumed by promotion; packages
retained); no collision. Slug:
registry-addressability-model.
```

## Deliverables Filed

```text
CAND-0152-registry-addressability-model-
  discovery-package.md    (D-ADDR-1, SUBMITTED)
  — Locator Evidence Matrix (K-1..K-28 Known,
    U-1..U-13 Unknown, A-1..A-4 Assumed);
    Addressability Doctrine Summary; ED-30
    Residual Review (RIA-01..10, KQ-01..04
    dispositioned); ID-OBS-01 Assessment
    (rendering surfaces R-1..R-10;
    observations O-1..O-8; no disposition
    adopted at discovery)

CAND-0152-registry-addressability-model-
  analysis-package.md     (D-ADDR-2, SUBMITTED)
  — bounded problem statement; constraints
    C-1..C-12; options O-1..O-4 with O-4
    Authority-Anchored Layered Addressability
    RECOMMENDED; Reference Form Analysis
    (ID-OBS-01 recommendation: classified
    form = L2 rendering; canonical
    registry-reference rendering =
    category:namespace/name@version; identity
    unchanged); Locator Model Analysis (URI
    semantics identity-first; namespace
    opaque; delegation = governance act);
    Federated Addressability Analysis (node =
    locational refinement only; sub-lattice =
    fabric-scoped designation; discovery-
    expression boundary = determinism-of-intent
    test; failure model mapped to FR-CAN-1
    FF-1..FF-10 with precedence rule);
    implementation neutrality; risks R-1..R-3

CAND-0152-registry-addressability-model.md
                          (D-ADDR-3, SUBMITTED)
  — candidate ADR, 11-section canonical
    structure + CM-5 provenance block;
    determinations D-A..D-K; ID-OBS-01
    explicit recommended determination (D-B);
    Addenda A–H each addressed (D-A..D-I);
    AC-ADDR-1..14 self-assessment (all MET);
    alternatives O-1/O-2/O-3 rejected with
    reasons; non-reopenable boundary
    statements; deferred items routed
    (scheme vocabularies, version-selection
    → ADR-RES-01, discovery grammar →
    ADR-DISC-01, delegation instruments,
    issuance F10-OQ1/F10-FC8)
```

All determinations are executor
recommendations; disposition authority is
external. ID-OBS-01 carries an explicit
recommended determination without
self-disposition.

## Acceptance Self-Assessment

```text
AC-ADDR-1..AC-ADDR-14  all addressed in the
candidate's self-assessment table (D-ADDR-3,
Consequences section); every criterion maps
to a determination section; no criterion left
unstated.
```

## Tranche State

```text
D-ADDR-1, D-ADDR-2, D-ADDR-3  SUBMITTED
ADR-ADDR-01                   AWAITING
                              SUBMISSION REVIEW
Next authority event          ADR-ADDR-01
                              Submission Review
```

No self-acceptance. The candidate remained in
`.fugue/work/adr-candidates/` pending external
disposition. No writes to `docs/adr/` during
execution.

---

END OF SECTION 6

---

# 7. Submission Review Record — ADR-ADDR-01 (2026-11-25)

## Review Determination

```text
AD-ADR-ADDR-01-SUBMISSION-01
```

Filed verbatim as:

```text
programme-history/
  AUTHORITY-AD-ADR-ADDR-01-SUBMISSION-01.md
```

## Outcomes Recorded

```text
AC-ADDR-1 .. AC-ADDR-14   ALL SATISFIED
O-4 Authority-Anchored    ADOPTED as standing
Layered Addressability    architecture
ID-OBS-01                 RESOLVED — classified
                          form = Reference-Layer
                          Rendering; identity remains
                          namespace/name@version;
                          category = classification/
                          selection/reference context,
                          never in the identity tuple
Canonical forms           identity rendering
                          namespace/name@version;
                          registry-reference rendering
                          category:namespace/name@version;
                          no specific global locator
                          grammar adopted by the act
URI resolution            identity-first model ADOPTED;
                          locator designates, never grants
Namespace model           Namespace = Identity Scope;
                          hierarchy = Key Convention
Failure model             FR-CAN-1 classification ADOPTED;
                          no new classes; typed, fail closed
Federated addressability  Authority Designation = canonical
                          locator anchor; boundary crossing
                          under FED-4; addressing never
                          transfers authority/trust/ownership
Fabric Scope              Clarification ADOPTED —
Clarification             Fabric Scope ≠ Authority
                          Designation; context, never grant
Discovery boundary        Discovery Expression ≠ Locator;
                          determinism of intent test
D-ADDR-1 / D-ADDR-2 /
D-ADDR-3                  RECEIVED
ADR-ADDR-01               ACCEPTED
Addressability Model      ESTABLISHED
ADR STATUS                COMPLETE
```

## Closed Gaps

```text
ED-30 Addressability Residue   CLOSED
RR-05 Locator Boundary Gap     CLOSED
IA-09 Locator Schema Debt      CLOSED
ID-OBS-01                      RESOLVED
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0152-registry-addressability-model.md
  — promoted from CAND-0152 with rich corpus
    header (Status/Date/Category/Depends On/
    Blocks/Supersedes/Origin/Ratification);
    provenance preserved per DA-5;
    status section updated to Accepted;
    Fabric Scope Clarification incorporated
    at determination D-F per determination §14
docs/adr/README.md
  — ADR-0152 index entry added
.fugue/work/adr-candidates/
  CAND-0152-registry-addressability-model.md
  — removed (PWA-6: ACCEPTED candidates leave
    the directory); discovery and analysis
    packages retained as referenced source
    material
```

## Next Authority Event

```text
ADR-RES-01 Commission
(Wave 1 advances to Resolution; consumes
 ADR-0152 locator failure model, boundary
 rule and designation model)
```

---

END OF SECTION 7

---

# 8. ADR-RES-01 Execution Record (2026-11-25)

## Commission Consumed

```text
ADR-RES-01-COMMISSION-01
  Status      APPROVED TO COMMENCE
  Governing   What transforms an identity or
  question    locator into a committed, usable
              resolution result?
  Questions   RQ-1 .. RQ-8
  Explicit    RR-03 / RC-04 / RC-05; version
  review      selection; contextual resolution;
              all routed PRR-01 resolution
              residuals
  Constraints §8 (SHALL NOT redefine identity /
              addressability / discovery;
              SHALL NOT authorise implementation)
  Acceptance  AC-RES-1 .. AC-RES-10
  Deliverables D-RES-1 / D-RES-2 / D-RES-3
```

Identity (ADR-0151), Addressability (ADR-0152)
and Discovery (ADR-0126) treated as fixed inputs
throughout; never reopened. ADR-0152's locator
failure classification preserved untouched.
ADR-RES-02 (AP-M / INV-2 overlay reconciliation,
ED-33) treated as a separate commissioned
activity — no overlay mechanics decided here.

## Pipeline Discipline

```text
adr-discover  invoked  → D-RES-1
adr-analyse   invoked  → D-RES-2
adr-draft     invoked  → D-RES-3
```

No capability bypassed discovery or analysis;
no drafting from raw ideas; no writes outside
`.fugue/work/adr-candidates/`.

## Candidate Reservation

```text
CAND-0153 reserved: highest corpus entry
ADR-0152 (promoted); highest candidate
CAND-0152 (consumed by promotion; packages
retained); no collision. Slug:
registry-resolution-model.
```

## Deliverables Filed

```text
CAND-0153-registry-resolution-model-
  discovery-package.md    (D-RES-1, SUBMITTED)
  — Resolution Doctrine Summary (ADR-0099/
    0104/0126 vocabulary and consumption
    ordering; INV-2/INV-4 adopted chain;
    TR-LAYER-1; ADR-0152 boundary inputs
    B-1..B-4; FR-CAN-1 failure classes;
    ADR-0104-vs-ADR-0099 vocabulary layering
    note recorded unresolved); Resolution
    Evidence Matrix (K-1..K-18 Known with
    locators, U-1..U-7 Unknown, A-1..A-4
    Assumed); RR-03 Review (five regimes
    R1..R5; observations O-1..O-5); RC-04
    Review; RC-05 Review (six silent-
    fallback instances SF-1..SF-6 held
    distinct); contextual-resolution residue
    section; no positions adopted

CAND-0153-registry-resolution-model-
  analysis-package.md     (D-RES-2, SUBMITTED)
  — bounded problem statement; constraints
    C-1..C-15; Resolution Regime Analysis
    (options O-PT/O-SR/O-CR with O-CR
    canonical regime set RG-1..RG-5
    RECOMMENDED; responsibility options
    O-RL RECOMMENDED over O-RD/O-RH/O-RS);
    Version Selection Analysis (valid-
    selection V-1..V-4; latest semantics
    L-1..L-3 superseded by authority-
    anchored preferred-version; polarity
    P-max derived from ADR-0006 major-match
    + CMP-2 gate separation; ambiguity and
    absence regime-governed, fail-closed);
    Silent Fallback Analysis (O-EF
    ELIMINATION RECOMMENDED; per-instance
    dispositions SF-1..SF-6; AF-09 tension
    resolved by layer separation); Failure
    Analysis (FF ownership map FF-2/3/4/9/10
    discovery→trust→downstream; no new
    classes); Resolution Context Analysis
    (O-AC minimal architectural context
    RC-a/RC-b/RC-c RECOMMENDED; federated
    resolution order of operations);
    vocabulary layering (stage-sense applies
    process-sense; neither ADR reopened);
    consolidated recommendation O-RES-1;
    alternatives rejected (nine); benefits
    B-1..B-7; risks R-1..R-7; consequences
    C-16..C-20

CAND-0153-registry-resolution-model.md
                          (D-RES-3, SUBMITTED)
  — candidate ADR, 11-section canonical
    structure + CM-5 provenance block;
    determinations D-1..D-9; RC-04 explicit
    recommended determination (D-3 + D-4);
    RC-05 explicit recommended determination
    (D-7 silent fallback ELIMINATED, honouring
    PRR-01 direction without self-adopting);
    contextual resolution owned (D-5); failure
    ownership map (D-6); federated resolution
    (D-8); explicit non-decisions (D-9 incl.
    ADR-RES-02 boundary); AC-RES-1..10 self-
    assessment (all SATISFIED); alternatives
    rejected distinct from options considered;
    consequences include costs and foreclosures;
    governance-independence note
```

All determinations are executor
recommendations; disposition authority is
external. RC-04 and RC-05 each carry an
explicit recommended determination without
self-disposition.

## Acceptance Self-Assessment

```text
AC-RES-1..AC-RES-10  all addressed in the
candidate's self-assessment table (D-RES-3,
Follow-On Considerations §11.3); every
criterion maps to a determination section;
no criterion left unstated; commission §8
constraint compliance recorded.
```

## Tranche State

```text
D-RES-1, D-RES-2, D-RES-3  SUBMITTED
ADR-RES-01                 AWAITING
                           SUBMISSION REVIEW
Next authority event       ADR-RES-01
                           Submission Review
```

No self-acceptance. The candidate remained in
`.fugue/work/adr-candidates/` pending external
disposition. No writes to `docs/adr/` during
execution.

---

END OF SECTION 8

---

# 9. Submission Review Record — ADR-RES-01 (2026-11-25)

## Review Determination

```text
AD-ADR-RES-01-SUBMISSION-01
```

Filed verbatim as:

```text
programme-history/
  AUTHORITY-AD-ADR-RES-01-SUBMISSION-01.md
```

## Outcomes Recorded

```text
AC-RES-1 .. AC-RES-10   ALL SATISFIED
O-RES-1 Authority         ADOPTED as standing
Consultation Under        architecture
Canonical Regimes
Resolution =              ADOPTED — committed result
Authority Consultation    or typed failure
Resolution Layer          ADOPTED as architectural
                          owner; authority domains,
                          discovery surfaces, registry
                          entrypoints and selection
                          surfaces contribute only
Vocabulary layering       ADOPTED — ADR-0104 stage
                          applies ADR-0099 process;
                          neither ADR reopened
RC-04                     RESOLVED — canonical regime
                          taxonomy RG-1..RG-5; observed
                          variants are projections
RG-2 Clarification        ADOPTED — Recorded Rule ≠
                          Recorded Outcome; the rule is
                          authoritative, the outcome is
                          derived (incorporated at D-3)
Latest semantics          ADOPTED — authority-recorded
                          preference, not consumer
                          observation / availability
                          maximum / ambient convention
Resolution context        ADOPTED — authority designation
                          + regime rule reference +
                          declared policy inputs; rest
                          implementation-class
Failure ownership         ADOPTED — no new classes;
                          ADR-0152 classifications
                          preserved; FR-CAN-1 typed,
                          fail closed
Failure Ownership         ADOPTED — Discovery precedes
Clarification             Resolution precedes Trust
                          precedes Compatibility;
                          earliest-applicable-layer
                          classification; single
                          ownership (incorporated at D-6)
Federated resolution      ADOPTED — Verify Provenance →
                          Authority Trust → Regime
                          Evaluation → Committed Result;
                          scope never widens
RC-05                     RESOLVED — Silent Fallback
                          ELIMINATED; loud, typed,
                          FF-classified, fail closed;
                          availability degradation never
                          re-resolves identity
AF-09 Clarification       ADOPTED — availability condition,
                          not permission to re-resolve
D-RES-1 / D-RES-2 /
D-RES-3                   RECEIVED
ADR-RES-01                ACCEPTED
Resolution Model          ESTABLISHED
ADR STATUS                COMPLETE
```

## Closed Gaps

```text
RR-03 (Resolution Regimes)      CLOSED
RC-04 (Regime Consistency)      RESOLVED
RC-05 (Silent Fallback)         RESOLVED
ED-30 RIA-08/09 Residue         CLOSED
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0153-registry-resolution-model.md
  — promoted from CAND-0153 with rich corpus
    header (Status/Date/Category/Depends On/
    Blocks/Supersedes/Origin/Ratification);
    provenance preserved per DA-5;
    status section updated to Accepted;
    RG-2 Clarification incorporated at
    determination D-3 per determination §11;
    Failure Ownership Precedence incorporated
    at determination D-6 per determination §15
docs/adr/README.md
  — ADR-0153 index entry added
.fugue/work/adr-candidates/
  CAND-0153-registry-resolution-model.md
  — removed (PWA-6: ACCEPTED candidates leave
    the directory); discovery and analysis
    packages retained as referenced source
    material
```

## Next Authority Event

```text
ADR-RES-02 Commission
(AP-M / INV-2 Reconciliation — ED-33;
 reconciles RegistryHub precedence-overlay
 mechanics against the adopted resolution
 model; explicit authority reconciliation
 required, no silent migration per
 AD-PRR-01-01 §8)
```

---

END OF SECTION 9

---

# 10. ADR-RES-02 Execution Record — Resolution Overlay Reconciliation (2026-11-25)

## Commission Consumed

```text
ADR-RES-02-COMMISSION-01
  Resolution Overlay Reconciliation
  — filed verbatim at
    programme-history/AUTHORITY-ADR-RES-02-COMMISSION-01.md
```

Governing question: can AP-M overlay mechanics remain consistent with
Identity, Addressability and Resolution doctrine; if not, what must be
amended, decommissioned or routed. Mandatory questions R2Q-1..R2Q-7;
constraints per commission §8 (no identity/addressability/resolution
redefinition; no implementation authorisation; no silent preservation
of any overlay behaviour). Deliverables D-RES2-1/2/3.

## Evidence Gathering

```text
chorais/execution/registry_precedence_overlay_contract.py
  — full read; six-layer chain (L17–25), precedence rule
    (L47–74), contract validation incl. approver and four-flag
    override requirements (L297–343), typed error taxonomy
    (L149–215)
chorais/execution/hub.py L440–560
  — enforcement hook chain (L446–454); accessor precedence
    gate validates declared policy only, raises PermissionError
    on non-authoritative policy, admissible when absent (G3-R1)
chorais/execution/discovery.py
  — builder layer stamping: static sources →
    runtime_registry_hub, dynamic → loader_discovery /
    plugin_override (L2115–2156); workspace/stdlib pipe
    manifests (L1267–1293); no_override_protected_core on
    pipe chains (L1488–1492); workspace overlay ingestion
    (L2006–2039)
chorais/execution/compat/provider_registry_shim.py L279–411
  — coerce_runtime_registry_hub governed coercion funnel:
    shim lifecycle + loader security gate + arbitration
    blocking on non-DOMINANT
chorais/execution/precedence_engine.py
  — arbitration engine arbitrates evaluator signals, not
    identities (category ranks, result states, escalation)
chorais/execution/canonical_registry_contract.py
  — second (contract-layer) ordering stdlib→plugins→
    workspace→scena, later-overrides-earlier; INV-8
    transitivity invariant
tests/unit/test_registry_precedence_overlay_contract_x64.py
  — full read (supersedes PRR-01 Stream E "bodies unread"
    inference for this test)
docs/adr/ADR-0097-registryhub-architectural-role.md
  — full read; H6 precedence participation; Decision 2
    non-selection posture; Decision 3 authority in
    contracts/evaluators
docs/adr/0024-canonical-overlay-model.md
  — thin Proposed record, consistent with contract code
.fugue/future/future-concern-register.md L884–908 (ED-33)
.fugue/history/REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md
  L402–439 (A-4 conflict), L637–700 (Stream E)
```

## Deliverables Submitted (CAND-0154)

```text
.fugue/work/adr-candidates/
  CAND-0154-resolution-overlay-reconciliation-discovery-package.md
    D-RES2-1 — ED-33 Review; Overlay Evidence Matrix
    (K-1..K-15 / U-1..U-5 / A-1); AP-M Review; INV-2/CMP-2
    interaction surfaces; Overlay Behaviour Inventory
    OB-1..OB-10
  CAND-0154-resolution-overlay-reconciliation-analysis-package.md
    D-RES2-2 — Overlay Role Analysis (Role-G declarative
    source-scope admission governance recommended);
    Consumption-Ordering Analysis (pre-resolution
    infrastructure); AP-M/INV-2/CMP-2 interaction
    determinations; Failure Analysis (no new classes;
    FF mapping; admission-layer classification);
    per-behaviour recommendations; options O-RES2-A..D
    with O-RES2-A recommended
  CAND-0154-resolution-overlay-reconciliation.md
    D-RES2-3 — candidate ADR; determinations D-1..D-10
    recommended (role; ordering; AP-M/INV-2/CMP-2
    coexistence; failure ownership FF map; per-behaviour
    dispositions incl. OB-2 AMEND, OB-4 retain-with-
    amendment, OB-7 retain-as-governed-shim retirement
    routed; ED-33 discharge recommended on adoption;
    migration boundary — no implementation authorised);
    AC-RES2-1..10 self-assessed SATISFIED
```

## Key Analytical Posture (Recommendations Only — Authority Disposes)

```text
The ED-33 conflict dissolves under observation into:
  — overlay = pre-resolution declaration admission
    governance, not a competing resolution model
  — dual orderings inside the overlay estate (OB-2)
  — coercion funnel shim persistence (OB-7)
No overlay behaviour requires retirement. Identity,
Addressability and Resolution doctrine untouched.
```

Open items routed, not resolved: U-3 (scena overlay stamping
site), U-5 (Chord stdlib governed-handoff reading), A-1
(inventory completeness assumption).

## Next Authority Event

```text
ADR-RES-02 Submission Review
(AD-ADR-RES-02-SUBMISSION-01 — Authority disposes
 D-1..D-10; AC-RES2-1..10; ED-33 disposition)
```

---

END OF SECTION 10

---

# 11. Submission Review Record — ADR-RES-02 (2026-11-25)

## Review Determination

```text
AD-ADR-RES-02-SUBMISSION-01
```

Filed verbatim as:

```text
programme-history/
  AUTHORITY-AD-ADR-RES-02-SUBMISSION-01.md
```

## Outcomes Recorded

```text
AC-RES2-1 .. AC-RES2-10  ALL SATISFIED
O-RES2-A Reconciliation  ADOPTED as standing
By Reclassification      architecture
Overlay semantic role    DETERMINED — Declaration
                         Admission Governance; not
                         Resolution, not Selection;
                         governance operating upon
                         declarations before exercise
Declaration Admission    ESTABLISHED as standing
Governance               architectural concern —
                         decoration, admission,
                         validation, arbitration and
                         governed reconciliation of
                         declarations prior to exercise
DAG Clarification        ADOPTED — DAG is not Discovery,
                         Selection, Resolution or
                         Compatibility; SHALL NOT
                         construct candidate sets,
                         select, consult authority,
                         evaluate compatibility or
                         invoke (incorporated at D-1)
Consumption ordering     ADOPTED — pre-resolution
                         infrastructure; construct →
                         ingest → validate → arbitrate →
                         coerce precedes Discovery;
                         no eighth gate
AP-M interaction         ADOPTED — overlay acts only on
                         declarations before exercise
INV-2 interaction        ADOPTED — coexists; conditions,
                         typed, fail closed; no eighth
                         gate
CMP-2 interaction        ADOPTED — consumes compatibility
                         records, follows doctrine;
                         never replaces the CMP-2
                         use-time evaluation
Failure ownership        ADOPTED — no new failure
                         classes; FR-CAN-1 typed,
                         fail closed; earliest-applicable-
                         layer classification under
                         ADR-0153 precedence
OB-1 Six-layer hierarchy          RETAIN
OB-2 Dual precedence orderings    AMEND
OB-3 Overlay conflict detection   RETAIN
OB-4 Governance-gated overrides   RETAIN WITH AMENDMENT
OB-5 Construction-time stamping   RETAIN
OB-6 Ingestion + scoped defaults  RETAIN
OB-7 Coercion funnel              RETAIN AS GOVERNED SHIM;
                                  retirement routed to future
                                  authority work
OB-8 Arbitration participation    RETAIN
OB-9 Accessor policy enforcement  RETAIN
OB-10 Hub non-selection posture   RETAIN
Ordering Clarification   ADOPTED — Semantic Ordering >
                         Representational Ordering;
                         OB-2 objective is Equivalent
                         Admission Outcome consistent
                         with CON-2, not identical
                         enumeration, encoding or
                         syntax (incorporated at D-8)
                         ; one declared semantic mapping
                         between X.6.4 and contract-layer
                         ordering; implementation
                         alignment subject to future
                         authority approval
ED-33                    DISCHARGED — the reconciliation
                         ordered by AD-PRR-01-01 §8 is
                         satisfied by ADR-RES-02 (§17)
Migration boundary       ADOPTED — no implementation
                         change; OB-2 ordering alignment,
                         OB-4 rename, OB-7 retirement and
                         test rework remain future
                         implementation-alignment items
                         requiring separate authority acts
D-RES2-1 / D-RES2-2 /
D-RES2-3                 RECEIVED
ADR-RES-02               ACCEPTED
Declaration Admission
Governance               ESTABLISHED
Wave 1                   COMPLETE — ADR-0151/0152/0153,
                         ADR-RES-02, ED-33, RC-04, RC-05
                         all dispositioned
ADR STATUS               COMPLETE
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0154-resolution-overlay-reconciliation.md
  — promoted from CAND-0154 with rich corpus
    header (Status/Date/Category/Depends On/
    Blocks/Supersedes/Origin/Ratification);
    provenance preserved per DA-5;
    status section updated to Accepted;
    DAG Clarification incorporated at D-1
    per determination §8;
    Ordering Clarification incorporated at
    D-8 per determination §15;
    OB-1..OB-10 recorded as ADOPTED
    dispositions per determination §14;
    ED-33 DISCHARGED at D-9 per §17;
    migration boundary verbatim at D-10 per §18
docs/adr/README.md
  — ADR-0154 index entry added
.fugue/future/future-concern-register.md
  — ED-33 retired: Retirement Note added
    (AD-ADR-RES-02-SUBMISSION-01 §17);
    Current Status rewritten to RETIRED —
    DISCHARGED; Disposition Rationale updated
    to record commission and discharge
.fugue/work/adr-candidates/
  CAND-0154-resolution-overlay-reconciliation.md
  — removed (PWA-6: ACCEPTED candidates leave
    the directory); discovery and analysis
    packages retained as referenced source
    material
```

## Next Authority Event

```text
Wave 2 Commissioning
(ADR-FED-01 Federation · ADR-DISC-01 Discovery ·
 ADR-TRUST-01 Trust & Provenance — per the adopted
 catalogue and ARM-01; commissioning is an
 Authority act)
```

---

END OF SECTION 11

---

# 12. ADR-FED-01 Execution Record — Federation Architecture Model (2026-11-25)

## Commission Consumed

```text
ADR-FED-01-COMMISSION-01
  Federation Architecture Model (Wave 2)
  — filed verbatim at
    programme-history/AUTHORITY-ADR-FED-01-COMMISSION-01.md
```

Governing question: how do independently authoritative domains
interoperate, while preserving Local Authority, Equivalent
Understanding, Authority Trust and Fail-Closed Behaviour. Mandatory
questions FQ-1..FQ-8; explicit review items FED-1, FED-4, DIS-5,
DIS-8, TR-LAYER-1, RG-5, Authority Trust, Equivalent Understanding;
constraints per commission §9 (no identity/addressability/resolution/
DAG redefinition; no implementation authorisation). Deliverables
D-FED-1/2/3.

## Evidence Gathering

```text
RA-FED:5 doctrine (E-4)
  registry-federation-model-v1.md — FED-1 (L404–417;
    L928–936), FED-2 (L622–654; L939–947), FED-3
    (L665–703), FED-4 (L805–825; L961–968), payload
    posture (L717–765), PM-A..D (L443–596), FH-1..4
    (L868–920), Authority Observation (L1082–1110)
  registry-discovery-model-v1.md — DIS-5 (L645–704),
    DIS-6 (L714–770), DIS-7 (L776–815), DIS-8
    (L824–875), routed matters (L1074–1121)
  registry-convergence-model-v1.md — CON-1..CON-7,
    FO-1..FO-4, FF framework incl. FF-8 (L661–855),
    routed matters (L1152–1190)
  registry-trust-model-v1.md — TR-1..TR-5, PR-1..PR-6,
    FF extensions (L697–777), CL-9..CL-11 (L826–883)
Authority instruments (E-5)
  AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md
    §8–§13 (TR-LAYER-1; integrated validation flow;
    RF-1/RF-2 RESOLVED)
  AD-PRR-01-01 (§2 CRI-1 adopted position; §6 Single
    Logical Surface ARCHITECTURALLY ACHIEVABLE /
    CRI-LT-1 scope; §13 payload finding)
Reconciliation corpus (E-3)
  PRR-01 findings — settled inputs, Stream A
    (IA-09 supersessions; RegistryHub verdict
    L377–380), Stream B, Stream G (L751–800),
    Stream F (L725–748), disposition table
  IA-09 — §1.1–§1.4; §1.4 Mesh Authority SUPERSEDED
Wave 1 ADRs (E-2)
  ADR-0152 — locator boundary (L400–415); D-F node
    identity / Fabric Scope Clarification (L432–477);
    namespace model (L479–500)
  ADR-0153 — RG-5 (L387–392); version absence
    (L455–457); D-5 context (L464–498); D-6 failure
    ownership (L500–535); D-8 (L605–625)
Code (E-1 — conformance posture only)
  registry_federation_readiness_contract.py (source /
    trust / conflict taxonomies L19–78; deterministic
    replay flag L87)
  federation_metadata_bridge.py (metadata carriage
    L239+; distributed trust validation L416+)
  mesh_propagation.py (propagation mechanics L19–470)
  discovery.py federated surfaces — grep-level only;
    no line-level federation claims made
Corpus prior art (headers confirmed, no line-level claims)
  docs/adr/ 0048 / 0049 / 0052 / 0008 / 0129 / 0130 /
    0133 / 0134 / 0135 / 0142 / 0143 / 0144
```

## Candidate Reservation

```text
CAND-0155 reserved (highest existing across docs/adr/ —
ADR-0154 — and candidate corpus — CAND-0154 packages —
next free 0155, per candidate-area README CM-1)
```

## Deliverables Submitted (CAND-0155)

```text
.fugue/work/adr-candidates/
  CAND-0155-federation-architecture-model-discovery-package.md
    D-FED-1 — Federation Doctrine Summary (D-14/D-15/
    D-16/D-17 + TR-LAYER-1); Federation Evidence Matrix
    (K-1..K-18 / U-1..U-5 / A-1..A-2); Boundary Review
    (FED-1, FED-4, DIS-5, DIS-8, TR-LAYER-1, RG-5,
    Authority Trust, Equivalent Understanding; open
    surfaces B-1..B-4); Topology Inventory (hub / mesh /
    bridge / proxy / multi-authority evidence posture)
  CAND-0155-federation-architecture-model-analysis-package.md
    D-FED-2 — FQ-1..FQ-8 analyses; failure map (all
    federation failures onto canonical FF-1..FF-10, no
    new classes; boundary-constructs-first FF-8
    precedence clarification); options O-FED-1..4 with
    O-FED-1 recommended
  CAND-0155-federation-architecture-model.md
    D-FED-3 — candidate ADR; determinations D-1..D-10
    recommended (federation definition + not-federation
    list; boundary representation/preservation; visibility
    model with per-relationship policy routed to
    ADR-DISC-01/ADR-FAM-02; participation = visibility +
    provenance carriage + CL-9..11, implying none of
    trust/authority/compatibility per CON-7; RG-5
    complete, no RG-6; CON-2 contract ratified with
    replica equality rejected; FF map + ownership
    precedence clarification; topology classification —
    multi-authority peer ARCHITECTURAL, hub/mesh/bridge/
    proxy implementation-class; TR-LAYER-1 ratified with
    trust detail routed to ADR-TRUST-01; implementation
    boundary — no implementation authorised);
    AC-FED-1..10 self-assessed SATISFIED
```

## Key Analytical Posture (Recommendations Only — Authority Disposes)

```text
The federation question dissolves under analysis into:
  — one adopted definition (FED-4 boundary test decides
    engagement; authority boundaries federate, topology
    and mechanism do not)
  — one topology classification (multi-authority peer is
    the architecture; all other shapes implementation-class)
  — one failure-ownership clarification (boundary-construction
    failures classify FF-8 first)
No new doctrine is required; no failure class is added;
no doctrine is reopened. CRI-1 adopted position restated
at federation scope, never contradicted.
```

Open items routed, not resolved: U-1 (per-relationship
visibility policy → ADR-DISC-01 / ADR-FAM-02), U-3
(provenance carriage format → ADR-TRUST-01), U-2
(empirical federation behaviour → CRI-LT-1), U-4 (proxy
dedicated doctrine — analysis found none architecturally
required), U-5 (Wave 2 companion ADRs not yet commissioned).

## Next Authority Event

```text
ADR-FED-01 Submission Review
(AD-ADR-FED-01-SUBMISSION-01 — Authority disposes
 D-1..D-10; AC-FED-1..10)
```

---

END OF SECTION 12

---

# 13. Submission Review Record — ADR-FED-01 (2026-11-25)

## Review Determination

```text
AD-ADR-FED-01-SUBMISSION-01
  Federation Architecture Model Submission Review
  — EFFECTUAL UPON ISSUE — filed verbatim at
    programme-history/AUTHORITY-AD-ADR-FED-01-SUBMISSION-01.md
```

General finding: ADR-FED-01 successfully ratifies existing
federation doctrine into a single architectural model; no conflict
with Identity, Addressability, Resolution or Declaration Admission
Governance; no implementation authorised. All ten acceptance
criteria AC-FED-1..10 SATISFIED.

## Outcomes Recorded

```text
O-FED-1 Federation Ratification Model   ADOPTED
Federation                              ESTABLISHED (§20)
Federation definition                   ADOPTED (§6) —
  interaction between independent Authority Domains
  across an authority boundary; FED-4 test determines
  engagement; exchanges visibility, discovery
  candidates, provenance, authoritative declared state
  on consultation; never transfers authority,
  ownership or trust
Not-Federation Clarification            ADOPTED (§7;
  incorporated at D-1) — federation determined by
  authority boundary crossing, not topology/transport/
  runtime shape/storage arrangement; aggregators,
  replicas, caches, meshes, bridges, proxies not
  federation merely by existing
Authority boundaries                    ADOPTED (§8) —
  represented by authority designation; preserved by
  designation-not-grant + scope non-widening +
  Authority Trust + fail-closed classification; no
  additional mechanism
Visibility model + restated CRI-1       ADOPTED (§9)
Participation model                     ADOPTED (§10)
Participation Clarification             ADOPTED (§11;
  incorporated at D-4) — Participation ≠ Acceptance ≠
  Trust ≠ Convergence; participation establishes the
  possibility of interaction
RG-5                                    COMPLETE
RG-6                                    REJECTED (§12)
Equivalent-understanding contract       ADOPTED (§13) —
  CON-1/2/3/4/6, CL-9..11, TR-5
Replica Equality                        REJECTED (§13)
Failure semantics                       ADOPTED (§14) — all
  federation failures through FR-CAN-1; no new classes;
  typed, fail closed, conditions-not-records
Boundary-Constructs Clarification       ADOPTED (§15;
  incorporated at D-7) — Boundary Construct Failure
  precedes Boundary Evaluation; FF-8 takes precedence;
  extends ADR-0153 without new class
Topology model                          ADOPTED (§16) —
  multi-authority peer sole architectural topology;
  hub/mesh/bridge/proxy implementation-class
Topology Clarification                  ADOPTED (§17;
  incorporated at D-8) — Authority Topology ≠
  Deployment Shape; classification concerns authority
  relationships only; FED-4 test per interaction
TR-LAYER-1                              ADOPTED at federation
  scope (§18) — Layer B remains local, sovereign,
  independent
Routing                                 CONFIRMED (§21) —
  ADR-DISC-01 visibility policy; ADR-TRUST-01 provenance
  carriage; ADR-FAM-02 family federation; ADR-MESH-01
  mesh participation; CRI-LT-1 empirical validation
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0155-federation-architecture-model.md
  — promoted from CAND-0155; adopted-doctrine voice;
    clarifications incorporated at their determinations:
    Not-Federation Clarification at D-1 (per §7);
    Participation Clarification at D-4 (per §11);
    Boundary-Constructs Clarification at D-7 (per §15);
    Topology Clarification at D-8 (per §17); RG-6 and
    Replica Equality recorded REJECTED; AC-FED-1..10
    recorded SATISFIED per determination §4
docs/adr/README.md
  — ADR-0155 index entry added
.fugue/work/adr-candidates/CAND-0155-federation-
  architecture-model.md
  — removed (PWA-6); discovery and analysis packages
    retained as referenced source material
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-AD-ADR-FED-01-SUBMISSION-01.md
  — determination filed verbatim (single text fence,
    established format)
```

No implementation change, no test change, and no doctrine change
accompanied promotion. No doctrine reopened. No silent migration
authorised.

## Next Authority Event

```text
ADR-DISC-01 Commission
(Wave 2 continues — Discovery adoption ADR; per
 AD-ADR-FED-01-SUBMISSION-01 §22 NEXT AUTHORITY EVENT
 and the adopted catalogue/ARM-01; commissioning is an
 Authority act)
```

---

END OF SECTION 13

---

# 14. ADR-DISC-01 Execution Record — Registry Discovery Model (2026-11-26)

## Commission Consumed

```text
ADR-DISC-01-COMMISSION-01
  Registry Discovery Model (Wave 2)
  — filed verbatim at
    programme-history/AUTHORITY-ADR-DISC-01-COMMISSION-01.md
```

Governing question: how do visible declarations become discoverable
candidates, while preserving Fail-Closed Behaviour, Equivalent
Understanding, Authority Locality and Discovery Independence.
Commission §11 Authority Observation: the central concern is
Candidate Construction, not Authority. Mandatory questions DQ-1..DQ-10
(including the ADR-0155 §21-routed per-relationship visibility
question, to be determined or explicitly routed); explicit review
items ADR-0126, DIS-6, DIS-7, DIS-8, CON-2, Visibility Federates,
Candidate Knowledge Construction, Per-Relationship Visibility;
constraints per commission §9 (no identity/addressability/resolution/
federation redefinition; no implementation authorisation).
Deliverables D-DISC-1/2/3.

## Evidence Gathering

```text
ECOS-F discovery corpus (E-2 — four full reads,
  sub-agent verified with line locators)
  docs/adr/ADR-0126-discovery-model.md — D-1 discovery
    = candidate knowledge construction (L291–376),
    negations (L307–314), pipeline and filters
    (L576–654), visibility consumed never owned
    (L724–799), federated deferral (L1067–1073),
    ACA-10 composition (L1428–1438); requests carry
    Intent (L387); discovery expressions ABSENT
  docs/adr/ADR-0129-distributed-discovery-model.md —
    node-local execution scopes (L335–346), pipeline
    identical at every node (L428–438), one logical
    candidate artefact (L525–560), visibility at every
    node (L586–616), same requester+artefact same
    outcome (L613–616), degradation discipline
    (L801–859)
  docs/adr/ADR-0130-federated-discovery-exchange-model.md
    — exchange construct (L326–339), references with
    governed provenance (L524–544), source-side
    visibility enforcement (L576–608), XB-1/XB-2/XB-4
    (L448–466), participation gates incl. Level 0
    (L476–495), provenance preserved/extended (L644–670),
    failure discipline incl. unavailability ≠ denial and
    complete-per-participant (L777–814), distribution
    within-lattice vs federation cross-lattice (L856–925),
    per-relationship semantics present but unnamed
    (L344–375, L1305–1306), NQ1/NQ2 open paths
    (L1085–1094, L1342–1345)
  docs/adr/ADR-0133-visibility-model.md — visibility
    definition (L409–428), negations incl. Not A Pipeline
    Stage (L430–471), narrowing and union/intersection
    (L644–685), requester-relative at access (L283–288,
    L569–572), fail-closed (L940–943), Unavailable ≠
    Denied (L967–973), unified plane rejected (L367–375,
    L1401–1408), fixed-input list (L78–84), non-goals
    (L1241–1242)
Programme doctrine (E-4)
  RA-FED:5 registry-discovery-model-v1.md — DIS-5
    (L645–704), DIS-6 (L714–770), DIS-7 (L776–815),
    DIS-8 chain (L824–875), routed matters (L1074–1121)
Wave 1/2 ADRs (E-2)
  ADR-0152 — L4 Discovery Expression, ≠ locator
  ADR-0153 — D-9 what-not-decided (L627–640); D-6 failure
    ownership precedence (L500–535)
  ADR-0154 — DAG ≠ Discovery; SHALL NOT construct
    candidate sets (D-1, D-2)
  ADR-0155 — §21 routing (per-relationship visibility,
    discovery policy, discovery surfaces → ADR-DISC-01);
    participation model; Not-Federation Clarification
Authority instruments (E-5)
  AD-ADR-FED-01-SUBMISSION-01 (§§6–11, §21); ADR-DISC-01-
    COMMISSION-01 (filed verbatim)
Reconciliation corpus (E-3)
  PRR-01 findings — Stream G (L751–800; discovery
    federates via DIS-8/INV-4)
Code (E-1 — conformance posture only)
  chorais/execution/candidate_set_contract.py (full read:
    NR-1..NR-8, lifecycle, frozen ordering, verbatim
    carriage, fabricated-marker refusal)
  chorais/execution/collection_semantics.py (notes verbatim
    L112–155: collections ≠ candidate sets, projection
    exposure, empty-set rule)
  chorais/execution/discovery.py (structure: entry-point
    scanning, manifest ingestion, hub construction —
    recorded as DAG territory, naming divergence U-5)
```

## Candidate Reservation

```text
CAND-0156 reserved (highest existing across docs/adr/ —
ADR-0155 — and candidate corpus — CAND-0155 packages,
with CAND-0151–CAND-0155's candidates consumed by
promotion and only their packages retained — next free
0156, per candidate-area README CM-1)
```

## Deliverables Submitted (CAND-0156)

```text
.fugue/work/adr-candidates/
  CAND-0156-registry-discovery-model-discovery-package.md
    D-DISC-1 — Discovery Doctrine Summary (ECOS-F corpus
    ADR-0126/0129/0130/0133 + RA-FED:5 DIS-5..DIS-8 +
    Wave 2 predecessor); Discovery Evidence Matrix
    (K-1..K-16 / U-1..U-5 / A-1..A-2); Visibility Review
    (explicit items + open surfaces V-1..V-3); Discovery
    Surface Inventory (local / distributed / federated /
    aggregated / projected / registry-ingestion naming
    divergence)
  CAND-0156-registry-discovery-model-analysis-package.md
    D-DISC-2 — DQ-1..DQ-10 analyses; acceptance-criteria
    coverage map; options O-DISC-1..4 with O-DISC-1
    recommended; failure map (FF-1/FF-2 via FR-CAN-1, no
    new classes, boundary-gate failures classify at the
    boundary per ADR-0155 with discovery failing closed
    without engaging)
  CAND-0156-registry-discovery-model.md
    D-DISC-3 — candidate ADR; determinations D-1..D-10
    recommended (discovery definition + not-discovery
    list; visible-but-not-discoverable permitted /
    discoverable-but-not-visible prohibited; pipeline +
    candidate discipline; federated discovery = DIS-8 +
    exchange + ADR-0155 boundary rules; discovery-
    expression role with grammar routed; two-stage filter
    model with visibility as consumed substrate and
    participation as boundary gate; failure semantics;
    equivalent-candidate-construction as CON-2 at
    discovery scope; surface classification Local/
    Distributed/Federated architectural, aggregated
    implementation-class, projected not-a-surface, naming
    divergence recorded; per-relationship visibility
    DETERMINED as declared source-side policy with the
    two-plane reconciliation of ADR-0133/ADR-0130 and
    grammar routed); AC-DISC-1..10 self-assessed
    SATISFIED (recommended)
```

## Key Analytical Posture (Recommendations Only — Authority Disposes)

```text
The discovery question dissolves under analysis into:
  — one definition (candidate knowledge construction;
    not DAG, not resolution, not visibility, not
    federation)
  — one boundary semantics (discoverable ⊆ visible ∩
    operation scope; one direction permitted, the other
    fail-closed prohibited)
  — one filter model (two canonical stages; visibility =
    consumed substrate; participation = boundary gate)
  — one surface classification (Local/Distributed/
    Federated architectural; aggregation and projection
    classified; naming divergence recorded, not migrated)
  — one reconciliation (per-relationship visibility
    determined as declared source-side policy; ADR-0133
    evaluation grain and ADR-0130 agreement semantics
    preserved unchanged; grammar routed)
No new doctrine is required; no failure class is added;
no doctrine is reopened. ADR-0130 NQ1/NQ2 untouched.
```

Open items routed, not resolved: U-1 (per-relationship
policy grammar → future authority act), U-2 (discovery
expression grammar → future authority act), U-3 (ranking/
analytics surfaces — outside commission, not re-derived),
U-4 (empirical federated discovery behaviour → CRI-LT-1),
U-5 (registry naming divergence disposition → future
authority matter, no change authorised).

## Next Authority Event

```text
ADR-DISC-01 Submission Review
(AD-ADR-DISC-01-SUBMISSION-01 — Authority disposes
 D-1..D-10; AC-DISC-1..10)
```

---

END OF SECTION 14

---

# 15. Submission Review Record — ADR-DISC-01 (2026-11-26)

## Review Determination

```text
AD-ADR-DISC-01-SUBMISSION-01
  Registry Discovery Model Submission Review
  — EFFECTUAL UPON ISSUE — filed verbatim at
    programme-history/AUTHORITY-AD-ADR-DISC-01-SUBMISSION-01.md
```

General finding: ADR-DISC-01 successfully ratifies and reconciles the
Registry Discovery corpus into a single registry-scoped model; does
not reopen Identity, Addressability, Resolution, Federation or
Visibility; no implementation authorised; consistent with
ADR-0126/0129/0130/0133, ADR-0151..0155, DIS-5..DIS-8, CON-2 and
FR-CAN-1. All ten acceptance criteria AC-DISC-1..10 SATISFIED.

## Outcomes Recorded

```text
O-DISC-1 Ratification And
Reconciliation ADR                       ADOPTED (§5)
Discovery                                ESTABLISHED (§22)
Discovery definition                     ADOPTED (§6) —
  Discovery = candidate knowledge construction; the
  governed transformation of visible declared state
  into candidate sets of references; produces
  candidate sets, never interpretations, value copies
  or resolution outcomes
Discovery boundary                       ADOPTED (§7) —
  Discovery, Declaration Admission Governance,
  Resolution, Visibility and Federation remain
  distinct; none redefined
Visibility / discoverability             ADOPTED (§8) —
  discoverable ⊆ visible ∩ operation scope;
  visible-but-not-discoverable PERMITTED;
  discoverable-but-not-visible PROHIBITED; all
  surfaces fail-closed
Discovery Boundary
Clarification                            ADOPTED (§9;
  incorporated at D-2) — visibility PRECEDES
  discoverability; necessary but not sufficient; a
  discoverability determination SHALL consume a
  visibility determination; a visibility
  determination SHALL NOT be interpreted as a
  discoverability determination
Candidate construction                   ADOPTED (§10) —
  canonical pipeline ratified at registry scope
  (Governance Filter → Collection Filter → Discovery
  Execution → Candidate Set); governance first and
  fail-closed; collection narrows never widens;
  monotonic narrowing preserved
Federated discovery                      ADOPTED (§11) —
  DIS-8 + ADR-0130 Discovery Exchange + ADR-0155
  Boundary Rules; exchange carries candidate
  references and governed provenance, never
  authority, trust verdicts, interpretations or
  content copies
Discovery expressions                    ADOPTED (§12) —
  candidate-generation constructs owned by the
  discovery layer; distinct from references, locators
  and resolution; no expression grammar adopted
Filter model                             ADOPTED (§13) —
  two canonical filters (Governance, Collection);
  visibility = consumed substrate, not a discovery
  filter; participation = federation boundary gate,
  not a discovery filter; no further filter classes
Failure semantics                        ADOPTED (§14) —
  all discovery failures through FR-CAN-1; no new
  classes; typed, fail closed,
  conditions-not-records; ADR-0153 ownership
  precedence unchanged
Equivalent understanding                 ADOPTED (§15) —
  equivalent declared state + visibility + filters →
  equivalent candidate sets, provenance and failure
  outcomes; provenance preserved and extended, never
  replaced
Discovery surface model                  ADOPTED (§16) —
  surface = governed execution scope; Local /
  Distributed / Federated architectural; Aggregated
  implementation-class; Projected not a surface class
Discovery Surface
Clarification                            ADOPTED (§17;
  incorporated at D-9) — discovery surface =
  execution scope, not storage/deployment/topology/
  ownership scope; equivalent visible state, filters
  and discovery expressions within equivalent
  execution scopes SHALL produce equivalent candidate
  sets per CON-2
Naming divergence                        ADOPTED (§18) —
  registry "discovery" = declaration ingestion,
  recorded as a Conformance Observation only; no
  implementation change authorised
Per-relationship visibility              DETERMINED (§19;
  incorporated at D-10) — participation and
  discoverability MAY vary by relationship when
  declared through source-side governance policy;
  declaration plane owns variation, evaluation plane
  remains requester-relative; neither ADR-0130 nor
  ADR-0133 amended
Grammar routing                          ADOPTED (§20) —
  discovery expression grammar ROUTED; visibility
  policy grammar ROUTED; no grammar adopted
ADR-0155 §21 routing                     DISCHARGED (§23) —
  per-relationship visibility determined; no further
  routing
Routing (remaining)                      CONFIRMED (§23) —
  ADR-TRUST-01 provenance carriage; ADR-FAM-01 family
  governance; ADR-FAM-02 family federation;
  ADR-MESH-01 mesh participation; CRI-LT-1 empirical
  validation
No New Failure Classes                   CONFIRMED (§24)
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0156-registry-discovery-model.md
  — promoted from CAND-0156; adopted-doctrine voice;
    clarifications incorporated at their determinations:
    Discovery Boundary Clarification at D-2 (per §9);
    Discovery Surface Clarification at D-9 (per §17);
    naming divergence recorded at D-9 as Conformance
    Observation (per §18); per-relationship visibility
    DETERMINED at D-10 (per §19); grammar routing
    recorded at D-5/D-10 (per §20); ADR-0155 §21
    discharge recorded; AC-DISC-1..10 recorded SATISFIED
    per determination §4
docs/adr/README.md
  — ADR-0156 index entry added
.fugue/work/adr-candidates/CAND-0156-registry-
  discovery-model.md
  — removed (PWA-6); discovery and analysis packages
    retained as referenced source material
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-AD-ADR-DISC-01-SUBMISSION-01.md
  — determination filed verbatim (single text fence,
    established format)
```

No implementation change, no test change, and no doctrine change
accompanied promotion. No doctrine reopened. No silent migration
authorised.

## Next Authority Event

```text
ADR-TRUST-01 Commission
(Wave 2 continues — Trust & Provenance adoption ADR; per
 AD-ADR-DISC-01-SUBMISSION-01 §24 NEXT AUTHORITY EVENT
 and the adopted catalogue/ARM-01; commissioning is an
 Authority act)
```

---

END OF SECTION 15

---

# 16. ADR-TRUST-01 Execution Record — Trust And Provenance Model (2026-11-26)

## Commission Consumed

```text
ADR-TRUST-01-COMMISSION-01
  Trust And Provenance Model (Wave 2)
  — filed verbatim at
    programme-history/AUTHORITY-ADR-TRUST-01-COMMISSION-01.md
  — verified intact this cycle; not re-filed
```

Governing question: how is trust established, evaluated and preserved
across authority boundaries, while preserving Authority Locality,
Equivalent Understanding, Fail-Closed Behaviour and Trust
Independence. Mandatory questions TQ-1..TQ-10; explicit review items
TR-1..TR-5, TR-LAYER-1, PR-1..PR-6, CL-9..CL-11, FF-9/FF-10,
Authority Trust, Equivalent Trust Evaluation, Provenance Carriage.
Commission §7 carriage boundary: determine What Provenance Must
Travel / May Travel; SHALL NOT determine serialization, wire format,
envelope, transport (NATOS, JSON encodings, protocol bindings,
message containers named and excluded; AC-TRUST-10).

## Evidence Gathering

```text
Trust record read this cycle with locators:
  RA-FED-5/registry-trust-model-v1.md (D-17)
    §1–§4   purpose, settled inputs, problem frame,
            candidate trust models TM-A..TM-D (L1–341)
    §5–§7   TR-1, PR-1..PR-6, TR-2 (L346–535)
    §8–§10  TR-3, TR-4, TR-5 (L537–694)
    §11     FF-3 expanded, FF-9, FF-10 (L697–777)
    §12–§14 cross-language evaluation, CL-9..CL-11,
            interim determinations TR-1..TR-5 SUPPORTED
            (L779–938)
    §15–§17 acceptance mapping, routed matters (L941–1018)
TR-LAYER-1 read this cycle:
  AUTHORITY-RA-FED-5-RF-1-RF-2-RECONCILIATION-01.md
    PART II §5–§13 (L275–633): Layer A/Layer B definitions,
    integrated validation flow, interpretation rule,
    consequences, RF-2 RESOLVED
ADR-0134 key determinations read this cycle (D-2 trust
  taxonomy, D-3 posture records, D-11 provenance and
  trust, D-12 boundary preservation; L412–476, L478–531,
  L975–1027)
Prior-session locators reused: RA-FED-5 federation and
  convergence records; ADR-0152/0153/0155/0156; readiness
  contract and metadata bridge code (E-1 posture)
Key finding: five-vs-six-element divergence between the
  trust record's TR-2 chain and TR-LAYER-1/ADR-0155 Layer A
  inputs (Integrity Context) — carried to analysis as T-2
```

## Candidate Reservation

```text
CAND-0157 reserved (highest existing = ADR-0156 /
CAND-0156 packages; next free 0157 per README CM-1)
```

## Deliverables Submitted

```text
.fugue/work/adr-candidates/
  CAND-0157-registry-trust-and-provenance-model-
    discovery-package.md          (D-TRUST-1)
  CAND-0157-registry-trust-and-provenance-model-
    analysis-package.md           (D-TRUST-2)
  CAND-0157-registry-trust-and-provenance-model.md
                                  (D-TRUST-3)
```

D-TRUST-1: settled inputs (Wave 1/2 doctrine; TR-1..TR-5,
TR-LAYER-1, PR-1..PR-6, CL-9..CL-11, TM-A..TM-D, failure
doctrine); trust doctrine summary (trust record, TR-LAYER-1
reconciliation, ECOS-F trust corpus ADR-0134/0135/0130);
evidence matrix K-1..K-19 / U-1..U-5 / A-1..A-2 with
locators; trust boundary review (T-1..T-5 open surfaces);
provenance inventory (six-element chain per element with
observed carriage posture); sources; no-position closer.

D-TRUST-2: TQ-1..TQ-10 analyses with recommended
determinations D-1..D-11; options O-TRUST-1..4;
AC-TRUST-1..11 coverage map; constraints; recommendation
statement ("No position is adopted. The Authority
disposes.").

D-TRUST-3: candidate ADR in recommendation voice — 13
sections (Title / Status / Context / Problem Statement /
Decision Drivers / Options / Decisions D-1..D-11 /
Consequences / Risks / Alternatives Rejected / Follow-On /
AC self-assessment / Governance Independence Note);
END OF CANDIDATE CAND-0157.

## Key Analytical Posture

```text
O-TRUST-1 (Ratification And Reconciliation) recommended
D-1   Trust = local evaluation posture (Layer A accept /
      Layer B use); NOT visibility, resolution,
      participation, authority, provenance or topology
D-2   Authority Trust = TR-LAYER-1 Layer A gate; no new
      mechanism; bounded by designation-not-grant and scope
      non-widening
D-3   Use Trust = Layer B gate; INV-2-owned; local,
      sovereign, independent
D-4   Canonical provenance chain = SIX elements; the
      trust record's five-element TR-2 enumeration
      reconciled as the claim-explanation projection with
      Integrity Context as requirement-not-mechanism
D-5   Carriage floor: MUST travel (all six elements
      answerable at receiver — TR-5/CL-9 floor; unmet →
      FF-9 fail closed); MAY travel (advisory enrichment,
      preserved/extended never replaced); MUST NOT travel
      as provenance (trust verdicts, authority grants,
      interpretations); F11-OQ2 remains Open, not
      discharged
D-6   Evaluation = local read-only consumption;
      provenance never becomes trust; no registry posture
      record required; ADR-0134 taxonomy consumed by
      reference, NOT adopted at registry scope
D-7   Provenance federates; trust remains local; RG-5
      unchanged
D-8   Failures: FF-8 (malformed construct, precedence),
      FF-9 (unevaluable/unavailable), FF-3 (origin
      unestablishable/contradicting), FF-10 (refusal);
      no new classes; ADR-0153 precedence + ADR-0155
      boundary-constructs clarification
D-9   Equivalent trust EVALUATION = the CON-2 expression;
      equivalent outcomes/use decisions NOT required
D-10  Three architectural surfaces (Authority /
      Provenance / Use Evaluation); Cross-Domain
      Evaluation = Layer A gate at boundaries, not a
      fourth class
D-11  Serialization / envelope / transport explicitly and
      permanently deferred (AC-TRUST-10; commission §7
      exclusions confirmed)
```

No doctrine reopened. No implementation authorised. No silent
migration. Commission constraints honoured throughout.

## Next Authority Event

```text
ADR-TRUST-01 Submission Review
(Authority disposes on D-1..D-11 against
 AC-TRUST-1..11; commissioning/promotion are Authority
 acts per the adopted catalogue/ARM-01)
```

---

END OF SECTION 16

---

# 17. Submission Review Record — ADR-TRUST-01 (2026-11-26)

## Review Determination

```text
AD-ADR-TRUST-01-SUBMISSION-01
  Registry Trust And Provenance Model Submission Review
  — EFFECTUAL UPON ISSUE — filed verbatim at
    programme-history/AUTHORITY-AD-ADR-TRUST-01-SUBMISSION-01.md
```

General finding: ADR-TRUST-01 successfully ratifies the Registry
Trust corpus into a single registry-scoped trust and provenance
model; does not reopen Identity, Addressability, Resolution,
Federation or Discovery; no implementation authorised; consistent
with TR-1..TR-5, PR-1..PR-6, TR-LAYER-1, CL-9..CL-11, FR-CAN-1 and
ADR-0151..0156. All eleven acceptance criteria AC-TRUST-1..11
SATISFIED.

## Outcomes Recorded

```text
O-TRUST-1 Ratification And
Reconciliation ADR                       ADOPTED (§5)
Trust                                    ESTABLISHED (§21)
Provenance Carriage                      DETERMINED (§21)
Trust definition                         ADOPTED (§6) —
  trust = local evaluation posture; Layer A (authority
  claim accepted?) and Layer B (capability exercised?);
  evaluated, never propagated; NOT visibility,
  resolution, participation, authority, provenance or
  topology
Authority Trust                          ADOPTED (§7) —
  Layer A gate per TR-LAYER-1; inputs the six-element
  provenance chain; output Authority Accepted /
  Authority Rejected; no new mechanism
Use Trust                                ADOPTED (§8) —
  Layer B gate per INV-2; local, sovereign, independent;
  federation never evaluates, carries or harmonises Use
  Trust
Provenance model                         ADOPTED (§9) —
  six-element canonical chain PR-1..PR-6
Five/Six Element
Reconciliation                           ADOPTED (§10;
  incorporated at D-4) — TR-2 enumeration retained as
  Claim-Explanation Projection; Integrity Context =
  Requirement, never mechanism; no source record
  amended
Provenance Carriage                      ADOPTED (§11) —
  MUST travel: six-element chain answerable at the
  receiving domain (TR-5/CL-9 floor); floor failure =
  FF-9; MAY travel: advisory enrichment beyond the
  floor; MUST NOT travel as provenance: trust verdicts,
  authority grants, interpretations, acceptance
  decisions; F11-OQ2 remains Open, not discharged
Provenance Sufficiency
Clarification                            ADOPTED (§12;
  incorporated at D-5) — carried provenance ≠ trusted
  provenance; the floor establishes EVALUABILITY, not
  acceptance/authority/trust; a set may satisfy the
  complete floor and still result in Authority
  Rejected; reinforces TR-3
Trust Evaluation                         ADOPTED (§13) —
  local, read-only, evidence-based; provenance is
  evidence, never obedience; no registry-scope posture
  record required; ADR-0134 taxonomy consumed by
  reference, NOT adopted at registry scope
Cross-Domain Trust                       ADOPTED (§14) —
  Provenance Federates; Trust Remains Local; RG-5
  complete and unchanged; accepting a federated claim
  never transfers authority, trust or ownership
Trust Failure Semantics                  ADOPTED (§15) —
  FF-8 (malformed construct, precedence per ADR-0155),
  FF-9 (unevaluable/unavailable provenance), FF-3
  (origin unestablishable/contradicting), FF-10
  (refusal); no new classes; ADR-0153 ownership
  precedence unchanged
Equivalent Trust Evaluation              ADOPTED (§16) —
  the CON-2 expression at trust scope; equivalent trust
  outcomes and use decisions NOT required
Trust Surface Model                      ADOPTED (§17) —
  three architectural surfaces (Authority /
  Provenance / Use Evaluation); Cross-Domain Evaluation
  = Layer A gate at boundaries, not a fourth surface
Evaluation Surface
Clarification                            ADOPTED (§18;
  incorporated at D-10) — evaluation surface =
  evaluation concern, not security product, protocol,
  persistence mechanism or deployment construct; TLS,
  certificates, JWT, OAuth and identity providers
  remain implementation-class
Format Boundary                          ADOPTED (§19) —
  no serialization, envelope or transport selected;
  NATOS envelopes, JSON encodings, protocol bindings,
  message containers and transport bindings explicitly
  deferred to a Future Interchange/Envelope ADR
ADR-0155 provenance-carriage routing     DISCHARGED (§22)
Routing (remaining)                      CONFIRMED (§22) —
  ADR-FAM-01 family governance; ADR-FAM-02 family
  federation; ADR-MESH-01 mesh participation; Future
  Exchange Agreement Act (F11-OQ2 boundary classes);
  Future Interchange/Envelope ADR (serialization,
  envelope, transport selection); CRI-LT-1 empirical
  validation
No New Failure Classes                   CONFIRMED (§23)
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0157-registry-trust-and-provenance-model.md
  — promoted from CAND-0157; adopted-doctrine voice;
    clarifications incorporated at their determinations:
    Five/Six Element Reconciliation at D-4 (per §10);
    Provenance Sufficiency Clarification at D-5 (per
    §12); Evaluation Surface Clarification at D-10 (per
    §18); ADR-0155 provenance-carriage routing discharge
    recorded; AC-TRUST-1..11 recorded SATISFIED per
    determination §4
docs/adr/README.md
  — ADR-0157 index entry added
.fugue/work/adr-candidates/CAND-0157-registry-trust-and-
  provenance-model.md
  — removed (PWA-6); discovery and analysis packages
    retained as referenced source material
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-AD-ADR-TRUST-01-SUBMISSION-01.md
  — determination filed verbatim (single text fence,
    established format)
```

No implementation change, no test change, and no doctrine change
accompanied promotion. No doctrine reopened. No source record
amended by the reconciliation. No silent migration authorised.

## Next Authority Event

```text
ADR-FAM-01 Commission
(Wave 2 continues — family governance adoption ADR; per
 AD-ADR-TRUST-01-SUBMISSION-01 §22 NEXT AUTHORITY EVENT
 and the adopted catalogue/ARM-01; commissioning is an
 Authority act)
```

---

END OF SECTION 17

---

# 18. ADR-FAM-01 Execution Record — Family Governance Model (2026-11-26)

## Commission Consumed

```text
ADR-FAM-01-COMMISSION-01
  Family Governance Model (Wave 2)
  — filed verbatim this cycle at
    programme-history/AUTHORITY-ADR-FAM-01-COMMISSION-01.md
```

Governing question: how are related authority domains governed as a
family, while preserving Authority Locality, Trust Locality, Equivalent
Understanding, Fail-Closed Behaviour and Federation Independence.
Mandatory questions FQ-1..FQ-11; explicit review items Authority
Domains, Federation Boundaries, Authority Trust, Per-Relationship
Visibility, CON-2, Family Membership, Family Governance, Family
Boundaries. Commission §10 membership principles (what membership
means / does not mean, incl. trust/authority/visibility/federation);
§11 boundary principles (family/authority/federation boundary
relations — Required/Optional/Prohibited). Acceptance criteria
AC-FAM-1..12. Commission §9 constraints: no doctrine reopened; no
implementation authorised.

## Evidence Gathering

```text
Family corpus read this cycle with locators:
  adr-catalogue-01 §5 merge table (L172–177) — Family
    Governance → ADR-FAM-01 (FFM-01/02 residuals); Family
    Lifecycle MERGED → ADR-FAM-01; ADR-FAM-02 = FFM-06/07/08
  adr-catalogue-01 §6 ADR-FAM-01 inventory (L705–768) —
    scope under TM-1/FM-7; readiness PARTIAL ("the family
    governance model itself was never designed"); success
    criteria (neither grants ownership nor leaves holding
    boundaries undefined; lifecycle transitions typed and
    fail-closed); Wave 3 label (superseded by commission's
    Wave 2 sequencing — commission authoritative)
  TM-1 / FM-7 definitions located this cycle:
    RA-TAX-2/registry-taxonomy-v1.md DO-1 (L297–313 —
    Domain owns O-1 governance authority singular per
    concern / O-2 delegated definition-authority held
    locally by Families / O-3 Family-set declaration,
    open FC-1..FC-7) and TA-2 (L132–148 — axes do not
    mix; only Families hold; nothing above FM-5 or below
    TY-2)
    RA-REL-3/registry-relationship-model-v1.md §1 (L50–66)
    and registry-advertisement-model-v1.md §1 (L53–69) —
    Family = structural holder, flat, open by declaration
  RA-REL-3 RL-3 (L311–329) — record-plane Family→Family
    edges REJECTED (grouping-layer analogue, FM-5)
  RA-API-4/registry-capability-model-v1.md §1–§2.1 —
    settled inputs; accepted Families (WS-2); Plugins
    REJECTED as a Family
  ED-29 concern document (read in full, prior cycle) +
    future-concern-register ED-29 entry (L780–813) —
    FFM-01/02 residue → this ADR; FFM-03/05 EXPLAINED;
    FFM-06/07/08 → ADR-FAM-02; constraint "no new
    ownership created by registration"
  PRR-01 §2 (settled inputs), §5 A-2/A-3 (CR-01 EXPLAINED
    by FED-1+TM-1+FM-7; FAM family-ownership phrasing
    SUPERSEDED by TM-1/FM-7 split), §9 Stream E friction
    item 2 (family-ownership → domain-ownership
    re-attribution), §15 (NEST W-2 cross-level refs OPEN
    → Families/Relationships ADR)
  ECOS-F RA-03 (L383–399) / RA-09 (L730–746) — ecosystem
    family topology and mesh alignment; ownership phrasing
    pre-supersession, re-attribution is this ADR's object
Key finding: two documented senses of "Family" —
  taxonomy structural holder (FM-7) vs ecosystem
  governance grouping (ED-29/ECOS-F) — carried to
  analysis as the central reconciliation question
```

## Candidate Reservation

```text
CAND-0158 reserved (highest existing = ADR-0157 /
CAND-0157 packages; next free 0158 per README CM-1)
```

## Deliverables Submitted

```text
.fugue/work/adr-candidates/
  CAND-0158-registry-family-governance-model-
    discovery-package.md          (D-FAM-1)
  CAND-0158-registry-family-governance-model-
    analysis-package.md           (D-FAM-2)
  CAND-0158-registry-family-governance-model.md
                                  (D-FAM-3)
```

D-FAM-1: settled inputs (Wave 1/2 doctrine; TM-1/FM-7/TP-1/
FM-5/TY-8/FED-1/FED-4/AD-1/CON-2/TR-LAYER-1/FR-CAN-1);
family doctrine summary (TM-1 DO-1 three-grant reading, FM-7
holding discipline, TA-2 invariants, catalogue supersession
and success criteria, ED-29 residue map, ECOS-F superseded
phrasing, two-senses finding, RL-3 record-plane disposition);
evidence matrix K-1..K-16 / U-1..U-6 / A-1..A-2 with locators;
governance review (existing family-scoped grant = TM-1 O-2
delegation only; Wave 1/2 doctrine environment; governance
gap per catalogue); membership inventory MI-1..MI-6;
observations OD-1..OD-4 (two senses; ownership phrasing;
Wave label divergence; RegistryHub re-attribution); unknowns
U-1..U-10 carried to analysis; no-position closer.

D-FAM-2: FQ-1..FQ-11 analyses in recommendation voice;
options O-FAM-A/B/C, O-MEM-A/B/C, O-BND-A/B/C with O-FAM-C /
O-MEM-C / O-BND-C recommended; relationship disposition table
(steward/peer = restatements; parent/child/affiliate NOT
adopted); minimal governance-plane relationship set; failure
analysis (FF-3/FF-8/FF-9/FF-10 mapping, no new classes,
ADR-0153 precedence + ADR-0155 boundary-constructs
clarification); family-scope CON-2 expression; surface model;
AC-FAM-1..12 coverage map; routing table; recommendation
summary.

D-FAM-3: candidate ADR in recommendation voice — D-1..D-12
determinations mapping AC-FAM-1..12; boundaries; routing
(FFM-06/07/08 and NEST W-2 → ADR-FAM-02; RegistryHub
re-attribution = conformance observation; Wave label
observation); END OF CANDIDATE CAND-0158.

## Key Analytical Posture

```text
O-FAM-C recommended — Family (Governance) = declared
governance grouping holding declared governance structure
D-1    Family (Governance) layered-reconciled with Family
       (Taxonomy) per ADR-0153 §8 precedent; disjoint
       holding scopes; FM-5 preserved; family is not an
       authority domain / federation mechanism / topology /
       resolution construct / trust verdict / visibility
       policy / record holder / owner; FFM-01/02 DISCHARGED
       (no central family-type schema; families declared by
       their governing authority through ADR-0154)
D-2    Membership declared AND governed; established by
       declaration through Declaration Admission Governance;
       removed by typed fail-closed governed declaration;
       never inferred; lifecycle creation/evolution/
       retirement with member-domain disposition (retirement
       never a member lifecycle event); membership does not
       imply trust/authority/visibility/federation/
       acceptance/compatibility
D-3    Family boundary = declared governance holding
       boundary; relations to authority/federation
       boundaries OPTIONAL per interaction; traversal
       confers nothing (REQUIRED conservative direction);
       substitution PROHIBITED; FED-4 alone gates federation
D-4    Steward/peer ARCHITECTURAL as restatements (TM-1
       governing authority; FED-1 Multi-Authority Peer);
       parent/child/affiliate NOT ADOPTED (grouping-layer
       analogue, FM-5 discipline); minimal set: governs /
       holds / participates / peers-with
D-5    Family governance = declaration, membership, rules,
       lifecycle, arbitration within ADR-0154; estate/
       meaning/family-set governance and Layer A/B trust
       remain local; ownership/authority/trust NEVER
       transfer (ADR-0155 §6 triad at family scope)
D-6    Only family authority claim = TM-1 O-2 delegated
       holding/definition authority; membership cannot
       modify authority/trust/resolution/visibility;
       "no new ownership created by registration" honoured
D-7    Membership ≠ Authority Trust (Layer A) ≠ Use Trust
       (Layer B), both directions (ADR-0157 §7/§8)
D-8    Authorities may federate without membership; members
       may refuse federation; membership sits upstream of
       the participation chain and confers none of it
D-9    No new failure classes; FF-8 precedence for malformed
       family constructs (ADR-0155 §15); FF-3/FF-9/FF-10
       mappings; ADR-0153 ownership precedence unchanged
D-10   Family-scope CON-2: equivalent declared structure +
       membership + governance rules → equivalent governance
       outcomes, dispositions and failure classification;
       identical membership/text NOT required
D-11   Architectural surfaces: Membership / Governance /
       Boundary; Delegation restated (TM-1 O-2), mechanics
       implementation-class; relationship vocabulary mostly
       implementation-class
D-12   No doctrine reopened — layered reconciliation only;
       no source record amended
```

No doctrine reopened. No implementation authorised. No silent
migration. Commission constraints honoured throughout.

## Next Authority Event

```text
ADR-FAM-01 Submission Review
(Authority disposes on D-1..D-12 against AC-FAM-1..12;
 commissioning/promotion are Authority acts per the adopted
 catalogue/ARM-01)
```

---

END OF SECTION 18

---

# 19. Submission Review Record — ADR-FAM-01 (2026-11-26)

## Review Determination

```text
AD-ADR-FAM-01-SUBMISSION-01
  Family Governance Model Submission Review
  — EFFECTUAL UPON ISSUE — filed verbatim at
    programme-history/AUTHORITY-AD-ADR-FAM-01-SUBMISSION-01.md
```

General finding: ADR-FAM-01 successfully defines Family Governance
as a distinct architectural concern; does not reopen Identity,
Addressability, Resolution, Federation, Discovery or Trust; no
implementation authorised; consistent with TM-1, FM-7, TP-1, TP-3,
FM-5 and ADR-0151..0157. All twelve acceptance criteria
AC-FAM-1..12 SATISFIED.

## Outcomes Recorded

```text
O-FAM-C Family Governance
Reconciliation Model                    ADOPTED (§5)
Family definition                       ADOPTED (§6) —
  Family (Governance) = Declared Governance Grouping;
  holds Declared Membership, Declared Family Boundary and
  Declared Governance Structure and nothing else; NOT an
  Authority Domain, Federation Mechanism, Resolution
  Construct, Trust Verdict, Visibility Policy or Owner
Family Reconciliation                   ADOPTED (§7) —
  Family (Taxonomy) holds record classes; Family
  (Governance) holds governance structure; holdings
  DISJOINT; neither construct owns anything; no source
  doctrine amended
Family Membership                       ADOPTED (§8) —
  declared, governed, typed, fail-closed; established and
  removed by governed declaration; NEVER inferred from
  references, topology, transport, runtime shape, trust,
  participation or visibility
Membership Independence
Clarification                           ADOPTED (§9;
  incorporated at D-2) — Membership ESTABLISHES STRUCTURE
  ONLY; structural, not evaluative; does not establish
  Authority, Trust, Visibility, Federation, Compatibility
  or Acceptance
Family Boundary Model                   ADOPTED (§10) —
  a Declared Governance Holding Boundary; relations to
  authority and federation boundaries OPTIONAL; traversal
  confers NOTHING
Family Boundary
Clarification                           ADOPTED (§11;
  incorporated at D-3) — Family Boundary = GOVERNANCE
  SCOPE, not authority/trust/resolution/federation scope;
  CROSSING A FAMILY BOUNDARY CHANGES NOTHING until another
  concern explicitly evaluates the declared structure
Family Relationship Model               ADOPTED (§12) —
  Governs / Holds / Participates / Peers-With
  architectural; Parent, Child, Affiliate NOT adopted —
  implementation-class
Family Governance Model                 ADOPTED (§13) —
  comprises Family Declaration, Boundary Declaration,
  Membership Governance, Lifecycle Governance; does NOT
  comprise Authority/Trust/Resolution/Visibility
  Governance
Steward Clarification                   ADOPTED (§14;
  incorporated at D-4) — Steward = GOVERNANCE ROLE, not a
  superior authority; may govern Membership, Lifecycle,
  Declared Structure; may NOT govern Authority Evaluation,
  Trust, Resolution, Visibility
Family Authority Model                  ADOPTED (§15) —
  only family-scoped authority claim = Delegated Definition
  Authority (TM-1); membership cannot modify Authority,
  Trust, Resolution or Visibility; no new authority regime
Membership And Trust                    ADOPTED (§16) —
  Membership ≠ Authority Trust ≠ Use Trust; Trust ≠
  Membership; family governance creates no trust posture
Membership And Federation               ADOPTED (§17) —
  authorities may federate without family membership;
  family members may refuse federation; only FED-4
  determines whether an interaction federates
Family Failure Semantics                ADOPTED (§18) —
  FF-8 (malformed family constructs, precedence per
  ADR-0155 §15), FF-3, FF-9, FF-10; no new classes;
  ADR-0153 ownership precedence unchanged
Equivalent Understanding                ADOPTED (§19) —
  the CON-2 expression at family scope; equivalent trust
  outcomes and use decisions NOT required
Family Surface Model                    ADOPTED (§20) —
  Membership / Governance / Boundary architectural;
  Delegation restated, not new; parent/child/affiliate
  labels, family type schemas, directories, registries,
  hierarchy rendering implementation-class
FFM-01                                  DISCHARGED (§22)
FFM-02                                  DISCHARGED (§22)
Routing (remaining)                     CONFIRMED (§22) —
  FFM-06, FFM-07, FFM-08 and NEST W-2 → ADR-FAM-02
Family Governance                       ESTABLISHED (§23)
Family Membership                       DETERMINED (§23)
Family Boundary Model                   DETERMINED (§23)
ADR-FAM-02 routing                      CONFIRMED (§24) —
  next concern Family Federation (sub-lattice,
  flattening, replication, delegation mechanics,
  cross-level references)
No New Failure Classes                  CONFIRMED (§25)
```

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0158-registry-family-governance-model.md
  — promoted from CAND-0158; adopted-doctrine voice;
    clarifications incorporated at their determinations:
    Membership Independence Clarification at D-2 (per §9);
    Family Boundary Clarification at D-3 (per §11); Steward
    Clarification at D-4 (per §14); FFM-01/02 discharge and
    ADR-FAM-02 routing recorded; AC-FAM-1..12 recorded
    SATISFIED per determination §4
docs/adr/README.md
  — ADR-0158 index entry added
.fugue/work/adr-candidates/CAND-0158-registry-family-
  governance-model.md
  — removed (PWA-6); discovery and analysis packages
    retained as referenced source material
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-AD-ADR-FAM-01-SUBMISSION-01.md
  — determination filed verbatim (single text fence,
    established format)
```

No implementation change, no test change, and no doctrine change
accompanied promotion. No doctrine reopened. No source record
amended by the reconciliation. No silent migration authorised.

Wave label divergence carried forward: the catalogue records
ADR-FAM-01 at Wave 3; the commission and determination sequence it
as Wave 2 — commission authoritative, catalogue unamended.

## Next Authority Event

```text
ADR-FAM-02 Commission
(Wave 2 continues — Family Federation; per
 AD-ADR-FAM-01-SUBMISSION-01 §24 NEXT AUTHORITY EVENT;
 commissioning is an Authority act)
```

---

END OF SECTION 19

---

# 20. Execution Record — ADR-FAM-02 Family Federation Model (2026-11-26)

## Commission Consumed

```text
ADR-FAM-02-COMMISSION-01
  Family Federation Model — Wave 3 — APPROVED TO COMMENCE
  — filed verbatim at
    programme-history/AUTHORITY-ADR-FAM-02-COMMISSION-01.md
    (single text fence, established format)
```

Governing question: how do declared family structures participate
in federated architectures — while preserving authority locality,
trust locality, governance locality, equivalent understanding and
fail-closed behaviour.

Mandatory questions FFQ-1..FFQ-12 consumed. Commission §7 routing
obligations noted: FFM-06, FFM-07, FFM-08 and NEST W-2 shall each
be explicitly DETERMINED or FURTHER ROUTED — no concern may remain
implicitly unresolved. Commission §10 constraints honoured
throughout (no redefinition of Identity, Addressability,
Resolution, Federation, Discovery, Trust or Family Governance; no
implementation authorised; no new authority ownership). Commission
§11 principle engaged: the ADR shall determine whether family
federation establishes any capability or remains structural only —
any authority/trust/ownership conclusion requires explicit
justification. Acceptance criteria AC-FAMFED-1..17 mapped.

## Evidence Gathering

All locators confirmed by direct read:

```text
ED-29 FFM-06/07/08 original language
  .fugue/future/ED-29-registry-family-federation-model.md
    (L349–408)
  register entry .fugue/future/future-concern-register.md
    (L780–813)

Catalogue FAM-02 inventory
  .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
    adr-catalogue-01.md §6 (L772–815) — FFM-07 "superseded in
    principle by FED-2/DIS-5"; FFM-08 "superseded in principle
    by FED-2/CON-2"; permitted local caching of visibility
    versus authoritative state; merge table (L172–177); routing
    table (L1048–1059); dependency table (L945–948, FAM-02 →
    CRI-LT-1 Stage 3/5)

PRR-01 NEST residue
  .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
    prr-01-findings-v1.md §5 A-3 (L385–400) — C-1/C-2/C-3
    EXPLAINED by FED-4/DIS-5; W-2 cross-level references OPEN;
    §12 table (L941)

ADDR-01 Fabric Scope Clarification
  programme-history/AUTHORITY-AD-ADR-ADDR-01-SUBMISSION-01.md
    §14 — sub-lattice is a fabric-scoped designation (locator
    context/scope/operational boundary), never authority;
    authority derives from Authority Domains under FED-1/FED-4,
    not fabric placement, lattice membership or topology.
    Critical binding context for FFQ-2/FFM-06.

FED-1 (L404–450), FED-2 (L622–664), FED-4 (L805–870)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-federation-model-v1.md
DIS-5 (L645–700)
  .fugue/history/REGISTRY-ARCHITECTURE/RA-FED-5/
    registry-discovery-model-v1.md

Early session-log sub-lattice discussion (L515–595)
  ADDR-01 addendum F — node = locational refinement only;
  sub-lattice = fabric-scoped designation
```

## Candidate Reservation

```text
CAND-0159 reserved
  slug: registry-family-federation-model
  next free candidate number after CAND-0158
```

## Deliverables Submitted

```text
.fugue/work/adr-candidates/
  CAND-0159-registry-family-federation-model-discovery-package.md
  — D-FAMFED-1: doctrine summary; evidence matrix K-1..K-30 /
    U-1..U-10 / A-1..A-3; routing review; sub-lattice inventory
    SI-1..SI-7; observations OD-1..OD-5; no-position voice
  CAND-0159-registry-family-federation-model-analysis-package.md
  — D-FAMFED-2: per-FFQ analyses with options; recommendation
    summary D-1..D-14 mapping AC-FAMFED-1..17
  CAND-0159-registry-family-federation-model.md
  — D-FAMFED-3: candidate ADR, recommendation voice, D-1..D-14
    as §3..§16; boundaries (§16); routing (§17); AC map (§18);
    deliverable disposition requested (§19)
```

## Key Analytical Posture

```text
D-1   Family federation = consumption of declared family
      structure as governed declared state in federated
      interactions; ESTABLISHES NO CAPABILITY — structural only
      (commission §11 answered; ADR-0158 Membership Independence
      consistently extended)
D-2   Family forms neither lattice nor sub-lattice in the
      authority sense; ADDR-01 §14 fabric-scope model consumed
      unchanged — FFM-06 DETERMINED/DISCHARGED
D-3   Flattening not an architectural mechanism; rendering-class
      projections only; equivalence binds outcomes not
      representations — FFM-07 DETERMINED/DISCHARGED
D-4   Visibility/candidate knowledge may be held locally under
      constraints (provenance preserved/extended never replaced;
      read-only; never presented as authoritative); authoritative
      state, trust verdicts, authority grants NEVER replicate;
      replication ≠ federation
D-5   Governance-role delegation within declared rules only;
      TM-1 O-2 sole authority delegation, held locally;
      may-never list fixed; cross-family = peer-domain
      governance coordination, not delegation
D-6   Permitted/prohibited cross-level reference model; RL-3
      unchanged at record plane; NEST W-2 DETERMINED/DISCHARGED;
      per-relationship residue consumed by ADR-0156 §19
D-7   Authority domains only participate; family structure
      crosses as declared state; FED-4 unchanged
D-8   Family structure = declared state under per-relationship
      visibility policy; no new filter or surface class
D-9   Family structures are NOT trust subjects; carriage floor
      applies where structure crosses boundaries
D-10  FF-8/FF-3/FF-9/FF-10; no new classes; ADR-0155 §15
      boundary-constructs precedence extends unchanged
D-11  CON-2 outcome-equivalence expression at family-federation
      scope; identical projection/replication posture NOT
      required
D-12  Architectural surfaces = Family Structural Participation +
      Cross-Level Reference Model; sub-lattice addressability-
      class consumed; flattening/replication/delegation
      mechanics implementation-class
D-13  FFM-08 disposition summary: replication (D-4), caching
      (D-4), delegation (D-5), mirroring/exchange
      (implementation-class under D-4) — FFM-08
      DETERMINED/DISCHARGED
D-14  No doctrine reopened — layered; no source record amended
```

All four commission §7 concerns (FFM-06, FFM-07, FFM-08, NEST W-2)
are DETERMINED, not further routed. CRI-LT-1 remains unchanged and
ungated. No implementation change, no test change, and no doctrine
change accompanied the execution. No doctrine reopened. No source
record amended. No silent migration authorised. Submission review,
promotion and any commissioning remain Authority acts.

## Wave Observation

The ADR-FAM-02 commission sequences the ADR at Wave 3, aligned with
the catalogue. AD-ADR-FAM-01-SUBMISSION-01 recorded Wave 2 status
as SUBSTANTIALLY COMPLETE. No divergence to record this cycle.

## Next Authority Event

```text
ADR-FAM-02 Submission Review
(per ADR-FAM-02-COMMISSION-01 §14 NEXT AUTHORITY EVENT;
 review and determination are Authority acts)
```

---

END OF SECTION 20

---

# 21. Submission Review Record — ADR-FAM-02 (2026-11-26)

## Review Determination

```text
AD-ADR-FAM-02-SUBMISSION-01
  Family Federation Model Submission Review
  — EFFECTUAL UPON ISSUE — filed verbatim at
    programme-history/AUTHORITY-AD-ADR-FAM-02-SUBMISSION-01.md
```

General finding: ADR-FAM-02 successfully dispositions all remaining
Family Federation concerns; does not reopen Identity, Addressability,
Resolution, Federation, Discovery, Trust or Family Governance; no
implementation authorised. All seventeen acceptance criteria
AC-FAMFED-1..17 SATISFIED. FFM-06, FFM-07, FFM-08 and NEST W-2 all
DISCHARGED; no routed concern remains implicitly unresolved.

## Outcomes Recorded

```text
O-FAMFED-1 Family Structural Participation Model
  — ADOPTED as standing architecture (§5)
Family Federation definition (§6)
  = consumption of declared family structure as governed
    declared state within federated interactions
  ratified negations: not a federation regime; not a
    federation mechanism; not a participant class
Capability Clarification (§7, incorporated at D-1)
  — Family Federation establishes NO capability;
    structural only; establishes neither authority,
    trust, ownership, visibility, participation nor
    compatibility; declared family structure may be
    consumed by other concerns and grants nothing
Sub-Lattice Determination (§8, D-2)
  — neither lattice nor sub-lattice in the authority
    sense; ADDR-01 Fabric Scope Clarification consumed
    unchanged; FFM-06 DISCHARGED
Flattening Determination (§9, D-3)
  — not an architectural mechanism; rendering-class
    projections; obligations on outcomes, not shape;
    FFM-07 DISCHARGED
Replication Determination (§10, D-4)
  — visibility projections and candidate knowledge may
    be held locally; authoritative declarations,
    authority grants, trust verdicts, acceptance
    decisions may never replicate as authoritative
    state; Replication ≠ Federation; FFM-08 partially
    dispositioned
Delegation Determination (§11, D-5)
  — governance/membership/lifecycle administration may
    be delegated; authority, authority evaluation, use
    evaluation, resolution authority, ownership may
    never be; cross-family delegation does not exist as
    an architectural regime; FFM-08 FULLY DISCHARGED
Cross-Level Reference Model (§12, D-6)
  — permitted: Domain→Family (Governs); Family→Structure
    (Holds); Domain→Family Membership (Participates);
    Peer Domain↔Peer Domain (Peers-With); prohibited:
    family ownership/authority/trust claims;
    family-as-boundary substitution; RL-3 unchanged;
    NEST W-2 DISCHARGED
Federation Participation (§13, D-7)
  — Authority Domains only; family structures cross as
    declared state; only FED-4 determines engagement
Visibility/Discovery (§14, D-8)
  — governed declared state; no new filter, surface or
    visibility regime; ADR-0156 unchanged
Trust/Provenance (§15, D-9)
  — family structures are NOT trust subjects; standard
    provenance under the ADR-0157 carriage model; must
    not travel as trust verdicts or authority grants
Failure Semantics (§16, D-10)
  — FR-CAN-1; FF-8/FF-3/FF-9/FF-10; no new classes;
    ADR-0153 precedence unchanged
Equivalent Understanding (§17, D-11)
  — outcome equivalence; projection shape, replication
    posture, rendering, trust outcomes NOT required
Surface Model (§18, D-12)
  — architectural: Family Structural Participation,
    Cross-Level Reference Model; addressability-class:
    fabric-scope designation; implementation-class:
    flattening, replication/caching/mirroring/exchange/
    delegation mechanics, staleness policies
Routing Disposition (§19)
  — FFM-06/FFM-07/FFM-08/NEST W-2 DISCHARGED;
    per-relationship residue CONSUMED by ADR-0156 §19;
    no additional routing required
```

## Architecture And Programme Position

```text
Family Federation                 ESTABLISHED
Family Structural Participation   DETERMINED
Cross-Level References            DETERMINED
Sub-Lattice Concern               DISCHARGED
Flattening Concern                DISCHARGED
Replication Concern               DISCHARGED
Delegation Concern                DISCHARGED
Family Architecture Corpus        COMPLETE
ADR-FAM-01 / ADR-FAM-02           COMPLETE
```

Registry Architecture now possesses ratified doctrine for Identity,
Addressability, Resolution, Declaration Admission Governance,
Federation, Discovery, Trust, Family Governance and Family
Federation.

## Promotion Act Executed (CM-2, authority
## approval recorded in the determination)

```text
docs/adr/ADR-0159-registry-family-federation-model.md
  — promoted from CAND-0159; adopted-doctrine voice;
    Capability Clarification incorporated at D-1 (per §7);
    FFM-06/07/08 and NEST W-2 dispositions and per-
    relationship residue consumption recorded; AC-FAMFED-
    1..17 recorded SATISFIED per determination §4
docs/adr/README.md
  — ADR-0159 index entry added
.fugue/work/adr-candidates/
  CAND-0159-registry-family-federation-model.md
  — removed (PWA-6); discovery and analysis packages
    retained as referenced source material
.fugue/history/REGISTRY-ARCHITECTURE/programme-history/
  AUTHORITY-AD-ADR-FAM-02-SUBMISSION-01.md
  — determination filed verbatim (single text fence,
    established format)
```

No implementation change, no test change, and no doctrine change
accompanied promotion. No doctrine reopened. No source record
amended by the promotion. No silent migration authorised.

## Next Authority Event

```text
Future Programme Direction Determination
(per AD-ADR-FAM-02-SUBMISSION-01 §23 NEXT AUTHORITY EVENT;
 the Family Architecture corpus is COMPLETE — ADR-FAM-01 and
 ADR-FAM-02 COMPLETE; Wave 3 IN PROGRESS; direction is an
 Authority act)
```

---

## 22. Implementation Assessment Execution Record — IMP-01 (2026-11-26)

**Authority Direction Consumed.** AUTHORITY-PROGRAMME-DIRECTION-01
issued by the Authority and filed verbatim at
`programme-history/AUTHORITY-PROGRAMME-DIRECTION-01.md`: the
architecture corpus ADR-0151..0159 is COMPLETE and FROZEN for
purposes of implementation analysis; the programme transitions from
Architecture Definition to Architecture Realisation with objectives
PO-1..PO-4 (Implementation Alignment, Conformance Assessment,
Architecture Validation, Implementation Migration Planning). The
ratified corpus summary was filed alongside as the doctrine baseline:
`programme-history/REGISTRY-ARCHITECTURE-CORPUS-SUMMARY.md` (ADR-0151..0159
doctrine chain plus corpus principles P-1..P-10).

**Commission Consumed.** AUTHORITY-IMP-01-COMMISSION-01 filed
verbatim at `programme-history/AUTHORITY-IMP-01-COMMISSION-01.md`:
Implementation Assessment of Lattice and Chorais against the frozen
corpus, governing questions IQ-1..IQ-10, deliverables D-IMP-1
(discovery: inventory / architecture mapping / evidence matrix),
D-IMP-2 (analysis: conformance / gap / migration / risk), D-IMP-3
(conformance report: per-concern grades), acceptance criteria
AC-IMP-1..AC-IMP-8 (AC-IMP-8: no architecture redefined), authorised
sequence Discover → Analyse → Assess.

**Evidence Gathering.** Two parallel read-only inventory passes
(static evidence only — no build, no test execution, no runtime
instrumentation, no files modified in either target): (i) Lattice
(/Users/calum.shaw-mackay/dev/lattice — Go 1.26, ~44.6k lines,
migration target under its own corpus ADR-0115..0144, Tranche A
standing pauses excluding Federation/Mesh runtimes); (ii) Chorais
(application code under chorais/chorais/ only — .fugue/ governance
records excluded from assessment scope; archive/retired/ excluded).
Evidence encoded as the D-IMP-1 evidence matrix: Lattice keys L-1..L-30,
Chorais keys C-1..C-27, observations OD-1..OD-7, uncertainties
U-1..U-7, each with file:line locators.

**Candidate Reservation.** CAND-0160, slug
`registry-implementation-assessment`, reserved by the deliverable
file names in `.fugue/work/adr-candidates/` (assessment artefacts,
not ADR candidates; retained in work — not promoted, PWA-6 removal
not applicable).

**Deliverables Submitted.**

```text
D-IMP-1  CAND-0160-registry-implementation-assessment-discovery-package.md
         — implementation inventory (both targets), per-ADR
           architecture mapping, superseded-doctrine remnant register
           (classes a–g), evidence matrix, observations, uncertainties
D-IMP-2  CAND-0160-registry-implementation-assessment-analysis-package.md
         — conformance analysis per IQ-1..IQ-7, divergence register
           (LD-1..LD-7, CD-1..CD-10, XD-1..XD-4), remnant remediation,
           migration scope (M-L1..M-L7 additive-dominant;
           M-C0..M-C7 corrective-dominant), risk register R-1..R-7,
           AC-IMP-1..8 recommendation mapping
D-IMP-3  CAND-0160-registry-implementation-assessment-conformance-report.md
         — per-ADR conformance grades for every doctrine concern,
           corpus-principle postures P-1..P-10 per target, remnant
           register, summary posture table, assessment-validity note
```

**Key Findings (recommended postures; Authority disposes).**

```text
LATTICE — overall posture CLOSE-TO-DOCTRINE (additive migration
  class). Grades: 0151 PARTIAL; 0152 PARTIAL; 0153 PARTIAL
  (registry-mode stub is the insertion point, not a violation);
  0154 PARTIAL (fail-closed posture conformant, canonical pipeline
  unnamed, no coercion stage); 0155 NOT IMPLEMENTED (single local
  domain; inert exchange/bridge/mesh schemas are doctrine-aligned
  conformance assets — OD-4); 0156 IMPLEMENTED (local scope — the
  only full-conformance grade in either target); 0157 PARTIAL
  (trust local/never cached/never granted/BOUNDARY refuses;
  Layer A absent; six-element chain not enumerated); 0158 NOT
  IMPLEMENTED (register families are taxonomy holdings; families
  own nothing conformant by absence); 0159 NOT IMPLEMENTED —
  CONFORMANT BY ABSENCE (no flattening, SupportsReplication:false
  everywhere). One open observation requiring Authority
  determination: FB-TRUST-POSTURE-RECORD persists Trust Level as
  declared state (LD-6) — not self-classified (AC-IMP-8).

CHORAIS — overall posture DIVERGENT-ON-CORE (corrective migration
  class). Grades: 0151 PARTIAL (silent version defaulting to
  "1.0", semver-variant aliasing test-contracted, content-
  addressed contract); 0152 NOT IMPLEMENTED (no locator/
  discovery-expression layer; hard-coded trusted-authority
  allowlist); 0153 PARTIAL local / NON-CONFORMANT distributed
  (resolution-by-copy content-equality); 0154 IMPLEMENTED with
  caveats (ungoverned contexts allowed=True — conditional fail-
  closed; no named pipeline); 0155 NON-CONFORMANT (partitions not
  Authority Domains, portable trust_rank, AVERAGE-rank consensus,
  no FED-4); 0156 NON-CONFORMANT (discovery-as-ingestion — the
  recorded divergence, boundary label "discovery_ingestion");
  0157 NON-CONFORMANT (trust verdicts portable in four carriers,
  trust INSIDE provenance default "AUTHORIZED", four trust
  vocabularies, provenance attacher production-unwired); 0158 NOT
  IMPLEMENTED (naming divergences only); 0159 NOT IMPLEMENTED
  (family) / NON-CONFORMANT (replication — gossip sync, payload
  copy, content-equality, eventual consistency). Structural
  preconditions: two coexisting registry generations, two divergent
  boundary-adapter copies, hub/discovery monoliths (M-C0 gates all
  downstream migration).

CROSS-CUTTING: Lattice is doctrine-closer than Chorais on every
  trust/federation/discovery dimension measured (OD-2); Chorais
  contains all four commission-named remnant classes except family
  ownership (absent carrier) — trust propagation, replication of
  authoritative state, resolution-by-copy, discovery-as-ingestion
  (OD-3); both estates diverge from ADR-0151 identity — the only
  common migration shape (OD-7); Chorais's strongest test coverage
  sits exactly on its most divergent surfaces, a regression net
  that is simultaneously the enforcer of non-conformant behaviour
  (OD-6, risk R-3).
```

**Static-Pass Limitation.** This assessment is a static, read-only
evidence pass; no build or test execution was performed on either
target (U-1). Uncertainties carried to the submission review:
U-1 (static pass only); U-2 (Chorais distributed-substrate
production wiring not fully traced — remnants may be latent rather
than live; resolve before any deep-item commission, risk R-1);
U-3 (provenance attacher production-unwired, retire-vs-wire intent
undeterminable); U-4 ("registry-hub" allowlist token intent
undeterminable); U-5 (hub.py/discovery.py read structurally, not
exhaustively; adapter-copy behavioural delta uncharacterised);
U-6 (Lattice FB "Authority Class" value rule unread — designation
analogue is inference); U-7 (Lattice vocabulary-resolution runtime
extent — strong inference of absence).

**Closing Statement.** No architecture was redefined (AC-IMP-8
satisfied by construction): the corpus ADR-0151..0159 was consumed
as the FROZEN baseline throughout; every finding is phrased as an
implementation-versus-doctrine conformance observation; no doctrine
amendment, no new mechanism, and no implementation change is
authorised or proposed as architecture; no code or test files were
written. The assessment recommends; the Authority disposes. The
authorised sequence Discover → Analyse → Assess is fully executed
as CAND-0160; submission review, migration commissioning and any
realisation-track determination remain Authority acts.

**Next Authority Event:** Implementation Assessment Submission
Review (per AUTHORITY-IMP-01-COMMISSION-01).

---

## 23. Conformance Pathways Execution Record — CON-01 (2026-11-26)

**Authority Acts Consumed.** Two acts issued by the Authority and
filed verbatim in
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`:
(i) `AUTHORITY-AD-IMP-01-SUBMISSION-01.md` — the IMP-01 Submission
Review observation: IMP-01 determines CONFORMANCE POSTURE but does
not determine migration sequence, dependency ordering or execution
strategy; Lattice requires Additive Realisation and Chorais
Corrective Realisation; Conformance Pathways established as a
distinct programme concern. (ii)
`AUTHORITY-CONFORMANCE-01-COMMISSION-01.md` — the Registry
Conformance Pathways commission, APPROVED TO COMMENCE: transform
the frozen corpus and IMP-01 into executable conformance pathways
for Lattice and Chorais; governing questions CPQ-1..CPQ-8;
deliverables D-CON-1 (shared Registry Conformance Model), D-CON-2
(Lattice pathway), D-CON-3 (Chorais pathway); explicit constraint
§5 — neither pathway is an ADR, neither may create, amend or
override doctrine; acceptance criteria AC-CON-1..AC-CON-7; sequence
Discover → Plan → Sequence → Validate. Note: the commission was
consumed as received — the message exhibited a truncated trailing
fragment after §7 (a single stray character); §1–§7 are complete and
no further section was received, so execution proceeded on §1–§7.

**Discover.** Doctrine consumption executed: the frozen corpus
ADR-0151..0159 as baseline (D-IMP-1 §2 restated); the commission's
six named additional doctrine areas mapped to effectual ratified
records in `docs/adr/` — Registry Object Doctrine → ADR-0116
(+ADR-0121/0122/0123), Registry Lifecycle Doctrine → ADR-0136,
Registry Contract Doctrine → ADR-0140, Registry Behaviour Doctrine
→ ADR-0117, Registry Collection Doctrine → ADR-0125, Registry Record
Doctrine → ADR-0140+ADR-0116 — with per-area notes on where each
influences implementation structure; Chorais own-corpus doctrine
(ADR-0002, ADR-0018, ADR-0019, ADR-0047/0048, ADR-0104, ADR-0105)
consumed as the doctrine-of-record for behaviour being reconciled.
Architecture intent recorded per doctrine concern (D-CON-1 §2.4).
No new code evidence gathered — IMP-01's evidence matrix is the
implementation evidence base and is reused by citation.

**Candidate Reservation.** CAND-0161, slug
`registry-conformance-pathways`, reserved by the deliverable file
names in `.fugue/work/adr-candidates/` (planning artefacts,
retained in work).

**Deliverables Submitted.**

```text
D-CON-1  CAND-0161-registry-conformance-pathways-conformance-model.md
         — doctrine consumption (corpus + six estate doctrine
           areas + Chorais own-corpus, with architecture intent);
           corpus dependency graph DC-1..DC-9 with ordering
           constraints OC-1..OC-9; implementation mapping
           (doctrine → constructs → migration items); conformance
           rules CR-1..CR-9; traceability matrix (CPQ-5);
           validation strategy — stage gates G-1..G-5, completion
           criteria V-FIN-1..V-FIN-3, empirical-validation
           recommendation (CRI-LT-1 instrument), validation
           authority = Authority acts
D-CON-2  CAND-0161-registry-conformance-pathways-lattice-pathway.md
         — additive realisation sequence PL-0..PL-7 with per-stage
           justification; dependency ordering (no cycles);
           stable states S0..S6 + completion; per-stage validation
           L-V0..L-V7; runtime-risk classification (only M-L3 is
           runtime+behaviour, only M-L1 is data, contract items
           versioned); risk analysis RL-1..RL-7; PL-5 (seam
           activation) and PL-6 (family constructs) flagged as
           requiring separate commissions
D-CON-3  CAND-0161-registry-conformance-pathways-chorais-pathway.md
         — corrective realisation sequence PC-0..PC-10 with
           per-stage justification and inline semantic migration
           plan; dependency ordering; stable states S-C0..S-C8 +
           completion; per-stage validation C-V0..C-V10; runtime-
           risk classification (PC-8 maximum-exposure if substrate
           LIVE); risk analysis RC-1..RC-8 incl. estate-corpus
           re-alignment exposure (RC-6 — behaviour supersession
           routed to Authority, estate records never amended by
           planning artefacts); verification prerequisites PC-0
           close U-2..U-5 before deep stages; PC-6 is an Authority
           direction gate (replication posture settlement)
```

**Key Sequencing Findings.**

```text
LATTICE (additive): PL-0 determination/verification prerequisites
  (LD-6 determination + U-6 verification) → identity schema (M-L1,
  register-revision landing) → addressability layers (M-L2) →
  named admission pipeline (M-L4, parallel) → Layer A + provenance
  chain (M-L5, parallel after M-L1) → registry-seam
  activation (M-L3, separate commission, only runtime item) →
  family constructs (M-L7, separate commission). Conformance ≠
  total realisation: federation runtime and family federation may
  remain conformant-by-absence (CR-9).

CHORAIS (corrective): PC-0 verification (U-2 latent-vs-live is the
  controlling uncertainty) → structural reconciliation (M-C0 — two
  registry generations, two adapter copies, monolith seams;
  blocks ALL) → identity fail-closed + de-aliasing (M-C1, contract
  act) → discovery-to-admission relabel (M-C5 phase 1, cheapest
  divergence elimination) → addressability + designation (M-C2,
  allowlist retired/declared) → local consultation layer (M-C3
  phase 1, typed failures) → replication posture settlement (PC-6,
  AUTHORITY DIRECTION gate) → trust-locality migration (M-C4,
  TC-1..TC-5 — deepest item, blast radius R-3) → distributed
  reconciliation + discovery phase 2 (M-C6 + M-C3 phase 2 + M-C5
  phase 2, coordinated on the shared substrate) → family
  constructs (M-C7, separate commission).

SHARED: nine ordering constraints OC-1..OC-9 derived from the
  corpus chain; the D-IMP-2 entanglement note (replication posture
  before trust carriage floor) is formalised as OC-7; the D-IMP-2
  sequencing precondition (structural reconciliation first) is
  formalised as OC-8; visibility substrate before discovery
  realisation is formalised as OC-9.
```

**Constraint Discipline.** §5 honoured throughout: D-CON-2 and
D-CON-3 are planning artefacts, not ADRs; no doctrine created,
amended or overridden; CR-3 routes every would-be doctrinal
question to the Authority (LD-6, U-2..U-5, PC-6 direction,
visibility-substrate form, estate-corpus re-alignment); no
implementation authorised — every executable stage requires a
downstream realisation commission.

**Closing Statement.** The authorised sequence Discover → Plan →
Sequence → Validate is executed as CAND-0161: D-CON-1 establishes
the shared model (dependency graph, rules, traceability, validation
strategy); D-CON-2 and D-CON-3 establish the per-estate pathways
with justified sequencing, stable states and risk analysis. No
architecture was modified (AC-CON-7): the corpus remained FROZEN,
all estate doctrine was consumed as effectual input, and all
sequencing is recommendation pending Authority disposition. No code
or test files were written. Submission review of CAND-0161, any
determination on the routed items, and any realisation commission
are Authority acts.

**Next Authority Event:** Registry Conformance Pathways Submission
Review (CAND-0161 deliverables D-CON-1/D-CON-2/D-CON-3 against
AC-CON-1..AC-CON-7).

---

## 24. CON-01 Submission Review Record (2026-11-26)

**Authority Determination Consumed.** One act issued by the
Authority and filed verbatim in
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-CON-01-SUBMISSION-01.md`:
the Registry Conformance Pathways Submission Review
(AD-CON-01-SUBMISSION-01), EFFECTUAL UPON ISSUE. The determination
reviews CON-01 against the commission mandate with the frozen
corpus and IMP-01 as review inputs. Outcomes recorded:

```text
AC-CON-1..AC-CON-7   ALL SATISFIED
CON-01               COMPLETE / ACCEPTED

F-1  D-CON-1 accepted as the primary output of CON-01; the
     dependency graph DC-1..DC-9 and ordering constraints
     OC-1..OC-9 accepted as the governing conformance-planning
     model — Planning Constraints, not doctrine; they do not
     amend ADR-0151..0159
F-2  OC-7 determined VALID: Replication Semantics precede
     Trust-Carriage Finalisation where both concerns share a
     distributed substrate; governs future Chorais planning
     unless superseded by a later Authority act
F-3  OC-8 adopted: Structural Reconciliation precedes Corrective
     Realisation for shared substrates; directly applicable to
     Chorais and underlying all future corrective realisation work

§6   Lattice pathway accepted (Additive Realisation); PL-1/PL-2
     (Identity, Addressability) confirmed as the primary
     conformance spine; PL-5 Registry-Seam Activation remains a
     distinct runtime concern requiring separate commissioning
§7   Chorais pathway accepted (Corrective Realisation); PC-0
     Verification and PC-1 Structural Reconciliation confirmed
     ahead of all semantic migration; PC-6 Replication Posture
     Settlement remains an Authority decision point
§8   Estate-Corpus Alignment accepted (finding RC-6): implementation
     behaviour may become conformant before estate-local doctrine
     is realigned; behaviour supersession does not amend estate
     records; estate-doctrine realignment remains an Authority act
§9-A Promotion Clarification: CAND-0160 and CAND-0161 are NOT ADR
     candidates — they represent assessment, conformance planning,
     implementation design and realisation sequencing derived from
     the ratified corpus, and SHALL NOT be promoted into the
     Architecture Directory as ADR records
§10  LD-6 remains OPEN; disposition deferred to a future targeted
     determination
§11  Completion position: Architecture Definition COMPLETE,
     Implementation Assessment COMPLETE, Conformance Planning
     COMPLETE; programme transitions to Implementation Realisation
     subject to future commissions
§14  All future implementation commissions SHALL trace to D-CON-1
     and the relevant pathway document, commissioned as Realisation
     Activities (not Architecture Activities)
§15  Candidate workstreams identified: REAL-LAT-01 (Identity And
     Addressability Realisation) and REAL-CHO-01 (Structural
     Reconciliation); additional implementation commissions remain
     subject to separate Authority approval
```

**Deliverable Disposition.** D-CON-1 (Registry Conformance Model)
RECEIVED and ACCEPTED; D-CON-2 (Lattice Conformance Pathway) and
D-CON-3 (Chorais Conformance Pathway) RECEIVED — acceptance of the
pathways' postures is recorded, but the determination authorises no
implementation work and no pathway stage is activated.

**Disposition of Artefacts.** Per determination §9-A, no promotion
was executed: CAND-0160 (implementation assessment deliverables)
and CAND-0161 (conformance pathway deliverables) are not ADR
candidates and SHALL NOT be promoted into the Architecture
Directory. Both remain in `.fugue/work/adr-candidates/` as planning
artefacts — retained, not deleted (PWA-6). No doctrine was created,
amended or overridden; the corpus remains FROZEN; no code or test
files were written.

**Closing Statement.** The Registry Conformance Model is established
as the programme's authoritative planning baseline — explicitly NOT
doctrine, NOT architecture, NOT implementation: authoritative
programme planning guidance derived from frozen doctrine plus
accepted assessment findings. LD-6 remains OPEN. The programme now
possesses sufficient planning maturity to commence controlled
realisation activities, subject to future Authority commissions.

**Next Authority Event:** Implementation Realisation Direction
Determination.

---

## 25. Implementation Realisation Direction Record — REAL-LAT-01 / REAL-CHO-01 Commencement (2026-11-26)

**Authority Determination Consumed.** One act issued by the
Authority and filed verbatim in
`.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REAL-00-DIRECTION-01.md`:
the Implementation Realisation Direction Determination
(AD-REAL-00-DIRECTION-01), EFFECTUAL UPON ISSUE. Outcomes recorded:
Parallel Realisation ESTABLISHED — concurrent but independently
governed tracks (Track A Lattice additive, Track B Chorais
corrective), separate risk profiles and critical paths, neither
track blocks the other, progress in one authorises nothing in the
other; the Authority COMMISSIONS REAL-LAT-01 (Identity And
Addressability Realisation) and REAL-CHO-01 (Structural
Reconciliation) to commence implementation realisation activities
within their respective pathways; D-CON-1 confirmed as the
authoritative planning baseline and D-CON-2/D-CON-3 as governing
pathway documents; no commission may amend, create or override
doctrine; any doctrinal ambiguity discovered during realisation
must be routed back to the Authority; next authority events are the
REAL-LAT-01 and REAL-CHO-01 Submission Reviews.

**Track A Commencement — REAL-LAT-01, stage PL-0 (no code).**
Executed via delegated read-only investigation of the Lattice estate
(`/Users/calum.shaw-mackay/dev/lattice`). ADR-0151/0152 consumed as
doctrine reference. V-L1 (verify U-6) verdict:

```text
FB-GOVERNANCE-RECORDS "Authority Class" — CAN SERVE
WITH CONSTRAINTS as the ADR-0152 authority-designation
substrate.

Field: lattice/contracts/families/fb-governance-trust-bridge.yaml
  :77-88; ClosedEnumValue, exactly-one, required, value-carriage;
  full value rule (verbatim): "must be a member of the closed set
  above (E-ENUM-MEMBERSHIP)"; closed six-member set [Acceptance,
  Review, Approval, Escalation, Replay, Evolution] transcribed
  verbatim from ADR-0124 F:7.9 (enum_authority line); INV-3 closes
  the taxonomy against downstream extension.
Enforcement (four layers): layer-1 admission E-ENUM-MEMBERSHIP
  (latticecontracts_gen.go:1624-1650, fail-closed at persist and
  retrieve); determination-pipeline gate (request.go:643-647);
  behaviour-runtime precondition (behaviour.go:291-295);
  registergen regeneration gate (model.go:1-8; generate.go:
  1511-1528).
Identity independence confirmed: identity is (contract class, Id);
  field appears in no storage key, path or index; RecordReference
  is {target_class, identifier} only; L-27 verified verbatim
  (model.go:275-290 — family prefix is namespace, not type name).
No authority-grant semantics: INV-4 records-never-exercises and
  INV-5 provenance-never-authority; zero enforcement consumers;
  trust evaluation consumes FB-TRUST-POSTURE-RECORD Trust Level,
  never Authority Class; doctrine aligned with ADR-0152 D-D
  "designation references authority; it never confers it".

Constraints: C1 semantic-kind mismatch — the enum classifies
  governance acts, not authority domains; designation values
  cannot be minted into this enum (INV-3); the field supplies the
  machinery (closed-vocabulary carriage + validation pattern),
  not the designation values. C2 closure is amendment-gated
  (owning-record route + register revision bump + regeneration),
  never runtime-extendable. C3 the field is not itself the
  designation carrier — it lives on FB-GOVERNANCE-RECORDS; the
  designation construct itself is new additive surface per the
  PL-2 framing ("substrate if verified, otherwise a new designation
  record class via the derivation rule"). C4 the no-grant property
  must be preserved by the new consuming layer and fail-closed —
  not assumed inherited (matters at PL-5 seam activation). C5
  sequencing — designation layer lands in PL-2 after PL-1;
  the symbolic-identifier posture of ADR-0152 R-1 should be
  settled before PL-2 design freezes the substrate mapping.
Residual: (i) the verbatim-transcription claim against ADR-0124
  F:7.9 was not independently diffed (one-line check available);
  (ii) whether PL-2 designation needs act-class vocabulary at all
  vs purely domain-symbolic designations (ADR-0152 R-1) is an open
  PL-2 design question.
```

D-L1 (LD-6 determination: FB-TRUST-POSTURE-RECORD Trust Level as
declared state consumed by local evaluation vs trust-propagation
remnant; M-L6 disposition) was NOT executed — per CR-3 and
AD-CON-01-SUBMISSION-01 §10 it is an Authority act and remains
OPEN. **Routed back to the Authority.** PL-0 exit and PL-1 design
commencement are blocked pending that determination.

**Track B Commencement — REAL-CHO-01, stage PC-0 (read-only; no
code).** Executed via delegated read-only investigation of the
Chorais estate (`chorais/` codebase). CAND-0160 U-item definitions
consumed as assessment input. Verdicts:

```text
V-C1 (U-2 — distributed substrate LATENT vs LIVE):
  LATENT as a registry mechanism. Gossip sync engine
  (execution/distributed_registry_sync_engine.py) has zero
  production importers; distributed registry state machinery
  (execution/registry.py:239-480) has zero production callers and
  is not even exported via the execution lazy map; the distributed
  router is production-reachable only via `governance analyze`
  (cli/chord_runner.py:186-210) and receives an EMPTY SCAFFOLD
  registry_state, never real registry data; ChordExecutor is
  test-only; both real run paths (chord run pipeline, cli run)
  bypass routing entirely; no enablement flag exists. R-1
  resolves to the MEDIUM branch: PC-7/PC-8 are design-time
  re-semantics, not operational migrations (subject to
  re-confirmation at stage exit).
V-C2 (U-5 — boundary-adapter copies): the two copies are the root
  registry_entry_boundary_adapter.py (LIVE, 17+ production
  importers) and execution/registry_entry_boundary_adapter.py
  (ORPHANED, zero importers repo-wide). Behavioural deltas
  enumerated: default metadata fabrication vs none; 9 vs 7
  contract keys (FC-003B configuration keys absent in the
  orphan); governance-contract-absent behaviour (root errors
  governance.contract_missing; orphan silently emits nothing — a
  real acceptance divergence); security-gate permissiveness
  (orphan pre-sets AUTHORIZED and injects accept-all stub
  evaluators); scena category coercion divergence. Interpretation
  (for PC-1): the orphan is the superseded shadow-mode generation
  (its own docstring); a merge decision must reconcile the
  behavioural deltas, not merely delete.
V-C3 (U-4 — "registry-hub" allowlist): full behavioural
  characterisation complete — the token is the hub's
  self-designated signing-authority name, whitelisted in two
  trust-classification allowlists
  (discovery_security_gate.py:214-216; scena/execution_envelope.py
  :1674) and stamped by the hub builder itself
  (execution/discovery.py:2291-2292, 2342-2346), forming a closed
  self-referential trust loop: hub-registered entries are
  structurally guaranteed TRUSTED and downstream scena binding
  accepts them. Match ⇒ TRUSTED/ACCEPT; non-match (non-guest) ⇒
  UNTRUSTED/BLOCK. It gates trust classification and admission,
  not designation. The INTENT of the token is not determinable
  from code (no recorded design history) — per the pathway
  framing this is an Authority recollection item.
  **Routed back to the Authority.** PC-0 exit is blocked pending
  the U-4 intent determination.
V-C4 (U-3 — provenance attacher retire-vs-wire): EVIDENCE
  CORRECTION recorded — the attacher is PART-WIRED, contradicting
  the recorded IMP-01 evidence C-10/CD-9 ("sole importer is its
  own test"): creation/validation/diagnostics ride the production
  stdlib ingestion path (chord/stdlib/loader.py:1617-1650 via
  register_persona / register_cluster / register_expansion;
  bootstrap via chord/bootstrap/
  chord_to_scena.py:87-114); the merge/hash/attach surfaces remain
  dead (_merge_provenance_for_overlay never called;
  compute_provenance_hash and attach_provenance_to_entry have no
  production callers). The retire-vs-wire decision now applies to
  the unwired remainder plus the doctrine conflict of the wired
  part: ProvenanceMetadata.trust_level defaults to "AUTHORIZED"
  (attacher :55, :122) — the trust-inside-provenance divergence
  that M-C4 must remove. Retire = small-to-medium cost (golden
  churn, X72 diagnostic vocabulary loss); wire = large blast
  radius (C-25 four-vocabulary unification, AUTHORIZED-default
  elimination). Framing recorded as the PC-7 TC-5 decision input;
  the retire-vs-wire determination itself is taken at PC-7 under
  the ADR-0157 carriage model.
```

The V-C4 correction narrows recorded divergence CD-9's factual
basis; per AD-CON-01-SUBMISSION-01 §8 the assessment packages are
not amended (B9) — the correction is recorded here and in the
tranche state, and CAND-0160 remains in work unchanged.

**Constraint Discipline.** Realisation honoured §6 of the
determination: D-CON-1/D-CON-2/D-CON-3 consumed as governing
documents; no doctrine created, amended or overridden; both
stage-0 executions were read-only evidence gathering (no code or
test files written in either estate); every item requiring
Authority judgement (D-L1/LD-6, U-4 intent) was routed back
rather than self-classified (CR-3). Parallel-realisation direction
honoured: each track governed separately; neither track's
execution was taken as authorising the other.

**Closing Statement.** Both commissioned tracks have commenced
within their pathways: Track A at PL-0 with V-L1 complete and
D-L1 routed; Track B at PC-0 with V-C1/V-C2/V-C4 complete and the
V-C3 intent item routed. No implementation code was written; no
doctrine was touched. The next executable work (PL-1 identity
schema; PC-1 structural reconciliation) is blocked on the two
routed Authority acts.

**Next Authority Events:** Authority determinations on (i) LD-6
(D-L1) and (ii) the U-4 "registry-hub" allowlist intent (V-C3),
unblocking PL-0 and PC-0 exit respectively; thereafter the
determination-designated events — REAL-LAT-01 Submission Review
and REAL-CHO-01 Submission Review.

---

END OF SECTION 25

---

## §26. REAL-LAT-01 Execution Record — PL-1/PL-2 (2026-11-26)

Consumes:

```text
AD-REAL-01-UNBLOCKING-DETERMINATION-01
AUTHORITY-REAL-LAT-01-COMMISSION-01
```

Execution:

```text
PL-1  Identity Schema        COMPLETE
PL-2  Addressability Layers  COMPLETE
```

Summary. Track A executed additive realisation in
`/Users/calum.shaw-mackay/dev/lattice` (uncommitted
working-tree diff: 509 files changed, +2660/−574).

PL-1. The canonical identity triple
`{namespace, name, version}` is derived through
registergen (`IdentityOf` / `IdentityNamespaceOf` /
`IdentityNameOf`, fail-closed, canonical form
`namespace/name@version`). Identity is derived, not a
storage key — records remain keyed by class + ULID.
Register revision 11 → 12 with full regeneration
(generator change CR-8); revision 11 remains supported
for old-revision conformance exercise.

PL-2. `RecordReference` gains optional `locator`
`{scheme, address}` and `designation`
`{class, symbolic_identifier}` layers — additive,
`omitempty`. `authority-designation` is declared as a
closed set under `contracts/register.yaml`
`enumeration_authority.closed_sets`, seeded with the six
ADR-0124 Authority Class values verbatim and separately
amendment-gated (constraint C2). Designation grants
nothing, enforced by `TestDesignationGrantsNothing`
(constraint C4). Fabric-scope designation is NOT
implemented — deferred addressability-class concern.
Excluded items M-L3 / M-L4 / M-L5 / M-L7 untouched.

Deliverables filed:

```text
.fugue/work/REGISTRY-ARCHITECTURE/REAL-LAT-01/
  D-REAL-LAT-1-implementation-design.md
  D-REAL-LAT-2-implementation-changes.md
  D-REAL-LAT-3-validation-report.md
  D-REAL-LAT-4-conformance-position.md
```

Validation:

```text
go run ./cmd/registergen -verify   PASS
go run ./cmd/behaviourgen -verify  PASS
go test ./...                      457 passed, 0 failed
```

(The full-suite run was executed during implementation;
`TestQueryCorpusProviderConformance` required the
maintenance Postgres — environmental, green on final
run. Deliverable-stage re-verification covered the
generation gates and targeted suites.)

Deviations and corrections recorded:

```text
D-LAT-a  Designation vocabulary seeded with the six
         Authority Class values — substrate reading
         awaiting Authority confirmation at Submission
         Review (conservative alternative: empty
         vocabulary).

D-LAT-b  Generator defect fixed during work: layered
         positive fixtures initially shared a record
         identifier with base positives (collision);
         fixed in the generator.

D-LAT-c  Prescribed ripple: hardcoded revision "11" →
         "12" in internal/query/query_test.go.

D-LAT-d  Correction to the executor's initial record:
         no seed documents retain `revision: 11`.
         Old-revision conformance is exercised by inline
         revision-11 documents in
         internal/semantic/engine_test.go (~L326, ~L353)
         and rev-1 derivation in the identity tests.
         A few discovery fixtures carry stale
         "Register Revision 11 pinned" comments while
         declaring revision 12.

D-LAT-e  Sourcing nuance: the RecordReference layers
         are structural machinery in the registergen
         engine template
         (internal/registergen/generate.go); the
         contracts/families directory has an empty diff.

D-LAT-f  Pre-existing gofmt artifact in a generated
         file left untouched — fixing it would break the
         regeneration gate.
```

No doctrine modified. No implementation authorised
beyond the commission. Awaiting REAL-LAT-01 Submission
Review (Authority act).

---

END OF SECTION 26

---

## §27. REAL-CHO-01 Execution Record — PC-1 (2026-11-26)

Consumes:

```text
AD-REAL-01-UNBLOCKING-DETERMINATION-01
AUTHORITY-REAL-CHO-01-COMMISSION-01
```

Execution:

```text
PC-0  Verification                COMPLETE (Stage-0,
      recorded under AD-REAL-01 §7)
PC-1  Structural Reconciliation   COMPLETE (M-C0)
```

Summary. Track B executed corrective structural
reconciliation in `/Users/calum.shaw-mackay/dev/chorais`
with zero semantic migration. Changes:

```text
1  Dormant-subclass migration — IngressRegistry and
   GovernorRegistry become dormant subclasses of
   BaseCategoryRegistry (category_name "ingress" /
   "governors"); register/get/list/capabilities bodies
   verbatim; four abstract hooks implemented as inert,
   fail-closed overrides; inherited Base accessors
   (get_entry / iter_entries / get_metadata_extensions /
   get_capabilities / attach_diagnostic) neutralised at
   class level to preserve the
   RegistryEntrySynthesisForbiddenError surface.

2  Hub facade — resolve_ingress_backend /
   resolve_governor_backend added to RuntimeRegistryHub
   as pure delegation; four runtime callers carved
   (ingress/routing_runtime.py, ingress/runtime.py,
   governor/runtime.py,
   governor/orchestration_runtime.py) with existing
   exception handling verbatim.

3  Discovery ingestion-boundary seam —
   DiscoveryIngestionBoundary extracted in
   execution/discovery.py; _load_entry_point and
   scan_entry_points delegate; "discovery_ingestion"
   labels and diagnostic dict shapes byte-identical.

4  Orphan deletion —
   execution/registry_entry_boundary_adapter.py deleted
   (573 lines, zero importers verified pre- and
   post-deletion); root-level adapter retained.
```

Deliverables filed:

```text
.fugue/work/REGISTRY-ARCHITECTURE/REAL-CHO-01/
  D-REAL-CHO-1-verification-findings.md
  D-REAL-CHO-2-substrate-reconciliation-plan.md
  D-REAL-CHO-3-reconciled-substrate.md
  D-REAL-CHO-4-validation-report.md
```

Validation (G-4 behaviour-equivalence evidence):

```text
Unit      9028 passed, 12 skipped, 236 subtests  EXACT
Golden    307 passed, 19 deselected (byte-identical,
          none regenerated)                      EXACT
Pipeline  x494 + x490 pair, 10 passed            EXACT
```

Deviations and notes recorded:

```text
D-CHO-a  Duck-typed registry surface: callers prefer
         the hub facade when present, falling back to
         the original category access — required because
         chord/bootstrap/run_chord.py passes
         SimpleNamespace contexts whose governors
         attribute is a plain dict. Both source-pinning
         tests (x473, x454) pass with original literals;
         tests/ has zero diff.

D-CHO-b  Targeted-subset baseline discrepancy: the
         commissioned figure "223 passed" is not
         reproducible; the literal command measures
         1325 passed / 8292 deselected, identical
         pre- and post-edit. Recorded in D-REAL-CHO-1
         §2 for authority adjudication. The zero-change
         gate rests on the four unambiguous suites.

D-CHO-c  Path correction: RuntimeRegistryHub resides
         at chorais/execution/hub.py (not
         execution/registry/hub.py).

D-CHO-d  Orphan dead behaviours recorded, not ported:
         provenance.source_url backfill (orphan L166-168)
         and provenance.contract_violation diagnostics
         (orphan L209-223) — absent from the live root
         adapter.
```

Exit-gate evidence: G-4 satisfied via exact test-count
match and byte-identical goldens; S-C1 satisfied (single
substrate, single boundary adapter, carved seams).
AC-RCHO-1..8: U-2/U-4 closed at Stage-0 (authority
record), U-3 reduced (final disposition PC-7 TC-5),
U-5 resolved at Stage-0; single registry generation and
single boundary adapter established; no semantic
migration performed; PC-0 and PC-1 complete.

No doctrine modified. No semantic reconciliation
performed. PC-2+ remain uncommissioned. Awaiting
REAL-CHO-01 Submission Review (Authority act).

---

END OF SECTION 27

---

## §28. Submission Review Consumption + RVR-REAL-01 Execution (2026-11-26)

Consumes:

```text
AD-REAL-LAT-01-SUBMISSION-01
AD-REAL-CHO-01-SUBMISSION-01
```

### §28.1 Review Dispositions

Both submissions ACCEPTED.

```text
REAL-LAT-01  ACCEPTED
  AC-RLAT-1..6   SATISFIED
  F-LAT-1        Revision-12 realisation (identity triple
                 through existing contract discipline)
  F-LAT-2        Addressability additive; Designation
                 Grants Nothing (ADR-0152)
  F-LAT-3        Designation vocabulary seed ACCEPTED —
                 the six Authority Class values are the
                 initial vocabulary, subject to C1..C5
                 (open item D-LAT-a resolved)

REAL-CHO-01  ACCEPTED
  AC-RCHO-1..8   SATISFIED
  F-CHO-1        Distributed substrate LATENT — future
                 reconciliation is design-time semantic
  F-CHO-4        D-CHO-b baseline discrepancy NOT
                 material — acceptance rests on golden /
                 execution / validation equivalence
                 (open item D-CHO-b resolved)
```

Both determinations establish RVR-REAL-01 (Operational
Realisation Validation) as the closure gate for both
tracks and DIRECT execution of LV-1..LV-6 (Track A) and
CV-1..CV-5 (Track B). Governance note: the RVR-REAL-01
definition document was not included in the issued acts —
only the §7 required-evidence lists. The executor mapped
the evidence items onto the item ranges provisionally
(positional for Track A; grouped for Track B); both
mappings are flagged in the deliverables and await
confirmation at the RVR reviews.

### §28.2 Track A — LV Execution (RVR-REAL-LAT-01)

All six evidence items instantiated at runtime through
real machinery (CLI persist path + a sole additive
harness `tests/operational_validation_test.go` with six
`TestOperationalLV*` tests, all PASS):

```text
LV-1  FA-PERSPECTIVE created — key
      FA-PERSPECTIVE/fa-perspective-001,
      identity FA/PERSPECTIVE@12
LV-2  FA-LENS created — key FA-LENS/fa-lens-001,
      identity FA/LENS@12
LV-3  Locator generated {lattice,
      local://FA-PERSPECTIVE/fa-perspective-001},
      admitted through real contract layer inside a
      live FA-UNDERSTANDING-EVENT reference, survived
      validated persistence unchanged
LV-4  Locator resolved to storage key; Exists +
      Retrieve with revalidation; derived identity
      matched
LV-5  Identity invariance — same document at two store
      roots → identical key + triple; locator+
      designation layers on references → key and triple
      unchanged
LV-6  Addressability round-trip — create both records →
      FA-UNDERSTANDING-EVENT referencing both (locator
      both legs; designation {Acceptance,
      ue-designation-001} on perspective leg) → resolve
      each locator → retrieve → identity matched
      (FA/PERSPECTIVE@12 ✓, FA/LENS@12 ✓)
```

Gates after execution: registergen -verify PASS,
behaviourgen -verify PASS. Sole repo change is the
additive harness. Notes recorded:

```text
N-LAT-1  No ratified locator grammar exists (ADR-0152:
         address is an opaque implementation-layer
         expression); LV-3/LV-4 use an explicit
         deterministic harness rendering round-tripped
         through real contract and store surfaces — not
         a ratified grammar.
N-LAT-2  Storage keying observed is class + object Id
         (records/<class>/<Id>.yaml) — recorded
         verbatim against the working note that said
         class+ULID.
N-LAT-3  FA-LENS leg rides the untyped LensChain field;
         typed RecordReference locator evidence rides
         Perspective Contributors. Both legs resolved.
```

Deliverable: `.fugue/work/REGISTRY-ARCHITECTURE/
RVR-REAL-LAT-01/D-RVR-LAT-1-operational-validation-evidence.md`.

### §28.3 Track B — CV Execution (RVR-REAL-CHO-01)

All eight evidence items demonstrated (no code-tree
modification; evidence via CLI invocations, ephemeral
re-runnable scripts, and read-only tests; 13 passed on
x454+x473 hub-integration tests):

```text
 1  chorais registry inspect — exit 0; rendered 21
    stdlib entries (16 personas, 5 clusters); artifact
    saved
 2  Execution-path verification — all 4 runtime callers
    through hub facade; unknown-name failures surface
    typed errors with dormant-registry errors as
    __cause__
 3  Registry creation — hub.ingress/hub.governors are
    IngressRegistry/GovernorRegistry, both
    BaseCategoryRegistry subclasses; neutralised
    accessors all None
 4  Registry admission — verbatim register methods
    admit backends; Base machinery not invoked;
    conformance guard live
    (GovernorBackendConformanceError)
 5  Registry retrieval — get/list/capabilities correct;
    facade identity holds
    (hub.resolve_*_backend(name) is hub.<cat>.get(name))
 6  Runtime round-trip — register → facade resolve →
    invoke (GovernorDecision(is_allowed=True)) →
    failure paths raise typed errors; duck-typed
    fallback also resolves
 7  Inspector consumes reconciled substrate —
    instrumented in-process replay of the exact CLI
    load path: 1 hub via RuntimeRegistryHubBuilder,
    get_registry ×18 across 9 categories, every
    resolved registry a BaseCategoryRegistry subclass;
    RegistryInspector.inspect_local_registry exercised
    directly
 8  Retired adapter execution impossible —
    importlib.import_module raises ModuleNotFoundError;
    zero live references repo-wide; retained root
    adapter imports cleanly
```

Provisional CV grouping (flagged): CV-1 = items 1+7;
CV-2 = 3+4; CV-3 = 5; CV-4 = 6; CV-5 = 2+8.

Factual finding recorded (N-CHO-1): the CLI local-inspect
handler consumes state through `RegistryLoader`, whose
hub-extraction loop iterates 9 categories and EXCLUDES
ingress/governors — the dormant neutralised accessors are
never reached by that loop (behaviour preserved by
exclusion); `RegistryInspector` was exercised directly to
cover the inspector class; the CLI distributed-inspect
handler queries an HTTP endpoint rather than
instantiating RegistryInspector.

Deliverable: `.fugue/work/REGISTRY-ARCHITECTURE/
RVR-REAL-CHO-01/D-RVR-CHO-1-operational-validation-evidence.md`
(+ re-runnable evidence scripts and CLI artifact in the
same directory).

### §28.4 Position

```text
PL-1, PL-2      IMPLEMENTED, ACCEPTED
PC-0, PC-1      COMPLETE, ACCEPTED
RVR-REAL-01     EXECUTED both tracks (all evidence
                items PASS)
Awaiting        RVR-REAL-LAT-01 Review and
                RVR-REAL-CHO-01 Review (Authority acts)
Provisional     LV/CV item mappings and CV grouping
                flagged for confirmation at the reviews
Therewith       Track B transition to PC-2 permitted upon
                successful RVR-REAL-CHO-01 (separate
                commission); no semantic reconciliation
                authorised by AD-REAL-CHO-01 §8
```

---

END OF SECTION 28

---

## §29. RVR Review Consumption + REAL-LAT-02 / REAL-CHO-02 Execution (2026-11-26)

Consumes:

```text
AD-RVR-REAL-LAT-01-SUBMISSION-01
AD-RVR-REAL-CHO-01-SUBMISSION-01
AUTHORITY-REAL-LAT-02-COMMISSION-01
AUTHORITY-REAL-CHO-02-COMMISSION-01
```

### §29.1 RVR Review Dispositions

```text
RVR-REAL-LAT-01  ACCEPTED — LV mapping RATIFIED; LV-1..6
  PASS; locator-grammar finding accepted (capability,
  not doctrine); PL-1 CLOSED, PL-2 CLOSED,
  REAL-LAT-01 COMPLETE; Track A eligible for PL-3

RVR-REAL-CHO-01  ACCEPTED — CV mapping RATIFIED; CV-1..5
  PASS; N-CHO-1 accepted as implementation observation,
  not a defect, no corrective action; PC-0 CLOSED,
  PC-1 CLOSED, REAL-CHO-01 COMPLETE; Track B eligible
  for PC-2
```

### §29.2 REAL-LAT-02 Execution — PL-3 Named Admission Pipeline

Behaviour-neutral realisation of the canonical
ADR-0154 pipeline (Construct → Ingest → Validate →
Arbitrate → Coerce) as observable structure:

```text
- New package internal/store/admission: Stage constants
  in canonical order, Pipeline with one named method
  per stage, Run executing the canonical sequence,
  Candidate/Outcome/Arbitration types.
- All three certified providers (fs, sqlite, postgres)
  route Persist through the pipeline with
  provider-local arbitrate gates (guard detail
  preserved verbatim, not unified).
- Fused code de-duplicated: validate and construct
  projections single-sourced (previously
  triple-duplicated across providers).
- Typed path named: normalise → coerceCanonicalForm;
  Coercion is identity-preserving normalisation only
  (L-17 honoured: invalid degrades, never coerced).
- F-1 (flagged for Submission Review): the fused code
  evaluated validate BEFORE envelope construction;
  reordering would change outcomes. The pipeline
  executes the canonical order with construction
  failure DEFERRED behind the validate verdict —
  provably byte-identical outcomes in every document
  state, asserted by test.
```

Validation:

```text
registergen -verify      PASS (empty diff)
behaviourgen -verify     PASS (empty diff, 0 orphans)
go test ./...            23/23 packages ok; 468 PASS
                         (prior 457; growth = PL-1/PL-2
                         + 6 observation-only tests)
TestOperationalLV        6/6 PASS
```

Behaviour-neutrality: zero edits to existing tests;
sole test addition observation-only; error inventory
preserved by code identity; no new rejection paths; no
fail-open. `TestQueryCorpusProviderConformance`
environmental flake posture unchanged (2/4 full-suite
runs, passes in isolation — postgres-provisioning, not
attributable to the change).

Deliverables: `.fugue/work/REGISTRY-ARCHITECTURE/
REAL-LAT-02/D-REAL-LAT-5-pipeline-realisation-design.md`,
`D-REAL-LAT-6-implementation-changes.md`,
`D-REAL-LAT-7-validation-report.md` (AC-RLAT2-1..5
evidence mapped in D-REAL-LAT-5).

### §29.3 REAL-CHO-02 Execution — PC-2 Identity Fail-Closed And De-Aliasing

First meaning-changing Chorais commission; executed with
explicit compatibility accounting:

```text
Inventory: 29 silent-version-default sites (S1-S29),
5 semver-aliasing sites (B1-B5), identity construction
reconciled to the ADR-0151 canonical triple.

Changes: fail-closed versioning via new typed
RegistryIdentityVersionError (reusing existing
diagnostics elsewhere); versions matched EXACTLY —
alias expansion removed, alias-ghost keys eliminated;
identity contracts v1→v2 with explicit version and
inconsistency raising; entry-point discovery now
requires declared versions; production loaders
version-explicit.

Tooling fix (mid-session blocker, recorded):
scripts/regenerate_core_hashes.py wrote canonical_hash
while enforcement surfaces require compute_identity_hash
— pre-existing latent inconsistency, proven against HEAD
in a temp worktree; aligned; regenerated spec
byte-identical to committed spec (no net spec change).
XM8 lockdown manifest re-froze 29 hashes + dropped 1
PC-1-deleted path (all verified legitimately modified).
```

Validation deltas (pre → post, all explained):

```text
Unit     9028/12 → 9021/12  (-17 aliasing-encoding
         tests deleted, +10 exactness tests added)
Golden   307/19  → 307/19   (X710 snapshot regenerated,
         count unchanged; diff is exactly the removed
         alias-ghost keys clusters:Review@1.0.0 /
         personas:Analyst@1.0.0)
Pipeline 10      → 10       (pair; dir 94 passed/
         247 subtests)
Collateral (fastlane/dark/admission/memory/mvp)
         965 passed / 0 failed — initial 60 failures
         ALL individually diagnosed as fail-closed
         conversions (30 XM8 hash-tripwire, 17 fastlane
         scena fixtures, 9 memory fixtures, 2 admission
         fake-EPs, 1 governance-surface, 1 pipe-chains
         kwarg); zero unexplained
registry inspect      exit 0
```

DOCTRINE AMBIGUITIES ROUTED TO AUTHORITY (D-REAL-CHO-5
§5, implemented conservatively fail-closed locally):

```text
A1  scena run_id versionless keys
A2  absent-namespace "workspace" default (unchanged)
A3  entry-point version declaration surface —
    pack-level implied-version question remains
A4  versionless scena invocation targets vs the
    identity probe (skipped locally — DSL grammar
    cannot express versions; addressability excluded)
```

Flagged, not changed (outside inventoried sites, no
failing test): chord stdlib loader still fabricates
"1.0.0".

Deliverables: `.fugue/work/REGISTRY-ARCHITECTURE/
REAL-CHO-02/D-REAL-CHO-5-identity-migration-design.md`,
`D-REAL-CHO-6-implementation-changes.md`,
`D-REAL-CHO-7-compatibility-assessment.md`,
`D-REAL-CHO-8-validation-report.md`.

### §29.4 Position

```text
PL-3            EXECUTED (REAL-LAT-02 deliverables
                submitted, awaiting Submission Review)
PC-2            EXECUTED (REAL-CHO-02 deliverables
                submitted, awaiting Submission Review;
                ambiguities A1-A4 + the stdlib-loader
                flag routed for Authority disposition)
Awaiting        REAL-LAT-02 Submission Review;
                REAL-CHO-02 Submission Review
Therewith       PC-2 success advances the pathway to
                PC-3 (separate commission)
```

---

END OF SECTION 29

---

## §30. REAL-LAT-02 Submission Review Consumption (2026-11-26)

Consumes:

```text
AD-REAL-LAT-02-SUBMISSION-01
```

Disposition:

```text
REAL-LAT-02  ACCEPTED
AC-RLAT2-1..5   SATISFIED
F-LAT-PL3-1     Named pipeline accepted as the named
                implementation expression of ADR-0154
F-LAT-PL3-2     Behaviour-neutral posture confirmed
F-LAT-PL3-3     Single-sourcing accepted as a
                conformance improvement
F-LAT-PL3-4     Coerce stage behaviour-preserving
F-1             ACCEPTED — PL-3 requires Named Pipeline
                Realisation, not Behaviour Reordering;
                the pipeline may preserve legacy
                execution order where required for
                equivalent outcomes; Behaviour
                Preservation takes precedence over
                architectural aesthetic alignment where
                ADR-0154 does not explicitly require
                the change; no corrective action
PL-3            CLOSED
REAL-LAT-02     COMPLETE
```

Programme position: Lattice has completed PL-1, PL-2,
PL-3 (all CLOSED); the pathway advances to PL-4 (Trust
Layer A And Provenance Chain). Track A is ELIGIBLE for
the next realisation commission; no additional Lattice
pathway stages are authorised by this determination.

Note: no Chorais review was issued in this act — Track B
remains at PC-2 EXECUTED, awaiting its Submission Review
with ambiguities A1–A4 and the stdlib-loader flag routed.

Awaiting: AUTHORITY-REAL-LAT-03-COMMISSION-01 (Trust
Layer A And Provenance Chain) — an Authority act; and
REAL-CHO-02 Submission Review. No execution performed
this cycle.

---

END OF SECTION 30

---

## §31. REAL-CHO-02 Review Consumption + Disposition Package Preparation (2026-11-26)

Consumes:

```text
AD-REAL-CHO-02-SUBMISSION-01
```

### §31.1 Review Disposition

```text
REAL-CHO-02  CONDITIONALLY ACCEPTED
AC-RCHO2-1..6   SATISFIED
F-CHO-PC2-1..4  identity fail-closed, alias elimination
                (one identity = one version),
                compatibility transition accepted (all
                deltas explained), hash-consistency
                correction accepted
A1              ROUTED FORWARD — OPERATIONAL IDENTITY
                CONSUMPTION, not canonical registry
                identity; reviewed during later
                resolution and consultation work; no
                action for PC-2 closure
A4              ROUTED FORWARD — RESOLUTION SEMANTICS,
                not identity semantics; consumed by
                future consultation work; no action for
                PC-2 closure
A2              OPEN — remains within PC-2 scope
A3              OPEN — remains within PC-2 scope
Stdlib loader   OPEN — version fabrication remains an
"1.0.0"         identity concern; REQUIRES
                RECONCILIATION before PC-2 closure
PC-2            PENDING CLOSURE
```

Authority direction (§9): prepare a limited follow-on
disposition package covering A2, A3, and the stdlib
loader version fabrication; the package shall determine
whether the behaviours are removed, explicitly codified,
or reclassified outside canonical identity. No additional
PC-3 work authorised. Next Authority Event: Identity
Exceptions Disposition Review.

### §31.2 Disposition Package Preparation

The directed package was prepared (analysis only — zero
code changes, verified by git status):

```text
.fugue/work/REGISTRY-ARCHITECTURE/REAL-CHO-02/
  D-REAL-CHO-9-identity-exceptions-disposition-package.md
```

Inventories and executor recommendations (all framed as
recommendations awaiting the Authority's review):

```text
A2 Workspace Namespace Default — 20 sites
   (17 registration-surface `namespace = "workspace"`
   kwarg defaults; BoundaryContext.namespace field
   default; _coerce_namespace unrecognized fallback;
   _infer_namespace path-failure fallback).
   Blast radius: 41/61 production and ~347/352 test
   .register( call sites rely on the default.
   Recommendation: EXPLICITLY CODIFIED as a named
   constant, with a fail-closed rider for the two
   fallback sites (the only ones that can change
   identity semantics). CODIFIED-vs-RECLASSIFIED for
   the pure kwarg sites flagged as genuinely equivocal.

A3 Pack-Level Implied Versions — 7 surfaces
   Key evidence: the entry-point surface fails closed
   on ep.version (discovery.py:553-565, PC-2) but no
   version carrier exists for real distributions
   (importlib.metadata.EntryPoint has no version attr)
   — and RegistryCategoryLoader.scan_entry_points still
   fabricates "1.0.0" per registry-provider entry
   (discovery.py:936). Pack surfaces: pipes/chains
   packs v1, ensemble bundle version propagation,
   stdlib path-level version declaration (fail-closed).
   Recommendation: split — REMOVED for discovery.py:936;
   CODIFIED for built-in packs; bundle propagation left
   equivocal between CODIFIED and RECLASSIFIED (no
   recommendation made).

Stdlib Version Fabrication — 13 sites (SF-1..SF-13)
   Only one live identity fabrication: overlay scalar
   entries materialized as canonical entries with
   fabricated "1.0.0" (chord/stdlib/loader.py:1331-1346).
   SF-1 (:735-746) is a dead, internally inconsistent
   path (would TypeError if reached). Primary stdlib
   identity path uses declared ir.version verified
   against path layout; persona_resolver and cognition
   resolve verified fabrication-free; sutarti registry
   fails closed.
   Recommendation: split — REMOVED for SF-2; CODIFIED
   for SF-7/SF-8 (already named @1.0 constants);
   RECLASSIFIED for provenance/diagnostics/
   generated-content literals (SF-3..6, SF-9..13,
   provably not identity components); SF-1 fixed as
   hygiene under any disposition. SF-2 REMOVED-vs-
   CODIFIED flagged equivocal, leaning REMOVED.
```

Three genuine judgement points itemised in the package's
equivocality register (§5.3) for the Authority: A2
kwarg-site CODIFIED-vs-RECLASSIFIED; A3 bundle
propagation CODIFIED-vs-RECLASSIFIED; SF-2 REMOVED-vs-
CODIFIED.

### §31.3 Position

```text
Track A  ELIGIBLE for PL-4, awaiting
         AUTHORITY-REAL-LAT-03-COMMISSION-01
Track B  PC-2 PENDING CLOSURE; disposition package
         submitted; awaiting Identity Exceptions
         Disposition Review (Authority act); no PC-3
         work authorised
```

---

END OF SECTION 31

---

## §32. Identity Exceptions Implementation (2026-11-26)

Consumes:

```text
AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01
D-REAL-CHO-9
```

### §32.1 Mandate

Execute the dispositions of AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-01 — the
final identity-exceptions implementation completing PC-2's identity surface:

```text
A2    CODIFIED (workspace namespace = Execution Context;
      fallback sites fail closed)
A3-A  REMOVED  (discovery version fabrication)
A3-B  CODIFIED (built-in pack versions as named constants)
A3-C  RECLASSIFIED (bundle propagation = implementation metadata)
SF-1  HYGIENE   SF-2 REMOVED   SF-7/SF-8 CODIFIED
SF-3..6, SF-9..13  RECLASSIFIED (Operational Metadata)
```

### §32.2 Execution Note

Two prior sub-agent sessions (1a4ffc86, 3b211a13) failed on compaction
mid-implementation. The working tree was audited before resumption: the
failed agents' completed work (A2 constant + kwarg conversions, A3-A, A3-B,
SF-1/SF-2/SF-3..8) was verified conformant and retained. Remaining work was
completed by direct executor edits: governor/ingress dormant defaults,
A3-C annotation, SF-9..13 annotations, test conversions, validation.

### §32.3 Implementation Summary

```text
A2   chorais/registry_constants.py (DEFAULT_WORKSPACE_NAMESPACE,
     classified Execution Context); 17 kwarg defaults + BoundaryContext
     default converted; _coerce_namespace and _infer_namespace fail
     closed with RegistryIdentityNamespaceError (riders - see flag)
A3-A discovery.py scan_entry_points reads ep.version fail-closed;
     fabrication removed
A3-B PIPES_PACK_V1_VERSION / CHAINS_PACK_V1_VERSION named constants
A3-C ensemble loader propagation annotated implementation metadata
SF   SF-1 signature hygiene; SF-2 overlays require declared
     identity_version, fail closed; SF-7/SF-8 codified; SF-3..6 and
     SF-9..13 annotated Operational Metadata at all 12 sites
```

### §32.4 Flags Raised To Authority

```text
F1  A2 RIDER INTERPRETATION: determination "fallback sites shall
    remain fail-closed" adopted literally (fail-closed namespace
    resolution) over the pre-cycle silent-coercion behaviour;
    confirmation requested - a localized revert is available if the
    coercion-retained reading is intended
F2  INVENTORY GAP: governor/ingress registry dormant defaults
    (never-invoked NotImplementedError overrides, outside the
    D-REAL-CHO-9 A2-1..17 inventory) converted to the named constant
    for F-IE-2 consistency; zero behaviour change
F3  CARRIER GAP: with A3-A REMOVED, real distributions cannot declare
    entry-point versions (no dist-info carrier); out-of-tree plugin
    registration blocked until the Authority defines the carrier;
    ECOS-D real-wired tests converted to characterise the fail-closed
    posture (FB-3/U-C4-2 coverage remains in the dark suite)
F4  PC-2 CLOSURE: the determination declares the review COMPLETE but
    issues no explicit PC-2 closure declaration; closure requested as
    an Authority act on the strength of this submission
```

### §32.5 Validation

```text
tests/unit (not slow)   9022 passed / 12 skipped
                        (baseline 9021 + 1 new fail-closed
                        documenting test; zero unexplained delta)
tests/golden            307 passed / 19 deselected (unchanged;
                        no regeneration required)
chorais registry inspect  exit 0 (21 entries, declared identities)
full_pipeline x494+x490 10 passed
```

Test conversions, all at REMOVED/rider sites only: SF-2 overlay
fixtures declare identity_version="1.0.0" (identical materialised
values); A2-20 rider fixtures workspace-prefix their paths (identical
namespace resolution); ECOS-D fail-closed posture conversion.

Deliverable: D-REAL-CHO-10-identity-exceptions-implementation-report.md

### §32.6 Position

```text
Track A  ELIGIBLE for PL-4, awaiting
         AUTHORITY-REAL-LAT-03-COMMISSION-01 (unchanged)
Track B  PC-2 identity surface COMPLETE per determination;
         PC-2 closure declaration pending (Authority act);
         next authority event: Identity Exceptions
         Implementation Submission Review, then PC-3
         per pathway; no PC-3 work authorised
```

---

END OF SECTION 32

---

## §33. Identity Exceptions Implementation Review Consumption (2026-11-26)

Consumes:

```text
AD-REAL-CHO-02-IDENTITY-EXCEPTIONS-IMPLEMENTATION-01
```

### §33.1 Review Disposition

```text
Implementation  ACCEPTED (faithfully executed the
                Identity Exceptions dispositions; no new
                identity-fabrication behaviour introduced)
D-REAL-CHO-10   ACCEPTED
F1              ACCEPTED  (fail-closed rider interpretation
                          confirmed as the intended reading;
                          prior silent coercion incompatible
                          with PC-2 objectives; no revert)
F2              ACKNOWLEDGED (consistency correction, not a
                          semantic modification)
F3              RECORDED  (carrier absence ≠ identity failure;
                          fail-closed behaviour accepted; carrier
                          question reclassified as a future
                          architecture or realisation concern;
                          does not block PC-2 closure)
Validation      PASS on all four axes (unit, golden, pipeline,
                registry inspection)
```

### §33.2 Identity Position

```text
Silent version defaults          REMOVED
Semver aliasing                  REMOVED
Identity fabrication (discovery) REMOVED
Identity fabrication (overlays)  REMOVED
Retained behaviours              classified: Execution Context /
                                 Declared Built-In Behaviour /
                                 Implementation Metadata
```

### §33.3 Position

```text
Track A  ELIGIBLE for PL-4, awaiting
         AUTHORITY-REAL-LAT-03-COMMISSION-01 (unchanged)
Track B  identity axis fully dispositioned and implemented;
         Identity Exceptions Implementation COMPLETE;
         ELIGIBLE FOR AD-REAL-CHO-02-CLOSURE-01 — the closure
         determination itself remains an outstanding Authority
         act and has NOT yet been issued; PC-2 remains PENDING
         CLOSURE until it is; no PC-3 work authorised
F3 note  the reclassified carrier concern may warrant an FCQR
         entry at the next FCQR cycle (raised to Authority,
         not self-registered)
```

---

END OF SECTION 33

---

## 34. AD-REAL-CHO-02-CLOSURE-01 — PC-2 Closure Determination

Filed verbatim:

```text
programme-history/AUTHORITY-AD-REAL-CHO-02-CLOSURE-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AD-REAL-CHO-02-CLOSURE-01
```

### §34.1 Findings And Disposition

```text
F-PC2-1..F-PC2-7  silent version defaults REMOVED; semver
                  aliasing REMOVED; versioning FAIL-CLOSED;
                  identity triple CANONICAL; fabrication
                  through discovery REMOVED; fabrication
                  through loader behaviour REMOVED; identity
                  exceptions DISPOSITIONED
F3 reaffirmed     entry-point version carrier gap remains
                  RECORDED as a future architecture or
                  realisation concern; does not block
                  PC-2 closure; no further disposition
                  within the PC-2 boundary
REAL-CHO-02       ACCEPTED — COMPLETE
PC-2              CLOSED — COMPLETE
M-C1              COMPLETE — Chorais identity axis
                  reconciled to the accepted ADR-0151
                  posture
```

### §34.2 Position

```text
Track A  PL-1/PL-2/PL-3 CLOSED; ELIGIBLE for PL-4, awaiting
         AUTHORITY-REAL-LAT-03-COMMISSION-01 (unchanged)
Track B  PC-0/PC-1/PC-2 all CLOSED; Track B ADVANCES TO PC-3
         (Discovery-To-Admission Relabel); no PC-3 work
         authorised yet — PC-3 requires
         AUTHORITY-REAL-CHO-03-COMMISSION-01 (the designated
         next Authority event)
F3 note  future concerns re entry-point version carriers,
         package-distribution identity, or similar mechanisms
         shall be handled independently of PC-2 through future
         Authority acts; FCQR registration remains an
         Authority decision
No work  this determination is closure-only; no commissioned
         implementation activity arises from it
```

---

END OF SECTION 34

---

## 35. REAL-LAT-03 And REAL-CHO-03 Commissions Received

Filed verbatim:

```text
programme-history/AUTHORITY-REAL-LAT-03-COMMISSION-01.md
programme-history/AUTHORITY-REAL-CHO-03-COMMISSION-01.md
(single text fences; tails END OF COMMISSION verified)
```

Consumes:

```text
AUTHORITY-REAL-LAT-03-COMMISSION-01  (Track A — PL-4
  Trust Layer A And Provenance Chain; APPROVED TO COMMENCE)
AUTHORITY-REAL-CHO-03-COMMISSION-01  (Track B — PC-3
  Discovery-To-Admission Relabel; APPROVED TO COMMENCE)
```

### §35.1 Commission Summaries

```text
REAL-LAT-03  realise Authority Trust (Layer A) and the
             provenance chain PR-1..PR-6 (Authority Origin,
             Authority Domain, Lineage, Evidence, Delegation,
             Integrity Context) as explicit implementation
             structures; includes M-L5 Trust Layer A and M-L6
             LD-6 Integration; deliverables D-REAL-LAT-8..12;
             excludes federation runtime, cross-domain
             exchange, trust verdict propagation, registry
             seam activation (PL-5 separate), family
             constructs, addressability rework. Constraints:
             Trust Layer A Is An Admission Concern (not
             authorisation / execution permission /
             capability grant / federation); Provenance May
             Travel, Trust Remains Local; remote trust
             evaluation shall never satisfy local trust
             evaluation
REAL-CHO-03  reclassify ingestion concerns as admission
             concerns; rename discovery-ingestion surfaces,
             admission-facing interfaces, diagnostics,
             events; documentation alignment; decision-log
             and golden regeneration where naming requires;
             WITHOUT changing runtime behaviour; deliverables
             D-REAL-CHO-11..15; excludes discovery layer
             implementation, candidate knowledge construction,
             visibility substrate, discovery expressions,
             consultation rework, trust/federation/identity
             changes. Constraints: admission and discovery
             are distinct concerns; nomenclature alignment
             only — no discovery semantics, no candidate
             knowledge surfaces, no visibility semantics, no
             new doctrine
```

### §35.2 Position

```text
Track A  PL-4 COMMISSIONED (auth:
         AUTHORITY-REAL-LAT-03-COMMISSION-01) — execution
         begins; closes PL-4 on completion, advancing to
         PL-5 subject to separate review and commission
Track B  PC-3 COMMISSIONED (auth:
         AUTHORITY-REAL-CHO-03-COMMISSION-01) — execution
         begins; closes PC-3 on completion, advancing to
         PC-4 subject to separate review and commission
Both     parallel realisation per AD-REAL-00-DIRECTION-01;
         progress in one track does not authorise the other;
         no doctrine may be amended, created or overridden;
         doctrinal ambiguity routed back to Authority
```

---

END OF SECTION 35

---

## 36. REAL-LAT-03 And REAL-CHO-03 Submission Reviews

Filed verbatim:

```text
programme-history/AUTHORITY-AD-REAL-LAT-03-SUBMISSION-01.md
programme-history/AUTHORITY-AD-REAL-CHO-03-SUBMISSION-01.md
(single text fences; tails END OF DETERMINATION verified)
```

Consumes:

```text
AD-REAL-LAT-03-SUBMISSION-01  (Track A submission review)
AD-REAL-CHO-03-SUBMISSION-01  (Track B submission review)
```

### §36.1 Track A — REAL-LAT-03 Submission Review

```text
AC-RLAT3-1..10   all SATISFIED
F-LAT-PL4-1..4   Layer A distinct admission concern
                 (neither consumes nor produces Layer B
                 outcomes); PR-1..PR-6 realised through
                 register + generated contract layer +
                 mechanical resolver; no path whereby remote
                 trust evaluation satisfies local; Declared
                 Trust Context vs Trust Decision structurally
                 separated
Routed questions RQ-RLAT3-1/2/3/4/6 ACCEPTED;
                 RQ-RLAT3-5 (foundation surface reading)
                 RECORDED, NO ACTION
Validation       register/behaviour/estate/operational
                 all PASS — Validation Sufficient
Disposition      REAL-LAT-03 ACCEPTED; PL-4 CLOSED;
                 Trust Layer A REALISED; Provenance Chain
                 REALISED; LD-6 IMPLEMENTED
```

### §36.2 Track B — REAL-CHO-03 Submission Review

```text
AC-RCHO3-1..9    all SATISFIED
F-CHO-PC3-1..3   admission surfaces no longer present as
                 discovery; behaviour preserved (no runtime
                 semantic change); discovery and admission
                 remain distinct concerns
Routed questions T1 ACCEPTED NO ACTION; Q1 (Loader/Discovery
                 Security Gate doctrine naming) RECORDED as
                 OPTIONAL FUTURE DOCTRINE ACT; Q2 RECORDED
                 NO ACTION; Q3 ACKNOWLEDGED
Validation       unit/golden/pipeline/inspection all PASS —
                 Behaviour Preservation Demonstrated
Disposition      REAL-CHO-03 ACCEPTED; PC-3 CLOSED
```

### §36.3 Position

```text
Track A  PL-1..PL-4 all CLOSED; ADVANCES TO PL-5 (Registry
         Seam Activation) — awaiting
         AUTHORITY-REAL-LAT-04-COMMISSION-01 (Authority act)
Track B  PC-0..PC-3 all CLOSED; ADVANCES TO PC-4
         (Addressability Layer And Designation) — awaiting
         AUTHORITY-REAL-CHO-04-COMMISSION-01 (Authority act)
Both     acceptance-only determinations; no commissioned work
         arises; PL-5 and PC-4 remain unauthorised pending
         separate commissions
```

---

END OF SECTION 36

---

## 37. REAL-LAT-04 Commission Received

Filed verbatim:

```text
programme-history/AUTHORITY-REAL-LAT-04-COMMISSION-01.md
(single text fence; tail END OF COMMISSION verified)
```

Consumes:

```text
AUTHORITY-REAL-LAT-04-COMMISSION-01  (Track A — PL-5 Registry
  Seam Activation; APPROVED TO COMMENCE)
```

### §37.1 Commission Summary

```text
Purpose   activate the Registry Seam — the architectural
          resolution point between identity, addressability,
          admission, trust and runtime resolution — as
          executable runtime machinery (M-L7)
Scope     registry-mode resolution; resolution arbitration;
          typed resolution failure surfaces; fail-closed
          resolution behaviour; runtime resolution contracts;
          operational validation of resolution outcomes
Key note  PL-5 is the first Lattice stage explicitly
          authorised to introduce RUNTIME BEHAVIOUR CHANGES
          (previously ambiguous → typed failure; previously
          accepted through fallback → refused; previously
          implicit → explicit outcome; previously silent →
          governed verdict); validation is based on expected
          behavioural outcomes, not solely equivalence;
          D-REAL-LAT-15 (Behavioural Delta Analysis) is a
          mandatory acceptance artefact; undocumented
          behavioural change is non-conformant
Excludes  federation runtime, family constructs,
          cross-domain resolution, new trust layer,
          provenance rework, registry consultation
          subsystem, discovery runtime
Guards    identity/addressability/admission/trust semantics
          shall not change — the seam may consume but not
          redefine those surfaces
Deliver-  D-REAL-LAT-13..18; on completion PL-5 closes and
ables     the LATTICE CONFORMANCE PATHWAY IS COMPLETE, making
          Track A eligible for Final Pathway Review and any
          subsequent programme-level closure review
```

### §37.2 Position

```text
Track A  PL-5 COMMISSIONED (auth:
         AUTHORITY-REAL-LAT-04-COMMISSION-01) — execution
         begins; completion closes the full Lattice pathway
Track B  unchanged — PC-4 awaits
         AUTHORITY-REAL-CHO-04-COMMISSION-01 (not yet issued);
         no Chorais work authorised
Note     Track B remains untouched this cycle; the two tracks
         remain independently governed per
         AD-REAL-00-DIRECTION-01
```

---

END OF SECTION 37

---

## 38. REAL-LAT-04 Submission Review

Filed verbatim:

```text
programme-history/AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AD-REAL-LAT-04-SUBMISSION-01  (Track A submission review)
```

### §38.1 Review Outcome

```text
AC-RLAT4-1..12   all SATISFIED
F-LAT-PL5-1..5   seam activated (runtime resolution owned by
                 dedicated seam, stub dependency gone);
                 resolution behaviour governed; typed failure
                 surfaces implemented; behavioural change
                 bounded (documented, intentional, validated);
                 prior pathway semantics preserved
Deltas D-1..D-3  ACCEPTED (registry-mode exact designation
                 resolution; typed registry miss; typed
                 no-authority)
Deltas D-4..D-7  ACKNOWLEDGED (corpus re-derivation; revision-pin
                 advance; corpus pin advance; fixture
                 regeneration) — all within commissioned scope;
                 no unexplained delta
Routed questions RQ-RLAT4-1/2/4 ACCEPTED; RQ-RLAT4-3 (FF-3
                 reachability) RECORDED, NO ACTION
Validation       contract regeneration / behavioural corpus /
                 operational / full estate suite all PASS —
                 Validation Sufficient
Disposition      REAL-LAT-04 ACCEPTED; PL-5 CLOSED; Registry
                 Seam ACTIVATED; Registry-Mode Resolution
                 REALISED
```

### §38.2 Position

```text
Track A  PL-1..PL-5 ALL CLOSED — LATTICE CONFORMANCE PATHWAY
         COMPLETE. Track A COMPLETE. Eligible for Lattice Final
         Pathway Review and any subsequent programme-level
         closure review (Authority acts — not self-acted)
Track B  unchanged; PC-4 awaits
         AUTHORITY-REAL-CHO-04-COMMISSION-01 (the recorded
         next Authority event; not yet issued)
No work  acceptance-only determination; no commissioned work
         arises
```

---

END OF SECTION 38

---

## 39. REAL-CHO-04 Commission Received

Filed verbatim:

```text
programme-history/AUTHORITY-REAL-CHO-04-COMMISSION-01.md
(single text fence; tail END OF COMMISSION verified)
```

Consumes:

```text
AUTHORITY-REAL-CHO-04-COMMISSION-01  (Track B — PC-4
  Addressability Layer And Designation; APPROVED TO COMMENCE)
```

### §39.1 Commission Summary

```text
Purpose   align Chorais runtime designation behaviour with
          the accepted Registry Addressability model (ADR-0152)
          so that identity, addressability, admission and
          runtime designation form a coherent chain; PC-4 is
          the FINAL planned Chorais conformance stage
Scope     M-C6 Addressability Layer; M-C7 Designation
          Resolution; addressability contracts; designation
          classification; runtime designation arbitration;
          addressability validation; conformance
          reconciliation between runtime behaviour and
          ADR-0152
Direction addressability and identity remain distinct; a
          designation references a thing and does not become
          the thing; runtime convenience shall not override
          fail-closed behaviour; silent designation expansion,
          implicit equivalence and fallback classification are
          non-conformant unless explicitly authorised
Excludes  discovery runtime, registry consultation subsystem,
          federation runtime, trust-layer changes, Layer A
          rework, provenance rework, family constructs,
          registry seam work (completed in REAL-LAT-04)
Deliver-  D-REAL-CHO-16..20; on completion PC-4 closes and
ables     the CHORAIS CONFORMANCE PATHWAY IS COMPLETE — Track B
          eligible for Final Pathway Review; next Authority
          event AD-REAL-CHO-04-SUBMISSION-01
Note      verbatim transcription note: the issued text labels
          the third acceptance criterion "AC-RCHO3-3"
          (Designation Classification Implemented) in an
          otherwise AC-RCHO4-* sequence — recorded as issued,
          interpreted as AC-RCHO4-3
```

### §39.2 Position

```text
Track A  COMPLETE (pathway complete, accepted
         AD-REAL-LAT-04-SUBMISSION-01); eligible for Final
         Pathway Review — unchanged, no Lattice work
         authorised or performed
Track B  PC-4 COMMISSIONED (auth:
         AUTHORITY-REAL-CHO-04-COMMISSION-01) — execution
         begins; completion closes the Chorais pathway
```

---

END OF SECTION 39

---

## 40. REAL-CHO-04 Submission Review

Filed verbatim:

```text
programme-history/AUTHORITY-AD-REAL-CHO-04-SUBMISSION-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AD-REAL-CHO-04-SUBMISSION-01  (Track B submission review)
```

### §40.1 Review Outcome

```text
AC-RCHO4-1..10   all SATISFIED
F-CHO-PC4-1..5   ADR-0152 tiers realised as executable
                 runtime surfaces; designation behaviour
                 governed by a declared model; designation
                 remains a label conferring nothing; legacy
                 allowlist reconciled through declaration
                 rather than behavioural change; trust/
                 admission/identity semantics unaltered
Routed questions RQ-D-1 (case-fold divergence) ACCEPTED,
                 recorded behaviour preserved, no action;
                 RQ-D-2 RECORDED NO ACTION; RQ-D-3 (XM8
                 pinning of new modules) RECORDED OPTIONAL
                 FOLLOW-UP; A-D-3 ACCEPTED fail-closed;
                 A-D-4 ACCEPTED; A-D-6 RECORDED Authority
                 Acts Required
Validation       unit / golden / inspection / pipeline /
                 XM8 all PASS — Validation Sufficient
Disposition      REAL-CHO-04 ACCEPTED; PC-4 CLOSED;
                 Addressability Layer REALISED; Designation
                 Model REALISED
```

### §40.2 Position

```text
Track B  PC-0..PC-4 ALL CLOSED — CHORAIS CONFORMANCE PATHWAY
         COMPLETE. Track B COMPLETE. Eligible for Chorais
         Final Pathway Review and any subsequent
         programme-level closure review
Track A  COMPLETE (Lattice Conformance Pathway COMPLETE,
         PL-1..PL-5 CLOSED) — eligible for Final Pathway
         Review
Program  both tracks COMPLETE; all planned conformance pathway
         stages closed; the REGISTRY-ARCHITECTURE programme is
         ELIGIBLE FOR A FORMAL CLOSURE REVIEW
Next     REGISTRY-ARCHITECTURE Programme Closure Review, or
events  Final Pathway Reviews for Tracks A and B (all Authority
         acts — not self-acted)
No work  acceptance-only determination; no commissioned work
         arises
```

---

END OF SECTION 40

---

## 41. Lattice Final Pathway Review

Filed verbatim:

```text
programme-history/AUTHORITY-REAL-LAT-FINAL-REVIEW-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AUTHORITY-REAL-LAT-FINAL-REVIEW-01  (Track A Final Pathway
  Review)
```

### §41.1 Review Outcome

```text
Stage position   PL-1..PL-5 all CLOSED and ACCEPTED
F-LAT-FINAL-1..6 canonical identity realised (canonical,
                 fail-closed, version-specific); addressability
                 structurally separated from identity; named
                 admission pipeline operating through explicit
                 stages; Layer A (authority trust admission)
                 and Layer B (use-posture evaluation) distinct
                 runtime surfaces; PR-1..PR-6 implemented,
                 validated, integrated into admission without
                 becoming trust; Registry Seam operating as
                 the designated runtime resolution surface
                 under governed fail-closed behaviour
Debt review      NO outstanding acceptance debt; NO outstanding
                 validation debt
Routed items     RQ-RLAT3-5 and RQ-RLAT4-3 RECORDED NO ACTION;
                 F3 RECORDED SEPARATE GOVERNANCE STREAM; A1/A4
                 forwarded — no routed item represents
                 pathway incompleteness
Behavioural      PL-1..PL-4 accepted under behaviour-
                 preservation model; PL-5 under authorised
                 behavioural-delta model; all deltas
                 authorised, documented, validated, accepted;
                 no unexplained change outstanding
Conformance      conformant with ADR-0151, ADR-0152,
                 ADR-0154, ADR-0157 and D-CON-2
Disposition      Track A COMPLETE; Lattice Conformance
                 Pathway COMPLETE and CLOSED; no further
                 implementation activity required for Track A
                 under the accepted pathway
Residual         working tree intentionally uncommitted;
governance       disposition of realised work is a
                 programme-level concern, not a pathway-
                 completion concern; no pathway outcome
                 depends on it
Final            Track A formally closed. Eligible for
                 REGISTRY-ARCHITECTURE Programme Closure
                 Review and any related final programme
                 determinations
```

### §41.2 Position

```text
Track A  FORMALLY CLOSED (Final Pathway Review issued)
Track B  COMPLETE (pathway complete per
         AD-REAL-CHO-04-SUBMISSION-01); Chorais Final Pathway
         Review remains an available Authority act — not yet
         issued
Program  eligible for REGISTRY-ARCHITECTURE Programme Closure
         Review and related final programme determinations
No work  review-only determination; no commissioned work arises
```

---

END OF SECTION 41

---

## 42. Chorais Final Pathway Review

Filed verbatim:

```text
programme-history/AUTHORITY-REAL-CHO-FINAL-REVIEW-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AUTHORITY-REAL-CHO-FINAL-REVIEW-01  (Track B Final Pathway
  Review)
```

### §42.1 Review Outcome

```text
Stage position   PC-0..PC-4 all CLOSED and ACCEPTED
F-CHO-FINAL-1..6 identity reconciliation realised (canonical
                 triples, fail-closed versioning, silent
                 fabrication removed); admission
                 reconciliation realised (admission distinct
                 from discovery, approved terminology);
                 ADR-0152 identity/reference/locator tiering
                 implemented without extending discovery;
                 designation governed through explicit
                 fail-closed classification and declaration;
                 trust preservation maintained (allowlist
                 reconciliation, designation and
                 addressability did not modify trust
                 semantics, admission outcomes or trust
                 classification); discovery separation
                 maintained (discovery runtime intentionally
                 unrealised and separate)
Debt review      NO outstanding acceptance debt; NO outstanding
                 validation debt
Routed items     Q1 RECORDED OPTIONAL FUTURE DOCTRINE ACT; T1
                 ACCEPTED NO ACTION; RQ-D-1 ACCEPTED RECORDED
                 BEHAVIOUR; RQ-D-2 RECORDED NO ACTION; RQ-D-3
                 RECORDED OPTIONAL FOLLOW-UP; A1/A4 forwarded
                 — no routed item represents pathway
                 incompleteness
Identity/        PC-2 established canonical identity and
addressability   fail-closed versioning; PC-4 established
review           addressability layering and designation
                 governance; identity and addressability
                 remain separate; no designation surface is
                 permitted to become identity
Conformance      conformant with ADR-0151, ADR-0152,
                 ADR-0154, ADR-0156, ADR-0157 and D-CON-3
Disposition      Track B COMPLETE; Chorais Conformance
                 Pathway COMPLETE and CLOSED; no further
                 implementation activity required for Track B
Residual         working tree intentionally uncommitted;
governance       disposition of realised work is a
                 programme-level concern; F3/A1/A4 and
                 optional follow-ups exist as independent
                 governance streams, not pathway obligations
Final            Track B formally closed. Eligible for
                 REGISTRY-ARCHITECTURE Programme Closure
                 Review and any related final programme
                 determinations
```

### §42.2 Position

```text
Track A  FORMALLY CLOSED (AUTHORITY-REAL-LAT-FINAL-REVIEW-01)
Track B  FORMALLY CLOSED (AUTHORITY-REAL-CHO-FINAL-REVIEW-01)
Program  BOTH TRACKS FORMALLY CLOSED — eligible for
         REGISTRY-ARCHITECTURE Programme Closure Review and
         any related final programme determinations (Authority
         acts — not self-acted)
No work  review-only determination; no commissioned work arises
```

---

END OF SECTION 42

---

## 43. Programme Closure Review Filing And Preservation Directive Execution

Filed verbatim:

```text
programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01  (programme
  closure review; §8 source-control preservation directive;
  §10 closure provisional on preservation execution)
```

### §43.1 Preservation Directive Execution

```text
Directive    §8 of AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01
             — preserve all accepted and validated
             REGISTRY-ARCHITECTURE realisation work through formal
             source-control commitment; first authorised commit
             (working trees intentionally uncommitted until now)
Chorais      /Users/calum.shaw-mackay/dev/chorais, branch main
             commit c588f9b7f21243fb3e15dc7464d3b52accf715db
             (467 files; PC-0..PC-4 accepted outputs, adopted
             corpus ADR-0151..ADR-0159, ADR candidate packages,
             .fugue governance records — history, state, work —
             and the FUTURE-CONCERN-REGISTER PRR-01 retirement
             alignment; see §43.3)
Lattice      /Users/calum.shaw-mackay/dev/lattice, branch main
             commit 68f3ae61f70977a72ae80aa5e1a515fb2a293db3
             (PL-1..PL-5 accepted outputs: identity schema,
             addressability layers, named admission pipeline,
             Trust Layer A and provenance chain PR-1..PR-6,
             registry seam activation; generated fixtures and
             validation suites)
Verification Chorais post-commit tree contains only the excluded
             material below; Lattice post-commit tree fully clean
             (git status empty)
```

### §43.2 Exclusion Decisions (Chorais)

```text
Excluded     AUDIT_SUMMARY.txt, FINAL_VERIFICATION.txt,
             _diag_golden.py, activate.sh, artefacts.txt,
             audit.jsonl, cognition-existing.txt, doc-files.txt,
             documentation-files.txt, sky_blue.json, vis.json
             — temporary tooling outputs and ephemeral execution
             artefacts not accepted through the review cycle
Excluded     uv.lock — not part of any reviewed commission;
             recorded here so the Authority may direct otherwise
Excluded     chorais/web/static/_app/immutable/** — generated
             SvelteKit build chunks (both new untracked chunks and
             tracked-file deletions remain uncommitted on disk)
Staging note git add -A silently skipped the tracked modification
             to .fugue/future/FUTURE-CONCERN-REGISTER.md (stale
             stat-cache: mtime preserved from a prior index write,
             so git treated the file as clean without rehashing);
             staged via git update-index --add and the Chorais
             commit amended accordingly. Final Chorais hash is the
             amended commit c588f9b7f21243fb3e15dc7464d3b52accf715db
Lattice      no exclusions required — all untracked files were
             programme outputs; .gitignore already excludes
             binaries/pycache/.DS_Store; no scratch files observed
```

### §43.3 Position

```text
Directive    PRESERVATION EXECUTED — hashes recorded above
Program      eligible for AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01
             (Authority act — not self-acted)
No work      closure activity only; no new implementation work
Next         awaiting AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01
```

END OF SECTION 43

---

## 44. Programme Closure Determination

Filed verbatim:

```text
programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md
(single text fence; tail END OF DETERMINATION verified)
```

Consumes:

```text
AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01  (formal programme
  closure determination)
```

### §44.1 Closure Outcome

```text
Preconditions  Track A COMPLETE/CLOSED/FINAL REVIEWED; Track B
               COMPLETE/CLOSED/FINAL REVIEWED; no acceptance
               debt; no validation debt; no commissioned work
               open
Preservation   §8 directive verified by the Authority — Chorais
               c588f9b7f21243fb3e15dc7464d3b52accf715db and
               Lattice 68f3ae61f70977a72ae80aa5e1a515fb2a293db3
               (exact hashes as recorded in §43); authoritative
               realised estate PRESERVED
Residual       F3, A1, A4, Q1, RQ-D-3 recorded as independent
streams        governance streams — NOT closure blockers
Working-state  committed preservation state is the authoritative
               realised output; post-preservation recording
               artefacts classified as Closure Administration
               Records; NO further preservation action required
               (resolves the §43 disposition question — the
               uncommitted §43/active-tranche records require
               no commit under this determination)
Findings       canonical identity, addressability, admission
               governance, Trust Layer A, use-posture evaluation,
               provenance chain, registry seam resolution,
               designation governance, discovery separation —
               all realised with their conformance pathways
Disposition    REGISTRY-ARCHITECTURE COMPLETE and CLOSED; all
               approved pathway and programme work COMPLETE
Archive        programme record = authority determinations,
               programme history, accepted deliverables,
               preserved source state, validation record and
               associated governance artefacts
Final          REGISTRY-ARCHITECTURE FORMALLY CLOSED
```

### §44.2 Position

```text
Programme  REGISTRY-ARCHITECTURE FORMALLY CLOSED (Authority act
           AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01)
Executor  closure executed by filing only — no implementation,
          no preservation commit, no doctrine modification
Next      no further programme activity required; residual
          governance streams await separate future authority
          commissions if ever picked up
```

END OF SECTION 44

---

## 45. ECOS-F Restart Briefing Filed

Filed:

```text
ECOS-F-RESTART-BRIEFING-01.md (programme-record root)
— executor recording act; not authority-verbatim; creates no
  governance, opens no work, supersedes nothing
```

### §45.1 Filing Record

```text
Purpose     onboarding briefing for a separate engineering/
            governance chat resuming ECOS-lineage work — ECOS-F is
            already in play but DORMANT (PROGRAMME-DORMANCY-ECOS-01,
            ECOS-F CLOSED at ECOS-F:7 with CP-4/M-5 validated), so
            the report acts as the briefing for programme restart
Audience    engineers/architects absent from the REGISTRY-
            ARCHITECTURE closure cycle
Content     executive status (closure + preserved commits Chorais
            c588f9b7f21243fb3e15dc7464d3b52accf715db / Lattice
            68f3ae61f70977a72ae80aa5e1a515fb2a293db3); delivered
            architecture inventory (PL-1..PL-5, PC-0..PC-4); 15
            settled positions under DO NOT REOPEN WITHOUT NEW
            AUTHORITY; open streams F3/A1/A4/Q1/RQ-D-3 with none
            active; ECOS-F assumptions; restart checklist; red
            flags; recommended starting point
Sources     closure chain + final pathway reviews + adopted corpus
            ADR-0151..ADR-0159 + ECOS dormancy marker (consume by
            reference; listed in the report header)
Posture     recording act only — no implementation, no preservation
            action, no doctrine modification; ECOS restart remains
            authority-gated (ECOS-G/H/I or reactivation requires a
            recorded Authority act)
```

### §45.2 Position

```text
Programme  REGISTRY-ARCHITECTURE remains FORMALLY CLOSED; this
           filing does not reopen it
ECOS       remains DORMANT; the briefing is a restart input,
           not an activation
Next       nothing awaited from this filing; restart requires an
           Authority act naming programme, tranche and boundaries
```

END OF SECTION 45
