# Registry Compatibility Model — v1

```text
Artefact:     D-12 — registry-compatibility-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-API:4 — Registry API Architecture
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-API:4 §14)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-API:4 (AQ-4; §4 Compatibility Evaluation Rules)
              AD-RA-REL-3-CLOSURE-01 / AD-RA-TAX-2-CLOSURE-01 / AD-RA-CORE-1-CLOSURE-01
              TM-1 / FM-7 / TY-8 / RL-M / RF-2 / AD-1 (all ADOPTED)
              registry-core-v1.md (C-7 G-1..G-6) / registry-object-v1.md (OP-6)
              registry-taxonomy-v1.md (CP-1..CP-3 — the routed rule-content concern)
              registry-relationship-model-v1.md (RL-5-2, RL-6)
              registry-capability-model-v1.md (D-11, companion)
              registry-architecture-corpus-review-v1.md (T-8, G-11, ADR-0006, ADR-0102, sutarti rule)
Authority-recorded deferrals: CRI-1 (Registry Locality & Resolution), CRI-2 (Lattice Validation) — RECORDED, DEFERRED
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA]` | Restates ratified RA-CORE:1 / RA-TAX:2 / RA-REL:3 doctrine. Cited, not re-derived |
| `[R]` | Recovered corpus finding from the Authoritative Input Set v1 |
| `[F]` | New formalisation of RA-API:4 — requires Authority review acceptance |
| `[E]` | Direct corpus evidence citation |
| `[O]` | Open item / routed concern |

---

## 1. Purpose and Settled Position

D-12 resolves the routed compatibility concern (AQ-4) — carried from
RA-TAX:2 (CP-2/CP-3, T-8) and RA-REL:3 (RL-6) — and discharges
AC-API-2. It specifies the compatibility **evaluation act**, its
**rule framework**, its **inputs**, and its **routing**, resolving the
T-8 divergence and the G-11 Capability/Plugin/ADR-0006/sutarti
interaction.

Settled inputs, not reopened `[RA]`:

```text
CP-1    Compatibility lives in three layers:
        DECLARED at the Object — compatibility semantics
        are declared Object state (OP-6)
        INTERPRETED at the Type — what compatibility MEANS
        for a record class is read against the declared
        Contract; the Contract is the record-class
        definition
        EVALUATED as Relationship — use-time, reference-
        context act (RL-6)
CP-2    The taxonomy owns the PLACEMENT, never any RULE
CP-3    Rule content and selection routed to RA-API:4 (EP-7);
        capability-vs-plugin interaction recorded as open
        space landing in the RA-API:4 estate
RL-5-2  A resolved Reference is valid when the target's
        declared Contract satisfies the Reference's
        ContractType; failure loud and typed
RL-6    Compatibility evaluation is a use-time,
        reference-context act against the target's
        declared policy interpreted through its Contract,
        in the referencing context's requirements
C-7     G-1 loud typed failure; G-2 fail-closed; G-3
        availability may degrade; G-5 trust at use
```

---

## 2. Evidence Survey

### 2.1 The divergence to reconcile `[E]`

```text
T-8   Compatibility semantics divergence — the canonical
      CompatibilityPolicy (de facto authoritative, ADR-0006-
      grounded) vs the sutarti same-major/minor≥ rule
      (implementation-observed); Capability-vs-Plugin-vs-
      ADR-0006 interaction open per ADR-0102 (×3 reaffirmation
      of deprecation semantics).

G-11  Compatibility model interaction (Capability / Plugin /
      ADR-0006 / sutarti rule) unresolved — destination D-2,
      RA-API:4. This tranche is that destination.
```

### 2.2 What the corpus actually contains `[E]`

```text
1. ADR-0006 (semver, compatibility) — REAFFIRMED core in the
   corpus review; "Modified where interacting" only at its
   boundaries.

2. Canonical CompatibilityPolicy — de facto authoritative
   declared policy on RegistryEntry projections.

3. Sutarti same-major/minor≥ rule — implementation-observed
   resolution behaviour inside one implementation estate.

4. ADR-0102 — reaffirms deprecation semantics ×3; the open
   part is the Capability-vs-Plugin INTERACTION, not
   deprecation itself.

5. OP-6 — the ratified optional Object property: declared
   compatibility semantics.

6. No second compatibility framework, no compatibility
   service, no compatibility protocol anywhere in the corpus.
```

### 2.3 Reading

The pattern repeats: what looks like two competing rules is one
declared policy and one implementation projection of it — exactly as
T-7 proved to be vocabulary divergence over one classification
partition, not taxonomy divergence `[RA: WF-TY8 posture]`.

---

## 3. CMP-1 — The Compatibility Evaluation Act `[F]`

Restated and extended from RL-6 (this is the RA-API:4 development of
the "Evaluated" layer):

```text
CMP-1-1  Compatibility evaluation is a USE-TIME,
         REFERENCE-CONTEXT ACT. It occurs when a declared
         Reference is resolved and used — never as stored
         state, never as precomputation, never at
         classification time. [RA: RL-6, extended]

CMP-1-2  The evaluation reads:

           a. the TARGET's declared compatibility
              policy (OP-6);
           b. the TARGET's declared Contract — the
              record-class definition against which
              the policy is intelligible (CP-1
              INTERPRETED layer; TY-D9);
           c. the REFERENCING context's requirements —
              expressed by the Reference's ContractType
              expectation (O-5, RL-5-2) and the
              referencing Object's own declared state;
           d. the USE-TIME context — trust is evaluated
              at use and never cached (G-5).

CMP-1-3  The evaluation produces one of three typed
         outcomes (CMP-2-4); it never fabricates a
         compatible result (G-1, G-4).

CMP-1-4  Transport performs no compatibility evaluation.
         Routing is not deciding (RD-9); evaluation
         belongs to the validation act at the point of
         use. [F, from RA: AH-3]
```

---

## 4. CMP-2 — The Compatibility Rule Framework `[F]`, resolving AQ-4

```text
CMP-2-1  THE DECLARED-POLICY MODEL.
         [F]

         Compatibility rule content is DECLARED per
         record-class, through the Object's declared
         compatibility policy (OP-6), interpreted
         against the record-class's Contract. The
         Registry architecture fixes the EVALUATION
         FRAMEWORK — inputs, evaluation point, outcome
         classes, failure posture — and standardises
         HOW declared policies are read. It does not
         author policy content.

         Rationale: the only ratified home for
         compatibility semantics is the declared policy
         (OP-6, CP-1 DECLARED). Both divergent corpus
         artefacts are consistent with this model — see
         CMP-3.

CMP-2-2  Evaluation inputs (normative):

           I-1  Target's declared compatibility policy
                (OP-6). Present → it governs.
           I-2  Target's declared Contract (record-class
                meaning; CP-1 INTERPRETED).
           I-3  Reference expectation (ContractType +
                RecordId; exact-version per RF-2).
           I-4  Referencing side's declared requirements.
           I-5  Use-time context (trust at use, G-5).

         No other inputs exist architecturally. Locator
         state, runtime placement, transport and node
         count are never compatibility inputs (IP-4,
         RD-9; CRI-1 locality-neutral posture).

CMP-2-3  Policy precedence and default posture:

           P-1  A declared policy (I-1) governs the
                evaluation for that interaction.
           P-2  Where the declared policy defers to the
                record-class's Contract semantics, the
                Contract reading governs (CP-1
                INTERPRETED).
           P-3  Where NO policy is declared, the outcome
                is UNKNOWN, and UNKNOWN fails closed
                (G-2): uncertainty never constitutes
                compatibility. Absence of a policy is
                reported as absence (G-4), never filled
                with a default rule.

CMP-2-4  Typed outcome classes:

           COMPATIBLE     the declared policy, read
                          against the Contract, admits
                          the interaction.
           INCOMPATIBLE   the declared policy, read
                          against the Contract, refuses
                          the interaction — loud, typed
                          failure (G-1).
           UNKNOWN        no applicable declared policy;
                          fails closed (CMP-2-3 P-3).

         No outcome is ever silently defaulted, cached
         as authorisation state, or fabricated (G-1,
         G-4, G-5).

CMP-2-5  Reference validation and compatibility are
         sequential gates in one validation act:
         ContractType match first (RL-5-2), then
         compatibility evaluation (CMP-1). A reference
         that fails type-match never reaches
         compatibility evaluation. Failure at either
         gate is loud and typed (G-1).
```

---

## 5. CMP-3 — T-8 and G-11 Resolved `[F]`

```text
CMP-3-1  T-8 (canonical CompatibilityPolicy vs sutarti
         same-major/minor≥) is DECLARATION DIVERGENCE,
         not architecture divergence.
         [F]

         Under the declared-policy model, the sutarti
         same-major/minor≥ behaviour is an implementation
         projection of a declared CompatibilityPolicy
         instance — one estate's declared policy, realised
         in code, exactly as the claim envelope is a
         projection of OP-1..OP-6. The canonical
         CompatibilityPolicy is the de-facto declared
         form. They are two surfaces over one model. No
         second compatibility doctrine exists; none is
         created.

CMP-3-2  ADR-0006 (semver) stands REAFFIRMED as the
         evidenced policy vocabulary.
         [F, from R]

         Semver semantics enter the framework the same
         way every other policy does: as declared policy
         content (OP-6) on records whose Contract gives
         the semantics meaning. The architecture adopts
         no version scheme of its own.

CMP-3-3  G-11 (Capability / Plugin / ADR-0006 / sutarti
         interaction) is resolved by allocation:
         [F]

           Capability compatibility — capabilities are
           declared properties (D-11 CAP-1); an
           interaction exercised through a capability is
           validated by the one framework: type-match
           (RL-5-2) then compatibility against the
           declaring Object's declared policy. No
           separate capability-compatibility doctrine.

           Plugin compatibility — plugins are
           implementation-class (D-11 CAP-2-2). Plugin
           versioning and deprecation remain
           implementation posture; ADR-0102's ×3-
           reaffirmed deprecation semantics stand as
           implementation-consistent with declared
           policy. Where an implementation surfaces
           plugin-version state into a declared policy
           (OP-6), that policy is evaluated by this
           framework like any other. Registry
           access as exposure mechanism stands as
           recorded (positions OPEN, unchanged).

           ADR-0006 / sutarti — resolved by CMP-3-1.

CMP-3-4  The compatibility rule question raised by
         CP-3 ("rule content and selection") is hereby
         ANSWERED AT ARCHITECTURE LEVEL: content is
         declared per record-class (CMP-2-1); selection
         is use-time evaluation under CMP-2. No
         central rule registry, no compatibility
         authority, no default rule set is created.
         [F]
```

---

## 6. CMP-4 — Routing Table Update `[F]`, superseding the open rows of CP-3

| Concern | Prior state (CP-3) | Now |
|---|---|---|
| Where compatibility architecturally lives | RESOLVED — CP-1 | Unchanged `[RA]` |
| Compatibility rule content and selection | Routed → RA-API:4 | **RESOLVED — CMP-2 (declared-policy model)** `[F]` |
| Between-object evaluation semantics | Routed → RA-REL:3 | **RESOLVED — RL-6 (RA-REL:3) + CMP-1 (developed here)** `[F]` |
| Capability-vs-Plugin interaction (ADR-0102) | Unchanged open space | **RESOLVED — CMP-3-3 (allocation; plugins implementation-class)** `[F]` |
| Distributed-tier compatibility posture | Out of scope (T-12 boundary) | Unchanged — FCQR `[RA]` |

---

## 7. CMP-5 — Failure Integration `[F]`

Compatibility failures enter the invocation failure taxonomy of D-13
(INV-3) as a distinct typed class:

```text
Compatibility Failure — a resolved, type-valid reference
was refused by the target's declared policy read against
its Contract (outcome INCOMPATIBLE), or no applicable
policy existed (outcome UNKNOWN, failed closed).

Never silent, never defaulted, never cached as
authorisation state (G-1, G-4, G-5). Degraded-availability
outcomes (G-3) carry identifying metadata and never relax
the fail-closed posture.
```

---

## 8. Boundaries `[F]`

```text
CMP-B1  No policy content is authored by the architecture;
        the declared-policy model standardises evaluation,
        not authorship.
CMP-B2  No compatibility service, registry, protocol or
        central rule store is created.
CMP-B3  No default compatibility rule exists; absence of
        declared policy is UNKNOWN, failed closed.
CMP-B4  No transport or fabric ever evaluates compatibility
        (RD-9).
CMP-B5  Distributed-tier posture remains out of scope (T-12;
        FCQR).
CMP-B6  TM-1, FM-7, TY-8, RL-M, RF-2, AD-1, CP-1..CP-2 are
        not reopened; CP-3's routed rows are resolved, its
        resolved rows untouched.
CMP-B7  Federation-facing compatibility propagation remains
        RA-FED:5.
```

---

## 9. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-API-2 compatibility rule content determined or routed | §4 (CMP-2: determined — declared-policy model) |
| AC-API-4 validation model determined | §4 CMP-2-5 (sequential gates with RL-5-2) |
| AC-API-5 failure semantics determined | §7 (CMP-5; full taxonomy in D-13) |
| AC-API-7 consistency with Core / Taxonomy / Relationships | §1 settled inputs; CP-1..CP-3 developed, never altered |
| AC-API-8 discover-validate-resolve-exercise from adopted architecture alone | CMP-2 inputs/outcomes are implementation-sufficient posture |

## 10. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| Concrete policy schema/vocabulary (field layout of declared policies) | Implementation-class (cf. canonical CompatibilityPolicy projection) | Implementation estate |
| Distributed-tier compatibility posture | Out of scope (T-12) | FCQR |
| Compatibility propagation across estates | Routed | RA-FED:5 |
| CRI-1 / CRI-2 | RECORDED, DEFERRED | Closure reconciliation framework |

---

```text
END OF ARTEFACT

────────────────────────────────────────────
Status:                  SUBMITTED
Tranche:                 RA-API:4 — Registry API Architecture
Programme:               REGISTRY-ARCHITECTURE
Next authority event:    RA-API:4 Submission Review
Companion deliverables:  D-11 registry-capability-model-v1.md
                         D-13 registry-invocation-model-v1.md
────────────────────────────────────────────
```
