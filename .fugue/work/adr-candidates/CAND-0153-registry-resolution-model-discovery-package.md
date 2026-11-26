# ADR Context Package — Registry Resolution Model
## CAND-0153 Discovery Package (Deliverable D-RES-1)

**Programme:** REGISTRY-ARCHITECTURE
**Phase:** Architecture Adoption
**ADR:** ADR-RES-01 — Registry Resolution Model
**Artefact:** CAND-0153-registry-resolution-model-discovery-package.md
**Commission Deliverable:** D-RES-1 (`adr-res-01-discovery.md`) per ADR-RES-01-COMMISSION-01 §6
**Status:** SUBMITTED
**Date:** 2026-11-25
**Executor:** ZED
**Tech Lead:** Authority

**Candidate Number:** 0153 (reserved at discovery time; highest existing number across `docs/adr/` — ADR-0152 — and the candidate corpus — CAND-0152, with CAND-0151's and CAND-0152's candidates consumed by promotion and only their packages retained — is 0152, so next free is 0153, per candidate-area README CM-1)

**Provenance:**
- Origin: REGISTRY-ARCHITECTURE / Architecture Adoption / ADR-RES-01-COMMISSION-01
- Source Refs: ADR-RES-01-COMMISSION-01; ADR-ID-01-COMMISSION-01; AD-ADR-ID-01-SUBMISSION-01; ADR-ADDR-01-COMMISSION-01 (incl. Addenda A–H); AD-ADR-ADDR-01-SUBMISSION-01; AD-PRR-01-01; AD-RA-ADR-1-CLOSURE-01; D-ADR-1 (adr-catalogue-01.md); ARM-01; ADR-0151; ADR-0152
- Disposition Authority: external

**Evidence classes used in this package:**

```text
E-1   Implementation observation (Chorais code) —
      conformance evidence only, never architecture evidence
E-2   Ratified ADR doctrine (docs/adr/)
E-3   Reconciliation / ECOS-F record (historical; consumed
      by reference, not authority)
E-4   Adopted REGISTRY-ARCHITECTURE programme doctrine
E-5   Authority instrument (commission, determination, ruling)
E-6   Informative example (not doctrine, not evidence)
```

---

# 1. Purpose

This package fulfils the discovery stage of the sequence commissioned by
ADR-RES-01-COMMISSION-01 §12:

```text
Discover
↓
Analyse
↓
Draft
```

It produces the ADR Context Package for the Registry Resolution Model,
containing the discovery outputs required by commission §6:

```text
Resolution Doctrine Summary
Resolution Evidence Matrix
RR-03 Review
RC-04 Review
RC-05 Review
```

and the standard context-package fields (Related ADRs; Dependencies;
Blocked By; Governance References; Evidence References; Sources
Examined).

This package is read-only with respect to architecture: it adopts no
position on any open question. Identity (ADR-0151), Addressability
(ADR-0152) and Discovery (ADR-0126) are settled doctrine and are not
reopened. Commission §8 binding constraints:

```text
The ADR SHALL NOT redefine Identity
The ADR SHALL NOT redefine Addressability
The ADR SHALL NOT redefine Discovery
The ADR SHALL NOT authorise implementation
```

Classification follows the discovery discipline: Known claims carry
path + locator citations; Unknown is preferred over invention; Assumed
claims are labelled with provenance.

---

# 2. Settled Inputs

Not reopened.

## Core Doctrine

```text
TM-1      Domains Own
TY-8      Type Is Declared
RL-M      Relationships From References
AD-1      Advertisement Is Declaration
AP-M      Declarations Are Exercised
INV-2     Seven-Gate Exercise Chain
INV-4     Discovery Yields Candidates;
          Discover → Bind → Resolve → Validate → Invoke
DIS-3     Resolution Creates Authority Access
DIS-5     Federation May Expose Visibility Without
          Transferring Authority Or Authoritative State
DIS-6     Visibility ≠ Discoverability
DIS-8     Federated Discovery Model
FED-1     Authority Domain Federation
FED-4     Authority Boundary = Federation Boundary
CON-2     Equivalent Understanding
TR-LAYER-1  Layered Trust (Authority Trust / Use Trust)
TR-1..TR-4  Trust Requires Provenance; Authority Provenance
            Model; Trust Local / Provenance Federated;
            Verify Provenance → Establish Trust
FR-CAN-1  Canonical Failure Registry (FF-1 .. FF-10)
OC-01 / OC-01A / OC-01B
CRI-1     RESOLVED (AD-PRR-01-01 §2) — authority remains
          local; resolution consults authority
```

## Ratified ADR Doctrine (Closed)

```text
ADR-0151  Registry Identity Model
          Identity = { namespace, name, version }
          Canonical form: namespace/name@version

ADR-0152  Registry Addressability Model
          O-4   Authority-Anchored Layered Addressability
          L1 Identity / L2 Reference / L3 Locator /
             L4 Discovery Expression
          Identity-first URI resolution (determination §10)
          Authority Designation = canonical locator anchor
          Locator failures classified through FR-CAN-1;
          typed; fail closed
          Discovery Expression ≠ Locator
          Fabric Scope ≠ Authority Designation
```

Commission §8 binding constraint: ADR-RES-01 treats the identity tuple
and the four-layer addressability model as fixed inputs. Version
selection, regime semantics and failure behaviour are in scope; locator
failure *classification* (ADR-0152 determination §12) is fixed and is
preserved, not reclassified.

## Adoption Record

```text
ARM-01        ADR Readiness Matrix
              (Resolution: READY, P1, Wave 1)
D-ADR-1       adr-catalogue-01.md (ADOPTED;
              ADR-RES-01 entry §scope/open questions)
AD-PRR-01-01  Reconciliation Ruling
              (ED-30 residuals routed here; §5;
              CRI-1 resolved §2; Stream A finding
              silent fallback "must resolve in
              INV-2's favour")
```

---

# 3. Governing Question

The commission's governing question is:

```text
What transforms an identity
or locator into a committed,
usable resolution result?
```

Explicitly NOT:

```text
What is a registry identity?
```

(ADR-0151 ratified.)

```text
How is identity referenced
and located?
```

(ADR-0152 ratified.)

The commission's mandatory questions are:

```text
RQ-1  Resolution Responsibility — what performs resolution;
      what merely contributes? Explicitly evaluate
      Resolution Layer / Authority Domain / Discovery
      Layer / Registry Entrypoint / Selection Surface
RQ-2  Resolution Context — how chosen, constrained; how
      authority designation participates; local vs
      federated resolution
RQ-3  Resolution Regimes — evaluate all identified regime
      variants: version-specific, latest, bounded,
      policy-constrained, federated
RQ-4  Version Selection — valid selection; ambiguity;
      version absence; explicit disposal of RR-03 and RC-04
RQ-5  Silent Fallback — permitted or not; explicit
      determination of RC-05; consistency with INV-2,
      OC-01B, FR-CAN-1
RQ-6  Selection Boundary — where discovery ends and
      resolution begins; how candidate sets become
      committed results
RQ-7  Failure Semantics — failures belonging to Discovery /
      Resolution / Trust; preserve ADR-0152 failure taxonomy
RQ-8  Federated Resolution — behaviour when authority,
      visibility, discovery, resolution cross boundaries;
      consistent with FED-4, DIS-5, ADR-0152
```

Commission §7 requires explicit review of:

```text
RR-03   Resolution Regimes
RC-04   Regime Consistency
RC-05   Silent Fallback
Version Selection
Contextual Resolution
```

and all routed PRR-01 resolution residuals.

---

# 4. Resolution Doctrine Summary

This section states what adopted doctrine already says about
resolution, as discovery context. No position is adopted.

## 4.1 The Vocabulary Doctrine (E-2)

ADR-0099 (Registry Vocabulary, `docs/adr/ADR-0099-*.md`, Definitions 2
and 3) establishes the process-sense vocabulary:

```text
Resolution  identity-then-validate plus enforcement
            pipeline; NOT discovery (discovery precedes
            identity); NOT selection (domain-side choice
            among candidates)
Selection   the domain engine's choice among candidates
            under a recorded, deterministic policy
```

ADR-0099 further defines filtering, ranking, freezing and replay as
selection-layer mechanics.

ADR-0104 (Candidate Lifecycle) makes Candidate, Candidate Set,
Selection, Resolution, Admission and Outcome first-class, and fixes
their consumption ordering:

```text
NR-2  Selection consumes Candidate Sets
NR-3  Resolution consumes Selection outcomes
```

ADR-0104 also treats failures as first-class and forbids synthesis of
registry outcomes (§11.5).

ADR-0126 (Discovery Model) establishes Discovery as Candidate
Knowledge Construction whose results are reference-based candidate
sets (DD-6, Determination 3), flowing through the canonical pipeline:

```text
Governance Filter
↓
Collection Filter
↓
Discovery
↓
Candidate Set
↓
Understanding Input
```

fail-closed throughout.

**Vocabulary layering note (recorded, not resolved here):** ADR-0104
uses "Resolution" in a stage-sense (a lifecycle stage consuming
Selection outcomes) while ADR-0099 defines Resolution in a
process-sense (identity-then-validate plus enforcement). Neither ADR
is reopened; the Resolution Model ADR must state the relationship as
explicit vocabulary layering, and the determination belongs to the
Authority.

## 4.2 The Exercise-Chain Doctrine (E-4)

RA-API:4 adopted INV-2 and INV-4 as standing doctrine (recorded in
`.fugue/history/REGISTRY-ARCHITECTURE/RA-API-4/session-log.md` §3
work item 3, D-13; submission review §4 L111-131; closure TO-A6/TO-A7
L179-182; programme-history closure §8):

```text
INV-2  Seven-Gate Exercise Chain
       Participation
       → Resolution
       → Type Match
       → Capability Declaration
       → Compatibility
       → Trust At Use
       → Access
       Invocation permitted exactly when all gates
       pass at that moment of use; trust and access
       re-evaluated per use; failures are conditions,
       not records; fail-closed

INV-4  Discovery Yields Candidates
       Discover → Bind → Resolve → Validate → Invoke
       Discovery selects candidates (fail-closed,
       filter-set model); invocation begins after
       validation; boundary = the validated reference;
       the consumer never "discovers authoritative
       state" — it discovers, binds, resolves,
       validates, invokes
```

Resolution therefore appears in adopted doctrine in two positions:
as a gate within the exercise chain (INV-2) and as a step between
Bind and Validate (INV-4). Both positions are settled; the Resolution
Model ADR must define what the Resolution step *does*, not where it
sits.

## 4.3 The Federation And Trust Doctrine (E-4)

```text
TR-LAYER-1  Trust is layered. Authority Trust (may this
            authority be accepted?) is established through
            TR-1..TR-4 upstream of the exercise chain.
            Use Trust (may this capability be used?) is
            established through INV-2 at the moment of use.
            (RA-FED:5 RF-2 Reconciliation Memorandum
            §§6-8; AD-RA-FED-5-CLOSURE-01 §9)

DIS-3       Resolution creates authority access.
DIS-5       Federation may expose visibility without
            transferring authority or authoritative state.
FED-4       Authority boundary = federation boundary.
CRI-1       Authority remains local; authoritative declared
            state remains authoritative at source; resolution
            consults authority. (AD-PRR-01-01 §2)
```

The integrated federation flow adopted at RA-FED:5 closure places
Verify Provenance → Authority Trust upstream of Type Match and Use
Trust, and preserves INV-2 (AD-RA-FED-5-CLOSURE-01 §10).

## 4.4 The Addressability Boundary Inputs (E-5)

ADR-0152 (AD-ADR-ADDR-01-SUBMISSION-01) contributes four boundary
constraints that ADR-RES-01 inherits:

```text
B-1  Identity-first resolution: resolution determines
     routing, determines authority, extracts identity,
     consults authority, continues under resolution
     doctrine. (determination §10)

B-2  A locator never grants authority; it only designates
     it. (determination §10)

B-3  Locator failures are classified through FR-CAN-1;
     typed; fail closed; no additional locator failure
     classes. (determination §12)

B-4  Discovery Expression ≠ Locator; determinism of intent
     distinguishes them. (determination §15)
```

Commission RQ-2 and RQ-6 inherit these constraints directly.

## 4.5 The Compatibility And Trust Inputs (E-4, E-2)

```text
CMP-2  Declared-Policy Compatibility Model: evaluation
       act is use-time, reference-context; policy
       precedence P-1..P-3 with absence → UNKNOWN and
       fail-closed; typed outcomes COMPATIBLE /
       INCOMPATIBLE / UNKNOWN. (RA-API:4 session log §3
       work item 2, D-12)

TR-LAYER-1 / TR-4  Authority Trust is established
       upstream of the exercise chain through provenance
       evaluation. (RF-2 memorandum §8)
```

The catalogue's ADR-RES-01 entry records the CMP-2 interaction as an
open question (see §6.2 K-10). Compatibility failures and trust
failures sit downstream of resolution in the exercise chain; the
boundary between resolution failure and downstream failure is an
RQ-7 concern.

## 4.6 The Failure Doctrine (E-4)

FR-CAN-1 (canonical failure registry, RA-FED:5 RF-1 Reconciliation
Memorandum §3; AD-RA-FED-5-CLOSURE-01 §9) establishes the federation
failure classes most relevant to resolution:

```text
FF-2  Discovery Failure — required candidates
      cannot be obtained
FF-3  Authority Failure — authority cannot be verified;
      authority claims contradict
FF-4  Resolution Failure — authority consultation
      cannot complete
FF-5  Convergence Failure — equivalent understanding
      cannot be reached
FF-6  Compatibility Failure — compatibility evaluation
      returns incompatible
FF-7  Policy Failure — declared policy refuses federation
FF-9  Provenance Failure — required provenance cannot
      be obtained
FF-10 Trust Failure — trust evaluation returns refusal
```

OC-01B and the failure posture (failures are conditions, not records;
fail-closed; loud typed failure — ADR-0151 D-4) are settled.

---

# 5. Resolution Evidence Matrix

## 5.1 Known

```text
K-1   Five resolution regimes observed in the Chorais
      estate (R1 runtime hub, R2 cognition resolver,
      R3 plugin shorthand, R4 abyss, R5 envelope), with
      code locators and regime observations O-1..O-5.
      .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
      registry-reconciliation-03-resolution-analysis.md
      (RR-03) — E-3

K-2   Regime-consistency question recorded as RC-04:
      five regimes, three "latest" semantics, two
      negotiation polarities; routed to the Resolution
      ADR. .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
      registry-reconciliation-06-recommendations.md
      L80-93 — E-3

K-3   Silent-fallback question recorded as RC-05: plugin
      contract loud resolution vs abyss/envelope/lowering
      silent fallbacks; posture undetermined; tension with
      ADR-0144 AF-09 (degrade-or-suspend). Same file
      L95-110 — E-3

K-4   ADR-0099 Definitions 2 and 3: Resolution =
      identity-then-validate + enforcement; Selection =
      domain engine choice under recorded deterministic
      policy. docs/adr/ADR-0099-* — E-2

K-5   ADR-0104 NR-2 / NR-3: Selection consumes Candidate
      Sets; Resolution consumes Selection outcomes;
      failures first-class; §11.5 synthesis forbidden.
      docs/adr/ADR-0104-* — E-2

K-6   ADR-0126 DD-6 and Determination 3: discovery results
      are reference-based candidate sets; canonical
      discovery pipeline; fail-closed. docs/adr/ADR-0126-* — E-2

K-7   INV-2 seven-gate chain and INV-4 discovery boundary
      ADOPTED as standing doctrine. .fugue/history/
      REGISTRY-ARCHITECTURE/RA-API-4/session-log.md §3/§4/§5;
      .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
      AUTHORITY-AD-RA-API-4-CLOSURE-01.md §8 — E-4

K-8   ED-30 RIA-08 / RIA-09: ratified doctrine already
      points to layered resolution — identity resolution to
      owner, location resolution to locators, candidate
      narrowing to discovery, fail-closed; unowned residue =
      formal boundary/handoff between layers and
      contextual-resolution scope. .fugue/future/
      ED-30-registry-identity-addressability-resolution-
      semantics.md; .fugue/history/ECOS-ecosystem-expansion/
      ECOS-F/platform-decisions/
      registry-identity-addressability-pre-concern-analysis-
      2026-11.md §RIA-08 (L537+), Resolution Assessment
      (L846-856); routed to ADR-RES-01 by AD-PRR-01-01 §5 — E-3, E-5

K-9   FR-CAN-1 canonical failure registry FF-1..FF-10
      adopted as standing federation doctrine; D-16 and
      D-17 interpreted through it. RA-FED:5 RF-1
      Reconciliation Memorandum §3-4; AD-RA-FED-5-CLOSURE-01
      §9 — E-4

K-10  Catalogue ADR-RES-01 entry: scope (authority
      consultation at source per DIS-3/DIS-8; regime
      taxonomy reconciliation; negotiation polarity to ONE
      doctrine-consistent posture; silent fallback
      ELIMINATED in favour of INV-2 conditions-not-records +
      OC-01B; contextual-resolution scope per ED-30 residual),
      open questions incl. CMP-2 interaction, and the
      inference that RegistryHub overlay tests will require
      rework. .fugue/history/REGISTRY-ARCHITECTURE/
      RA-ADR-1/adr-catalogue-01.md L344-424 — E-5

K-11  ADR-0096 byte-identity / freeze doctrine exists at the
      selection layer; replay equality consumes whatever
      identity and selection freeze into execution context.
      docs/adr/ADR-0096-*; D3 blast-radius record
      (.fugue/history/ECOS-ecosystem-expansion/ECOS-E-
      PREPARATORY-EVIDENCE-REVIEW/D3-BLAST-RADIUS-MATRIX.md
      P2 hidden coupling) — E-2, E-3

K-12  CMP-2 declared-policy compatibility model with
      precedence P-1..P-3, absence → UNKNOWN, fail-closed.
      .fugue/history/REGISTRY-ARCHITECTURE/RA-API-4/
      session-log.md §3 work item 2 — E-4

K-13  TR-LAYER-1 layered trust with TR-4 extending
      federation architecture upstream of INV-2; integrated
      flow places Verify Provenance → Authority Trust
      before Type Match → Use Trust. RA-FED:5 RF-2
      Reconciliation Memorandum §§5-11; AD-RA-FED-5-CLOSURE-01
      §9-10 — E-4

K-14  CRI-1 resolved: authority remains local; resolution
      consults authority. AD-PRR-01-01 §2 — E-5

K-15  Implementation surfaces: hub accessor pipeline
      (chorais/chorais/execution/hub.py L377-417; exact-key
      get_entry L388-404, synthesis forbidden per ADR-0104
      §11.5); base registry name@version lookup with semver
      variants (chorais/chorais/.../base_registry.py L294+);
      typed per-family registry errors
      (chorais/chorais/.../registry_errors.py) — E-1

K-16  Hub performs no candidate expansion; all expansion
      (version-candidate generation incl. x.y prefix forms)
      lives in resolver-side code (cognition resolver
      expansion+ordering, resolve.py L44-111, L297-325).
      RR-03 observation O-4 — E-3

K-17  PRR-01 Stream A records the silent-fallback conflict
      as "must resolve in INV-2's favour"; Stream D table
      carries the same routing. .fugue/history/
      REGISTRY-ARCHITECTURE/PRR-01/prr-01-findings-v1.md
      L354-362, L623-633 — E-5

K-18  ED-33 (AP-M / INV-2 precedence-overlay reconciliation)
      is a separate commissioned activity — AD-PRR-01-01 §8:
      explicit authority reconciliation required, no silent
      migration. .fugue/future/future-concern-register.md
      ED-33 (L886-908) — E-5
```

## 5.2 Unknown

```text
U-1   Whether one canonical regime set can absorb all five
      observed regimes without introducing new semantics,
      or whether regimes are legitimately
      implementation-class projections. Undetermined —
      this is the RC-04 question (K-2).

U-2   The canonical "latest" semantics. Three distinct
      semantics observed (R2 ordering, R4 registered-max,
      R5 max-of-available); none is adopted by doctrine.
      Undetermined — RQ-3/RQ-4.

U-3   The canonical negotiation polarity. Min-based
      (abyss, unvalidated) vs max-based (envelope semver,
      major-mismatch fails) observed; no doctrine selects.
      Undetermined — RQ-4. Note CMP-2 interaction
      (K-12, K-10) is itself partially open.

U-4   Whether contextual resolution (ED-30 residual,
      K-8) is architectural doctrine or
      implementation-class projection. Undetermined.

U-5   Exact resolution outcome semantics under federation
      when authority designation is present but authority
      consultation fails across a boundary — partially
      constrained by FED-4/DIS-5/CRI-1 (K-13, K-14) but
      outcome/failure mapping undetermined — RQ-8.

U-6   Whether the Resolution stage-sense (ADR-0104) and
      process-sense (ADR-0099) require a formal layering
      determination or can be unified. Undetermined —
      flagged in §4.1.

U-7   RegistryHub precedence-overlay mechanics (ED-33,
      K-18) — explicitly out of ADR-RES-01 scope; recorded
      as a boundary constraint only.
```

## 5.3 Assumed

```text
A-1   That the five regimes recorded in RR-03 are exhaustive
      of the Chorais estate at recording time. Provenance:
      RR-03 scope statement; inference — E-3.

A-2   That code locators cited in the ECOS-F reconciliation
      records remain accurate at consumption time.
      Provenance: consumed by reference per evidence-class
      discipline — E-3.

A-3   That ADR-RES-02 (AP-M / INV-2 reconciliation) follows
      ADR-RES-01 in Wave 1, per the adopted catalogue wave
      structure and AD-RA-ADR-1-SUBMISSION-01 §7-8 — E-5.

A-4   That version-selection semantics are in ADR-RES-01
      scope and not preempted by any settled doctrine.
      Provenance: commission §5 RQ-4 — E-5.
```

---

# 6. RR-03 Review

**Record:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/registry-reconciliation-03-resolution-analysis.md` (E-3)

RR-03 analysed resolution across the Chorais estate and recorded five
observed regimes. Its content is consumed by reference; this section
restates only what the Resolution Model ADR must account for.

## 6.1 The Five Observed Regimes

```text
R1  Runtime hub — exact-key lookup; no expansion;
    synthesis forbidden (ADR-0104 §11.5)
    hub.py get_entry L388-404

R2  Cognition resolver — expansion + ordering;
    version-candidate expansion incl. prefix x.y forms
    resolve.py L44-111, L297-325

R3  Plugin shorthand — loud resolution;
    ShorthandResolutionError "no silent default"
    plugin_identity_contract.py L179-205, L79-84

R4  Abyss — unversioned → registered max, defaulting
    to 1 for never-registered (silent); version supplied
    used as-is with no validation; negotiation min-based,
    unvalidated (versioning.py L188-195,
    natos/abyss.py L418-470)

R5  Envelope — silent fallback (unavailable → default;
    default → max of available) + semver schema with
    max-based polarity ("newer is preferred"; differing
    majors FAIL)
```

## 6.2 The Regime Observations

```text
O-1  Five regimes; three distinct "latest" semantics.
O-2  Two negotiation polarities (min-based vs max-based).
O-3  Loud vs silent postures coexist.
O-4  The hub performs no expansion; all expansion lives
     in resolver-side code.
O-5  Tension with ADR-0144 AF-09 (degrade-or-suspend):
     silent fallback paths and degradation semantics
     have never been reconciled.
```

## 6.3 Discovery Reading

RR-03 is evidence, not doctrine. The Resolution Model ADR must
account for all five regimes and observations O-1..O-5; the R4
never-registered default-to-1 behaviour and the R5
default→max-of-available behaviour are distinct silent-fallback
instances and must not be collapsed into one undifferentiated
finding. No position is adopted here.

---

# 7. RC-04 Review

**Record:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/registry-reconciliation-06-recommendations.md` L80-93 (E-3)

RC-04 records the regime-consistency divergence:

```text
Five resolution regimes
Three "latest" semantics
Two negotiation polarities
Route: Resolution ADR
```

The recommendation record routes regime reconciliation to the
Resolution ADR without proposing a posture. The catalogue's
ADR-RES-01 entry (K-10) carries the question forward, adding the
CMP-2 interaction: negotiation polarity and compatibility evaluation
share the reference-context and both engage declared policy, and the
catalogue lists CMP-2 interaction as an open question.

The ADR must therefore disposition:

```text
Regime taxonomy  — canonical regime set vs
                   implementation-class projections
Latest semantics — one canonical meaning
Polarity         — one doctrine-consistent posture,
                   derived from doctrine (identity freeze,
                   determinism, CON-2), not merely selected
```

No position is adopted here.

---

# 8. RC-05 Review

**Record:** `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/registry-reconciliation-06-recommendations.md` L95-110 (E-3)

RC-05 records the silent-fallback divergence:

```text
Loud   plugin shorthand contract — resolution failure
       is a typed error; "no silent default"
Silent abyss default-to-1 for never-registered objects;
       version supplied used as-is unvalidated
Silent envelope fallback (unavailable → default;
       default → max of available)
Silent semver None-vs-max behaviours
```

Posture undetermined at recording ("Identification only — no posture
proposed"); tension recorded against ADR-0144 AF-09
(degrade-or-suspend).

Subsequent adopted doctrine has since narrowed the space:

```text
INV-2   failures are conditions, not records;
        fail-closed; all seven gates must pass at
        the moment of use (K-7)
OC-01B  failure posture doctrine (K-9, §4.6)
FR-CAN-1 typed failure registry (K-9)
PRR-01  Stream A: the conflict "must resolve in
        INV-2's favour" (K-17)
Catalogue: silent fallback ELIMINATED in favour of
        INV-2 conditions-not-records + OC-01B (K-10)
```

RC-05 therefore enters this ADR with a strongly signalled direction,
but the determination remains an Authority act; the ADR recommends,
the Authority disposes (commission §5 RQ-5; §9 AC-RES-6). The
distinct silent-fallback instances identified in §6.3 must each be
accounted for. No position is adopted here.

---

# 9. Contextual Resolution And ED-30 Residual

ED-30 RIA-08/RIA-09 (K-8) recorded that ratified doctrine already
points to layered resolution and identified the unowned residue as:

```text
the formal boundary/handoff between
identity resolution, location resolution
and candidate narrowing layers

and

contextual-resolution scope
```

PRR-01 routed this residue to ADR-RES-01 (AD-PRR-01-01 §5). The
catalogue carries contextual resolution into ADR-RES-01 scope
explicitly (K-10). The ADR must determine whether contextual
resolution is architectural (a resolution-context model) or
implementation-class, consistent with ADR-0152's resolution-context
constraints (B-1, B-2). No position is adopted here.

---

# 10. Related ADRs

```text
ADR-0151  Registry Identity Model — binding input;
          identity tuple fixed
ADR-0152  Registry Addressability Model — binding input;
          layering, authority designation, locator
          failure classification, discovery boundary fixed
ADR-0099  Registry Vocabulary — Resolution/Selection
          process-sense definitions (vocabulary layering
          to be stated, not reopened)
ADR-0104  Candidate Lifecycle — stage-sense Resolution;
          NR-2/NR-3 consumption ordering; §11.5
          synthesis prohibition
ADR-0126  Discovery Model — Candidate Knowledge
          Construction; candidate sets; fail-closed
ADR-0096  Freeze/replay doctrine — selection-layer
          freezing; replay equality interaction
ADR-0144  AF-09 degrade-or-suspend — recorded tension
          with silent fallback (RC-05)
```

---

# 11. Dependencies

```text
Depends on:
  ADR-RES-01-COMMISSION-01 (active commission)
  ADR-0151, ADR-0152 (ratified; binding)
  ADR-0099, ADR-0104, ADR-0126, ADR-0096 (settled
    vocabulary/lifecycle/discovery/freeze doctrine)
  INV-2, INV-4, DIS-3, DIS-5, DIS-8, FED-1, FED-4,
    CON-2, TR-LAYER-1, TR-1..TR-4, CMP-2, FR-CAN-1,
    OC-01B, CRI-1 (adopted programme doctrine)
  RR-03, RC-04, RC-05, ED-30 residuals (routed inputs)

Blocks:
  ADR-RES-02 (AP-M / INV-2 reconciliation) — sets the
    resolution model ADR-RES-02 reconciles against;
    does not decide overlay mechanics here (ED-33,
    K-18)
  Wave 2 ADR-FED-01 / ADR-DISC-01 / ADR-TRUST-01 —
    federated resolution model is a dependency surface
  CRI-LT-1 Stage 1-3 — resolution conformance evidence
```

---

# 12. Blocked By

```text
Nothing. Wave 1 position confirmed by AD-RA-ADR-1-
SUBMISSION-01 §7 (ADR-RES-02 confirmed in Wave 1 does
not reorder ADR-RES-01; catalogue sequencing stands).
```

---

# 13. Governance References

```text
ADR-RES-01-COMMISSION-01
AD-RA-ADR-1-SUBMISSION-01
AD-RA-ADR-1-CLOSURE-01
AD-PRR-01-01
AD-RA-FED-5-CLOSURE-01
RA-FED:5-RF-1-RF-2-RECONCILIATION-01
D-ADR-1 (adr-catalogue-01.md)
ARM-01
```

---

# 14. Evidence References

```text
E-1  chorais/chorais/execution/hub.py L377-417
     chorais/chorais/.../base_registry.py L294+
     chorais/chorais/.../registry_errors.py
E-2  docs/adr/ADR-0099-*
     docs/adr/ADR-0096-*
     docs/adr/ADR-0104-*
     docs/adr/ADR-0126-*
     docs/adr/ADR-0144-*
E-3  .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
       registry-reconciliation-03-resolution-analysis.md
     .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
       registry-reconciliation-06-recommendations.md
     .fugue/history/ECOS-ecosystem-expansion/ECOS-F/
       platform-decisions/registry-identity-addressability-
       pre-concern-analysis-2026-11.md
     .fugue/history/ECOS-ecosystem-expansion/ECOS-E-
       PREPARATORY-EVIDENCE-REVIEW/D3-BLAST-RADIUS-MATRIX.md
E-4  .fugue/history/REGISTRY-ARCHITECTURE/RA-API-4/
       session-log.md §3-§5
     .fugue/history/REGISTRY-ARCHITECTURE/programme-history/
       AUTHORITY-AD-RA-API-4-CLOSURE-01.md §8
     .fugue/history/REGISTRY-ARCHITECTURE/PRR-01/
       prr-01-findings-v1.md
E-5  .fugue/future/ED-30-registry-identity-addressability-
       resolution-semantics.md
     .fugue/future/future-concern-register.md (ED-33)
     .fugue/history/REGISTRY-ARCHITECTURE/RA-ADR-1/
       adr-catalogue-01.md
     Authority instruments (commissions and
       determinations cited per section)
```

---

# 15. Sources Examined

```text
docs/adr/            ADR-0099, ADR-0096, ADR-0104,
                     ADR-0126, ADR-0144, ADR-0151,
                     ADR-0152
docs/adr/README.md   index (corpus verification)
.fugue/history/
  REGISTRY-ARCHITECTURE/
    RA-API-4/session-log.md
    RA-ADR-1/adr-catalogue-01.md
    PRR-01/prr-01-findings-v1.md
    programme-history/AUTHORITY-AD-RA-API-4-*.md
  ECOS-ecosystem-expansion/ECOS-F/
    registry-reconciliation-03-resolution-analysis.md
    registry-reconciliation-06-recommendations.md
    platform-decisions/registry-identity-addressability-
      pre-concern-analysis-2026-11.md
  ECOS-ecosystem-expansion/ECOS-E-PREPARATORY-
    EVIDENCE-REVIEW/D3-BLAST-RADIUS-MATRIX.md
.fugue/future/
  ED-30-registry-identity-addressability-resolution-
    semantics.md
  future-concern-register.md (ED-33)
chorais/chorais/execution/hub.py
chorais/chorais/.../base_registry.py
chorais/chorais/.../registry_errors.py
```

---

# 16. Interim Determinations

None. This package adopts no position on any open question. All
determinations — regime taxonomy, latest semantics, negotiation
polarity, silent fallback (RC-05), contextual resolution scope,
vocabulary layering, federated resolution semantics — remain
recommendation material for the analysis package (D-RES-2) and
Authority material for the candidate ADR (D-RES-3) and its
submission review.

---

# 17. Authority Observation

Discovery is complete for the Registry Resolution Model. The
evidence base is sufficient to proceed to analysis: the five
observed regimes, the RC-04 and RC-05 questions, the ED-30
contextual-resolution residue, and the settled doctrine
boundaries are all cited and classified. No doctrine has been
reopened and no implementation has been authorised.

The Authority may direct analysis to commence, or redirect.
