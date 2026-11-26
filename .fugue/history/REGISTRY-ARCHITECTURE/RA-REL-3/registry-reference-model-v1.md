# Registry Reference Model — v1

```text
Artefact:     D-9 — registry-reference-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-REL:3 — Registry Relationships
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-REL:3 §13)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-REL:3
              AD-RA-TAX-2-CLOSURE-01
              TM-1 (ADOPTED) / FM-7 (ADOPTED) / TY-8 (ADOPTED)
              registry-core-v1.md / registry-object-v1.md / registry-identity-v1.md
              registry-taxonomy-v1.md (D-5) / registry-type-v1.md (D-7)
              registry-relationship-model-v1.md (D-8, companion)
              registry-architecture-corpus-review-v1.md
Authority-recorded deferrals: CRI-1 (Registry Locality & Resolution), CRI-2 (Lattice Validation) — RECORDED, DEFERRED
```

## Provenance marking

| Tag | Meaning |
|---|---|
| `[RA]` | Restates ratified RA-CORE:1 / RA-TAX:2 doctrine. Cited, not re-derived |
| `[R]` | Recovered corpus finding from the Authoritative Input Set v1 |
| `[F]` | New formalisation of RA-REL:3 — requires Authority review acceptance |
| `[E]` | Direct corpus evidence citation |
| `[O]` | Open item / routed concern |

---

## 1. Purpose and Settled Position

D-9 specifies the Reference — the Registry's connection primitive —
and answers commission questions RQ-3 (reference identity), RQ-4
(addressability) and RQ-5 (resolution), within the federation
non-scope. D-8 established what a relationship is (the interpreted
connection fact arising from a declared Reference); this document
specifies the primitive itself: its structure, its identity
relationship, how Objects are addressed, and where resolution sits.

Settled inputs, not reopened `[RA]`:

```text
O-5    References are identity-bearing {ContractType, RecordId};
       carry no meaning, ownership, authority or resolution
       state; resolution is a separate concern performed by a
       resolution substrate at use time; four reference classes
       (identity, locator, registry, discovery expressions)
       are distinct and not interchangeable
I-3    Canonical identity form namespace/name@version; version
       is part of the identity, not state about it
O-6    A new version is a new identity
I-4    Identity / Locator / Discovery Expression are distinct
       concerns, never conflated; resolution states describe
       locator/resolver condition and never alter identity
I-5    Address → Reference → Record; meaning attaches to
       Records and Contracts, never to Addresses or Locators
I-6    The addressability boundary is a ROLE, not a component;
       the reference implementation's hub is one realisation
IP-1..IP-8  Identity properties, including location-
       independence (IP-4) and implementation stability (IP-8)
```

---

## 2. RF-1 — Reference Structure `[F]`, answering RQ-3

```text
RF-1-1  The identity reference is the pair:

            { ContractType, RecordId }

        carried as declared state by the referencing
        Object (O-5) [RA].

RF-1-2  ContractType names the declared Contract the
        referenced Record must satisfy. It is the
        reference's expectation, not a fact about the
        target. Whether the expectation holds is decided
        at resolution (RL-5-2, D-8 §8) [F].

RF-1-3  RecordId is the Registry Identity of the target
        Record in canonical form (I-3) [RA].

RF-1-4  A Reference carries nothing else. No meaning,
        no ownership, no authority, no resolution state,
        no locator, no family membership, no version
        range, no wildcard. Where range or pattern
        selection is needed, that is a discovery
        expression (a distinct O-5 class), not an
        identity reference (RD-4) [RA + F].
```

### RF-2 — RecordId Semantics Determination `[F]`

The commission's open question — whether `RecordId` pins a version —
is determined directly from ratified text, without new doctrine:

```text
RF-2-1  RecordId IS version-pinned.
        [F, determined from ratified text]

        Registry Identity is namespace/name@version, where
        "the version component is part of the identity, not
        state about it" (I-3), and "a new version is a new
        identity" (O-6; IP-2). RecordId denotes Registry
        Identity (RF-1-3). Therefore a RecordId denotes
        exactly one versioned Record.

RF-2-2  Consequence — references are exact-version.
        [F]

        An identity reference names the specific version of
        the target it was declared against. It does not
        float to "latest". Re-targeting to a new version is
        a new declaration by the referencing Object, taking
        effect through the referencing Object's own lifecycle
        (its Contract change, new version, or lineage event).

RF-2-3  Consequence — version-agnostic selection is discovery,
        not reference.
        [F]

        Selecting "the current version of X" is a query over
        identity and declared attributes (I-4 discovery
        expression; AI-23 "Discovery is Query"). Such a query
        never IS a reference and never substitutes for one —
        consistent with ED-30's constraint that wildcards are
        discovery expressions, not addressability [RA:
        registry-identity-v1 §7].

RF-2-4  Lineage navigation is not implicit in the reference.
        [F]

        A Reference names one Record. Reaching a predecessor
        or successor of that Record proceeds through the
        target's own declared lineage (RP-5 [RA]) — object-
        carried, interpreted in the consuming context. No
        reference operator for lineage traversal is evidenced
        or created here.
```

**Rationale.** RF-2 adds no new mechanism; it states what I-3 + O-6 +
IP-2 already jointly determine, because the reference model depends on
the answer. Recorded here as a formalisation so the determination is
explicit and reviewable.

---

## 3. RF-3 — The Three Identities and Their Boundaries `[F]`, answering RQ-4

The commission requires the boundaries between Object Identity,
Relationship Identity, and Resolution Identity. The evidenced answer:

```text
Concern                 Identity?        Determination
────────────────────────────────────────────────────────────
Object Identity         YES              Registry Identity
                                         (I-2, I-3). The only
                                         identity in the
                                         connection path. [RA]

Relationship Identity   NO SUCH THING    Relationships have
                                         no identity, because
                                         relationships are not
                                         entities (RL-1, RL-2,
                                         D-8). A connection is
                                         identified, if at all,
                                         by the pair (declaring
                                         Object identity, target
                                         RecordId) — a derived
                                         reading position, not
                                         minted identity. [F]

Resolution Identity     NOT AN IDENTITY  The resolution context
                                         (which substrate, which
                                         state, which moment)
                                         is session/use context,
                                         never identity. I-4:
                                         resolution states
                                         describe locator/
                                         resolver condition and
                                         never alter identity. [F]
```

### RF-3a — Boundary statements `[F]`

```text
RF-3a-1  Exactly one identity exists per connection path:
         the target's Registry Identity. The declaring
         side contributes its own Object Identity as the
         source of the declaration, but the declaration
         itself is un-named object-carried state (RL-1a-2).

RF-3a-2  No relationship identity scheme is created. Any
         future authority act introducing one would be new
         doctrine requiring evidence of a connection entity
         (the recorded reopen condition, D-8 §13).

RF-3a-3  Resolution identity does not exist. Two resolutions
         of the same Reference may observe different
         resolution states (Resolved, Archived, Retired,
         Unavailable, AccessDenied, Broken — I-4 [RA])
         without any identity implication. Resolution state
         is condition, not identity (RD-11 posture).

RF-3a-4  Corollary — reference equality is content equality:
         two declarations referencing the same
         {ContractType, RecordId} from different Objects
         establish independent relationships to the same
         target. References are values, not instances [F].
```

---

## 4. RF-4 — Addressability `[F]`, answering RQ-4 (addressing half)

The canonical participation chain is restated and extended:

```text
RF-4-1  Address → Reference → Record (I-5) [RA]:

        Address     human-readable, meaningful designation.
                    Exists for humans and tooling; resolves
                    to a Reference. Carries no meaning
                    architecturally (I-5).

        Reference   deterministic, persisted, identity-bearing
                    designation {ContractType, RecordId} (O-5).
                    The connection primitive (RLM-1, D-8).

        Record      the Registry Object itself, holding
                    identity, Contract, Authority, Evidence,
                    Lineage and declared attributes (O-1).

RF-4-2  The addressability boundary is a ROLE (I-6) [RA]:
        beyond it, resolution proceeds by Identity and
        Reference, not nested naming. The role is realisable
        by any implementation; RegistryHub is the reference
        realisation only, and is not architecture (C-4, C-6;
        cf. WF-T4: RegistryHub is not a taxonomy concept).

RF-4-3  Object addressing summary [F]:

        By identity      RecordId → the Record. Deterministic,
                         location-independent (IP-4).

        By contract      ContractType + RecordId → validated
                         reference resolution (RL-5-2).

        By family        Registry references address a Family
                         as the registry holding a declared
                         record-class (O-5 class 3). Families
                         are addressed as registries, never as
                         Records (D-8 §6).

        By query         Discovery expressions select over
                         identity and declared attributes
                         (I-4; AI-23). A query never mints,
                         substitutes, or grants identity (I-1).

RF-4-4  No addressing construct appears below the
        addressability boundary. Nested naming inside the
        boundary (namespace hierarchies as resolution paths)
        is not evidenced and is not created [F]; I-6 states
        hierarchy ends at the boundary.
```

---

## 5. RF-5 — Resolution Position `[F]`, answering RQ-5

Resolution is specified as doctrine of position and responsibility —
not protocol, not locality, not federation (commission §4).

```text
RF-5-1  Resolution is a USE-TIME ACT performed by a
        resolution substrate.
        [RA: O-5 "a resolution substrate at use time"; F
        elaboration]

        A Reference is inert until used. At use, the
        substrate resolves {ContractType, RecordId} to the
        target Record's authoritative state and evaluates
        the reference-validation rule (RL-5-2: the target's
        declared Contract satisfies the Reference's
        ContractType).

RF-5-2  The substrate realises the addressability boundary
        role at the point of use (RF-4-2). Its identity as
        a component is implementation-class; the ROLE is
        architecture [RA: I-6, C-4, C-6].

RF-5-3  What resolution returns is the target's
        AUTHORITATIVE STATE: the Record as declared —
        its identity, Contract, declared attributes, and
        declared compatibility policy (OP-6) — never a
        substrate-authored reinterpretation [F]. The
        substrate conveys; it does not own or mean (RD-2).

RF-5-4  Resolution states (Resolved, Archived, Retired,
        Unavailable, AccessDenied, Broken — I-4 [RA])
        describe the locator/resolver condition. They
        influence lifecycle decay where declared; they
        never alter identity, authority, or meaning.
        Protection fails closed (ACA-10 posture: G-2/G-3)
        [RA].

RF-5-5  Locators are resolvable hints — search
        optimisations, mutable, optional (OP-1; I-4) [RA].
        A locator never defines ownership, authority, or
        meaning; a failed or stale locator never invalidates
        identity. Resolution MAY proceed without any locator
        wherever the substrate can resolve by identity [F].

RF-5-6  Resolution boundaries within RA-REL:3 [F]:

        IN      reference validation (RL-5-2);
                authoritative-state return (RF-5-3);
                resolution-state semantics as inherited
                (I-4); locator discipline (RF-5-5).

        OUT     cross-estate resolution and propagation;
                locality model; convergence; any protocol
                for HOW the substrate finds state across
                boundaries. These route to RA-FED:5, and
                CRI-1 (Registry Locality & Resolution) is
                RECORDED, DEFERRED against them
                (commission §11).

RF-5-7  Locality neutrality. Nothing in this specification
        presupposes a locality model — single-node, hub-
        centric, distributed or federated (ACX-T5 posture
        carried through RA-TAX:2). Resolution is defined
        against identity and declared state, both of which
        are location-independent (IP-4) [F].
```

### Worked reading — the success-condition questions `[F]`

```text
How does one Object refer to another?
    It declares an identity reference {ContractType,
    RecordId} as object-carried state (O-5). The
    declaration is the connection; its interpretation
    in the declaring Contract's context is the
    relationship (RL-1).

How does a reference resolve?
    At use time, the resolution substrate — realising
    the addressability boundary role — resolves the
    RecordId to the target's authoritative state and
    validates the ContractType expectation (RL-5-2).
    Failure is loud and typed; protection fails closed.

How does a consumer discover authoritative state?
    Either by direct reference (exact-version,
    deterministic) or by discovery expression over
    identity and declared attributes — which selects
    candidates but never substitutes for a validated
    reference. Authoritative state is the target's
    own declared state (RF-5-3), wherever the substrate
    holds it (IP-4).

How do relationships survive implementation differences?
    References are identity-bearing (IP-4, IP-8) and
    object-carried (RP-series); identity survives
    migration, estate transfer and projection unchanged;
    resolution re-finds the same identity through any
    conformant substrate. No relationship state exists
    to migrate (RL-1a-2).
```

---

## 6. Stability Rules for References `[F]`

Consistent with the taxonomy stability posture (SR-series) and the
cross-implementation acceptance condition (ACX-T5 / 4E of the opening
interview):

```text
RF-S1  Implementation independence — references are
       defined without reference to storage, language,
       or runtime; projections never rewrite or rekey
       RecordIds (IP-8) [F from RA].

RF-S2  Storage independence — a Reference persists as
       object-carried state of the declaring Object;
       its persistence form is implementation-class
       [F].

RF-S3  Runtime independence — no runtime boundary appears
       in ContractType or RecordId (IP-7) [RA+F].

RF-S4  Version progression — a reference targets one
       identity; version progression of the target is
       expressed by new declarations, never by mutating
       a RecordId (IP-2, RF-2-2) [F].

RF-S5  Cross-implementation consistency — equivalent
       Objects declaring equivalent references classify
       and resolve identically regardless of Python, Go,
       RegistryHub, Lattice or future implementations
       (classification by declared meaning, TP-5..TP-9;
       identity IP-8) [F from RA].
```

---

## 7. Boundaries — Non-Goals Observed `[F]`

```text
RF-B1  No federation protocol, propagation or convergence
       doctrine (RA-FED:5).
RF-B2  No API contract or resolution protocol mechanics
       (RA-API:4).
RF-B3  No compatibility rule content (RA-API:4; D-8 §9).
RF-B4  No locality model (CRI-1 deferred; RF-5-7).
RF-B5  No issuance mechanics (I-10 posture unchanged).
RF-B6  No new identity forms beyond I-3; no relationship
       or resolution identity created (RF-3).
RF-B7  No reopening of TM-1, FM-7, TY-8 or O-5's settled
       content — RF-1 restates; RF-2 determines from
       ratified text; nothing is altered.
```

---

## 8. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-REL-2 reference semantics determined | §2 (RF-1, RF-2), §3 (RF-3), §6 (RF-S-series) |
| AC-REL-3 resolution semantics determined | §5 (RF-5-1..RF-5-7), within federation non-scope |
| AC-REL-4 cross-family semantics dispositioned | RL-5 (D-8 §8); validation mechanics at resolution specified here (RF-5-1) |
| AC-REL-7 consistency with Core / TM-1 / FM-7 / TY-8 | §1 settled inputs; §7 boundaries; I-3/O-5/I-5/I-6 restated not re-derived |
| AC-REL-8 basis for RA-API:4 | §5 + §6 provide the substrate contract surface without mechanics; no further foundational reference work required |

## 9. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| Resolution protocol mechanics | Routed | RA-API:4 |
| Cross-estate resolution, locality, propagation, convergence | Routed; CRI-1 RECORDED DEFERRED | RA-FED:5 |
| Addressing/discovery boundary ownership (ED-30) | Open (I-4 applies the constraint; ownership unclaimed, per registry-identity-v1 §7) | Later authority / RA-FED:5 |
| Identity retirement (how retired identity remains referable) | Open (registry-identity-v1 §7) | Later tranche — note RF-2-2 keeps retired identity referable by unchanged references |
| Locator best-practice discipline | Open (OP-1 is doctrine-minimal) | RA-API:4 candidate |

---

```text
END OF ARTEFACT

────────────────────────────────────────────
Status:                  SUBMITTED
Tranche:                 RA-REL:3 — Registry Relationships
Programme:               REGISTRY-ARCHITECTURE
Next authority event:    RA-REL:3 Submission Review
Companion deliverables:  D-8 registry-relationship-model-v1.md
                         D-10 registry-advertisement-model-v1.md
────────────────────────────────────────────
```
