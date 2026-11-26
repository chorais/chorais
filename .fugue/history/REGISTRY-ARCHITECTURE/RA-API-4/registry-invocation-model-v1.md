# Registry Invocation Model — v1

```text
Artefact:     D-13 — registry-invocation-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-API:4 — Registry API Architecture
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-API:4 §14)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-API:4 (AQ-5, AQ-7, AQ-8; §4 Invocation Contracts)
              AD-RA-REL-3-CLOSURE-01 / AD-RA-TAX-2-CLOSURE-01 / AD-RA-CORE-1-CLOSURE-01
              TM-1 / FM-7 / TY-8 / RL-M / RF-2 / AD-1 (all ADOPTED)
              registry-core-v1.md (C-1, C-7 G-1..G-6) / registry-object-v1.md (OP-1..OP-6)
              registry-identity-v1.md (I-1, I-4, I-6, ED-30 note)
              registry-taxonomy-v1.md (CP-1..CP-3) / registry-type-v1.md (TY-D3, TY-D9)
              registry-relationship-model-v1.md (D-8) / registry-reference-model-v1.md (D-9)
              registry-capability-model-v1.md (D-11, companion)
              registry-compatibility-model-v1.md (D-12, companion)
              registry-architecture-corpus-review-v1.md (G-9, AI-23, RD-9, RD-11)
Authority-recorded deferrals: CRI-1 (Registry Locality & Resolution), CRI-2 (Lattice Validation) — RECORDED, DEFERRED
Routed concerns landing in this tranche: G-9 (discovery-expression grammar)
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

D-13 specifies the invocation contract (AQ-5), the validation model
and failure semantics (AQ-7), and the discovery boundary (AQ-8) —
discharging the last routed grammar concern, G-9, at architecture
level.

Settled inputs, not reopened `[RA]`:

```text
AP-M    The Declaration Contract Model (D-11 §6): the
        Registry API is the set of declaration kinds
        every implementation must understand, validate,
        honour and exercise; validation is transport-
        neutral, at use, against declared state
RL-5-2  Reference validation: ContractType match at
        resolution; failure loud and typed
RF-2    RecordId version-pinned; version-agnostic
        selection is Discovery, not Reference
D-9 RF-5  Resolution is a use-time substrate act returning
        authoritative declared state; locality-neutral
D-12    Compatibility: declared-policy model; sequential
        gates after type-match; UNKNOWN fails closed
C-7     G-1 loud typed failure; G-2 fail-closed; G-3
        availability may degrade (with identifying
        metadata, never relaxing fail-closed); G-4
        evidence-true reporting; G-5 trust at use; G-6
        registers never govern
OP-2    Discovery metadata — key, namespace, version,
        author, category filterable attributes
OP-4    Privacy gates — evaluated at access, fail-closed
I-4     Resolution states (Resolved, Archived, Retired,
        Unavailable, AccessDenied, Broken) describe
        locator/resolver condition, never alter identity
I-1     Discovery expressions never conjure identity
AI-23   "Discovery is Query" over identity and declared
        attributes, never payload semantics; fail-closed
RD-9    Fabric routes; fabric does not decide
```

---

## 2. Evidence Survey

```text
1. G-1..G-3 posture is ratified and executed doctrine:
   loud typed failure, fail-closed protection, degraded
   availability with metadata. [RA: C-7; E: DEMO-ALIGNMENT]

2. Resolution states exist as a closed set (I-4); the
   resolution substrate returns authoritative state (D-9
   RF-5-3). [RA]

3. Privacy gates are access-time and fail-closed (OP-4). [RA]

4. The discovery filter set is ratified: key, namespace,
   version, author, category (OP-2; AI-23). [RA]

5. G-9: "Discovery-expression grammar undefined —
   destination RA-API:4." The filter set exists; the
   grammar architecture does not. [E]

6. No invocation, execution, or call concept exists as a
   Registry artefact anywhere in the corpus: no call
   records, no execution registry, no invocation log
   class. Invocation-shaped material is behavioural
   posture only (claim envelope participation projection;
   resolution substrate behaviour). [E, negative survey]
```

---

## 3. INV-1 — What Invocation Is `[F]`, answering AQ-5

```text
Registry Invocation is the exercised use of resolved,
validated declared state of a Registry Object — through
a capability that Object declares (OP-5) — by a
consumer, under the governance contract (C-7).

Invocation is not an architectural act the Registry
performs. It is the consumer-side exercise of declared
state, gated by validation. The Registry's role in
invocation is entirely declarative and evaluative:
it declares what may be exercised and evaluates whether
exercise is valid. Execution itself is implementation.

INV-1-1  Invocation EXPECTATIONS are declared: what the
         declaring Object advertises its exercise to
         require and honour — through its Contract
         (meaning, TY-D3), its capability declarations
         (OP-5), its compatibility policy (OP-6), and
         its privacy gates (OP-4).

INV-1-2  Invocation PRECONDITIONS are the validation
         gate chain (INV-2). Every gate reads declared
         state; none invents it.

INV-1-3  Invocation OUTCOMES are typed (INV-3):
         exercised, refused (per failure class), or
         degraded per G-3. Outcomes never fabricate
         success (G-1, G-4).

INV-1-4  Invocation FAILURE CLASSES are the typed
         refusal classes of INV-3.

INV-1-5  Invocation carries NO transport commitment
         (RD-9; AH-6 supported): the model names gates,
         outcomes and failures, never wire formats,
         protocols, or endpoints.
```

---

## 4. INV-2 — The Precondition Gate Chain `[F]`, answering AQ-3 posture

Invocation is permitted only after all gates pass, in order. Each
gate is loud and typed on failure (G-1); uncertainty at any gate
fails closed (G-2).

```text
Gate 1  PARTICIPATION — the target Object exists as a
        participating Record: identity well-formed (I-11),
        Contract declared (RP-2), Authority named (RP-3),
        Evidence present (RP-4). [RA]

Gate 2  RESOLUTION — the Reference resolves: the substrate
        (realising the addressability-boundary role, I-6)
        resolves {ContractType, RecordId} to the target's
        authoritative declared state (D-9 RF-5). Resolution
        state is condition, not identity (I-4). [RA]

Gate 3  TYPE-MATCH — the target's declared Contract
        satisfies the Reference's ContractType (RL-5-2).
        Failure class: CONTRACT FAILURE. [RA]

Gate 4  CAPABILITY DECLARATION — the exercised capability
        is declared by the target (OP-5). An undeclared
        capability is a loud typed failure, never a
        best-effort attempt. Failure class: CAPABILITY
        FAILURE. [F]

Gate 5  COMPATIBILITY — the interaction is admitted by the
        target's declared policy read against its Contract
        (D-12 CMP-2); UNKNOWN fails closed. Failure class:
        COMPATIBILITY FAILURE. [F]

Gate 6  TRUST AT USE — trust and visibility evaluated at
        the point of use, never cached (G-5). [RA]

Gate 7  ACCESS — privacy gates evaluated at access,
        fail-closed (OP-4, RD-11). Uncertainty never
        grants access. Failure class: ACCESS FAILURE. [RA]
```

**Determination.** "When is invocation permitted?" — exactly when
Gates 1–7 have passed for the specific use, at that moment of use.
No gate result is valid for a future use; trust and access are
re-evaluated at every use (G-5). `[F]`

---

## 5. INV-3 — Failure Semantics `[F]`, answering AQ-7

All invocation failures are loud, typed, and evidence-true (C-7
G-1/G-4). The typed failure classes:

| Class | Trigger | posture |
|---|---|---|
| **Resolution Failure** | Gate 2: reference does not resolve; resolution state Unavailable / Broken / etc. (I-4) | Loud, typed; availability discipline — MAY degrade per policy (G-3), degraded outcomes carry identifying metadata |
| **Contract Failure** | Gate 3: target's declared Contract does not satisfy the Reference's ContractType (RL-5-2) | Loud, typed; never silently re-matched |
| **Capability Failure** | Gate 4: capability not declared by the target (OP-5) | Loud, typed; never a best-effort or defaulted attempt |
| **Compatibility Failure** | Gate 5: INCOMPATIBLE or UNKNOWN under CMP-2 | Loud, typed; UNKNOWN fails closed (G-2) |
| **Access Failure** | Gate 7: privacy/visibility gate refused (OP-4) | Fail-closed; uncertainty never grants access |
| **Governance Failure** | Any attempt to bypass the gate chain, or an untyped error surfaced where a typed one is required | Loud, typed (G-1); the registry never executes around its own contract |

```text
INV-3-1  Failure never fabricates. No failure path
         produces defaulted state, substitute records,
         or synthetic success (G-1, G-4).

INV-3-2  Degradation is availability-only. Under G-3,
         resolution availability may degrade per policy;
         degradation NEVER relaxes a protection
         discipline (Gates 3–7) and carries identifying
         metadata.

INV-3-3  Failure classes are exhaustive for invocation
         refusal. Any refusal maps to exactly one class;
         an unmappable refusal is a Governance Failure.

INV-3-4  Failures are conditions, not records. No
         failure log class, dead-letter registry, or
         error-record Family is created; error reporting
         is substrate behaviour (implementation-class),
         constrained by this taxonomy.
```

---

## 6. INV-4 — The Discovery Boundary `[F]`, answering AQ-8 and resolving G-9

```text
INV-4-1  DISCOVERY AND INVOCATION ARE SEPARATE ACTS.
         [F — AH-5 supported]

         Discovery is SELECTION: it produces candidates.
         Invocation is EXERCISE: it consumes validated
         state. The boundary between them is the
         validated reference.

INV-4-2  The Discovery-Expression Model (G-9 resolved at
         architecture level).
         [F]

         A discovery expression is a selection over
         identity and declared attributes, composed from
         the ratified filter set (OP-2; AI-23):

             key · namespace · version · author ·
             category

         composed conjunctively or disjunctively over
         that set. Architectural constraints:

           G-9a  Expressions select; they never mint,
                 substitute, or grant identity (I-1;
                 ED-30 posture — wildcards are discovery,
                 not addressability).
           G-9b  Expressions never read payload semantics
                 (AI-23: Discovery is Query).
           G-9c  Expression evaluation is a protection
                 discipline and fails closed (G-2):
                 uncertainty never constitutes discovery
                 success.
           G-9d  Expression results are CANDIDATES —
                 identities and declared attributes —
                 never validated references, never
                 authoritative state. Authoritative state
                 is obtained only by validated reference
                 resolution (D-9 RF-5-3).
           G-9e  The concrete syntax of expressions is
                 implementation-class; the architecture
                 fixes the filter-set model, its
                 fail-closed evaluation, and the
                 candidate-only result contract.

INV-4-3  The boundary, stated as a sequence.
         [F]

           Discover   expressions select candidates
                      (G-9 model; fail-closed)
           →
           Bind       the consumer forms a Reference
                      {ContractType, RecordId} from the
                      candidate (exact-version per RF-2;
                      version-agnostic selection remained
                      in discovery)
           →
           Resolve    the substrate resolves the reference
                      to authoritative state (D-9 RF-5)
           →
           Validate   the gate chain runs (INV-2)
           →
           Invoke     exercised use of validated declared
                      state (INV-1)

         Discovery ends where a candidate becomes a bound
         reference. Invocation begins after validation.
         Between them stand resolution and validation —
         no discovery result and no discovery mechanism
         ever shortcuts them.

INV-4-4  "How does a consumer discover authoritative
         state?" — restated with the boundary: a consumer
         never discovers authoritative state; it
         discovers candidates, binds, resolves and
         validates. Authoritative state is only ever
         obtained through the resolved, validated
         reference (D-9 RF-5-3). [F]
```

---

## 7. INV-5 — Transport Neutrality `[F]`

```text
INV-5-1  The invocation model contains no transport
         commitment: no protocol, endpoint, wire format,
         or delivery semantics. AH-6 is supported —
         transport is implementation detail (RD-9: fabric
         routes, does not decide; C-4: implementation
         independence).

INV-5-2  Any future transport concern would enter only as
         an unavoidable consequence of higher-order
         architectural findings (commission §2) — none
         was found. The gate chain, outcome classes and
         failure taxonomy are expressible over any
         substrate.

INV-5-3  Cross-estate exercise, propagation and convergence
         remain RA-FED:5. Nothing here presumes locality
         (CRI-1 compatible): every gate reads declared
         state and use-time context, both locality-
         neutral.
```

---

## 8. Boundaries `[F]`

```text
INV-B1  No transport, protocol, endpoint or wire format is
        defined.
INV-B2  No execution engine, call record, invocation log
        or error-record Family is created (INV-3-4).
INV-B3  No discovery syntax is mandated (G-9e); the filter
        set, fail-closed evaluation and candidate-only
        result contract are architecture.
INV-B4  No capability or compatibility doctrine is
        redefined here — D-11 and D-12 govern; INV-2 Gates
        4–5 consume them.
INV-B5  TM-1, FM-7, TY-8, RL-M, RF-2, AD-1 are not reopened.
INV-B6  Federation, propagation, convergence, advertisement
        protocols remain RA-FED:5.
```

---

## 9. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-API-3 invocation contract determined | §3 (INV-1) |
| AC-API-4 validation model determined | §4 (INV-2 gate chain) |
| AC-API-5 failure semantics determined | §5 (INV-3, six typed classes) |
| AC-API-6 discovery boundary determined | §6 (INV-4; G-9 resolved at architecture level) |
| AC-API-7 consistency with Core / Taxonomy / Relationships | §1 settled inputs; C-7/RL-5-2/RF-2/OP-series cited, not altered |
| AC-API-8 discover-validate-resolve-exercise from adopted architecture alone | §6 INV-4-3 sequence + D-11 AP-M + D-12 CMP-2, transport-free |

## 10. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| Concrete discovery-expression syntax | Implementation-class (G-9e) | Implementation estate |
| Failure-reporting mechanics (surfacing, observability) | Implementation-class (INV-3-4) | Implementation estate |
| Cross-estate exercise, propagation, convergence | Routed | RA-FED:5 |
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
                         D-12 registry-compatibility-model-v1.md
────────────────────────────────────────────
```
