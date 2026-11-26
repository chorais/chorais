# Registry Advertisement Model — v1

```text
Artefact:     D-10 — registry-advertisement-model-v1.md
Programme:    REGISTRY-ARCHITECTURE
Tranche:      RA-REL:3 — Registry Relationships
Work stream:  Whole-tranche (commissioned directly by TRANCHE COMMISSION RA-REL:3 §13)
Status:       SUBMITTED
Date:         2026-11-25
Executor:     ZED
Tech Lead:    Authority
Inputs:       TRANCHE COMMISSION RA-REL:3 (§5 RQ-8; §7 D-10 mandate)
              AD-RA-TAX-2-CLOSURE-01
              TM-1 (ADOPTED) / FM-7 (ADOPTED) / TY-8 (ADOPTED)
              registry-core-v1.md / registry-object-v1.md / registry-identity-v1.md
              registry-taxonomy-v1.md (D-5) / registry-family-v1.md (D-6)
              registry-relationship-model-v1.md (D-8, companion)
              registry-reference-model-v1.md (D-9, companion)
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

D-10 answers commission question RQ-8 — resolving the carried matter
G-8 (Family Advertisement) — and specifies the advertisement model,
its participation, its identity and its routing.

Settled inputs, not reopened `[RA]`:

```text
FM-4   Family advertisement requirement, with minimum
       content A-1..A-4:
         A-1  Family identity
         A-2  Owning Domain
         A-3  Held record-class / scope
         A-4  Locators
       (adopted in RA-TAX:2; restatement here is out of
       scope — this document resolves the questions FM-4
       routed: the record-class question to RA-REL:3,
       protocol/freshness/propagation/composition to
       RA-FED:5)

FM-7   Family = structural holder; flat; open by
       declaration under FC-1..FC-7

TM-1   Domains own; classification is orthogonal

TP-1   Only Families hold
TP-3   Objects participate

RD-2   A locator never defines ownership, authority,
       or meaning; advertisement content is where-and-
       scope only (families analysis, RA-06)

I-4    Discovery expressions query over identity and
       declared attributes; AI-23: discovery is query,
       fail-closed
```

---

## 2. AD-1 — Advertisement Is a Declaration, Not a Registry Object `[F]`, resolving G-8

Commission RQ-8 asks whether Advertisement is a Registry Object, a
Declaration, or something else. The determination:

```text
AD-1    Advertisement is a DECLARATION.
        [F]

        A Family advertisement is the act and content by
        which its Owning Domain declares, into the registry
        surface, the four facts of FM-4 (A-1..A-4): the
        Family's identity, its Owning Domain, the
        record-class and scope it holds, and its Locators.

        An advertisement is NOT a Registry Object. It is
        not persisted as a participating Record, holds no
        Contract, and participates in no Family.
```

### AD-1a — Rationale (three independent grounds) `[F]`

```text
AD-1a-1  No evidence of advertisement records.
         [E]

         The corpus contains no advertisement record class,
         no advertisement schema, no advertisement identity,
         no advertisement lifecycle. The only
         advertisement-shaped material is the FM-4 content
         requirement — facts to be declared, not a record
         shape.

AD-1a-2  The self-referential holding problem.
         [F]

         TP-1: only Families hold. If an advertisement were
         a Registry Object, it would require a holding
         Family. No such Family exists; none is evidenced;
         creating one would be un-evidenced family
         invention (D-8 RL-B2). Worse, the holding Family
         would itself require advertisement — an infinite
         regress in which every advertisement is an Object
         that must itself be advertised. A declaration
         does not participate in the holding relation and
         therefore does not regress.

AD-1a-3  Advertisement content has none of the
         participant requirements.
         [F]

         A Registry Object requires Identity (RP-1),
         Contract declaration (RP-2), Authority (RP-3),
         Evidence (RP-4), Lineage (RP-5). An advertisement
         has none of its own:
           - its "identity" is the advertised Family's
             designation (§4 AD-3 — derived, not minted);
           - it declares no Contract — it is itself
             declarative;
           - its authority is entirely borrowed from the
             Owning Domain's declaration act;
           - it carries no evidence chain and no lineage.
         A thing that satisfies the participant properties
         only by borrowing all of them from its declarer
         is a declaration surface, not a participant
         (TP-3).
```

### AD-1b — Consequences `[F]`

```text
AD-1b-1  Advertisements are not classifiable. They sit
         outside the taxonomy (no Family, no Type — TY-8
         Type requires a declared record-class on a
         participating Object).

AD-1b-2  Advertisements are not referenced. No O-5
         identity reference may target an advertisement;
         references target Records (and, as registry
         addressing, Families — D-9 RF-4-3).

AD-1b-3  Advertisement lifecycle is the Owning Domain's
         declaration lifecycle: declared, amended by
         re-declaration, withdrawn by declaration. No
         independent lifecycle states exist.

AD-1b-4  Advertisement failures are discovery-surface
         failures and fail closed (AI-23 posture):
         absent or stale advertisement degrades
         discovery, never identity, authority, or
         meaning (RD-2; I-4).
```

---

## 3. AD-2 — Advertisement Participation `[F]`

```text
AD-2-1  The advertising actor is the OWNING DOMAIN,
        declaring through its realisation surface.
        [F]

        FM-4 A-2 fixes the Owning Domain as the source of
        advertisement truth. The Domain is an ownership
        boundary, not a participant Record (TM-1: Domains
        own; TP-3: Objects participate — a Domain is
        neither, and therefore advertises rather than
        participates).

AD-2-2  Participation is DECLARATION PARTICIPATION,
        distinct from record participation (P-1..P-6).
        [F]

        A Family participates in the Registry through
        declaration participation: its Owning Domain
        declares it (FM-7: open by declaration under
        FC-1..FC-7) and advertises it (FM-4). The Family's
        Objects participate as Records (P-1..P-6) inside
        it. Two participation modes exist and are never
        conflated:
          record participation       Objects, in Families
          declaration participation  Families, by Domains
                                     (declaration +
                                     advertisement)

AD-2-3  The advertisement surface is the registry
        entrypoint role.
        [F]

        Declarations land on the Domain's realised
        registry entrypoint (I-6 role; RegistryHub as the
        reference realisation, not architecture). From
        there they are exposed as discovery material:
        advertised Families are findable by discovery
        expression (I-4; AI-23), and their A-4 Locators
        feed locator resolution (OP-1; D-9 RF-5-5).
```

---

## 4. AD-3 — Advertisement Identity `[F]`

```text
AD-3-1  An advertisement's identity is DERIVED, not
        minted.
        [F]

        The advertisement is identified by the advertised
        Family's designation within its Owning Domain:
        the pair (Domain, Family identity — A-1, A-2).
        There is no advertisement identity scheme, no
        advertisement canonical form, and no namespace
        allocation for advertisements.

AD-3-2  Re-declaration REPLACES; it does not version.
        [F]

        Because advertisement identity is derived from
        the Family designation, a re-declaration of the
        same Family by the same Domain is the same
        advertisement, amended. There is no
        advertisement@version. (Registry Objects version
        because their identity is minted per version —
        I-3, O-6. Advertisements mint nothing.)

AD-3-3  Corollary — advertisement content conflicts
        between two Domains claiming the same Family
        designation are ownership conflicts, not
        advertisement-version conflicts, and route to
        governance, not to this model [F]. (Recorded as
        a tension posture, consistent with the
        recorded-then-dispositioned treatment of
        ownership tensions in RA-TAX:2.)
```

---

## 5. AD-4 — Advertisement Routing `[F]`

```text
AD-4-1  In scope (RA-REL:3):
          the ontological determination (AD-1);
          declaration participation (AD-2);
          advertisement identity (AD-3);
          the declaration → entrypoint → discovery
          exposure chain (AD-2-3), fail-closed.

AD-4-2  Routed to RA-FED:5:
          advertisement PROTOCOL (how advertisements
          propagate across Domains and estates);
          advertisement FRESHNESS (staleness,
          convergence, time semantics);
          advertisement COMPOSITION (how multiple
          advertised surfaces compose into the One
          Logical Registry Surface);
          inter-Domain advertisement facing (D-8 §6,
          Domain→Domain routed).

AD-4-3  Routed elsewhere:
          compatibility advertisement content —
          compatibility rule selection remains RA-API:4
          (CP-3, EP-7, D-8 §9); nothing in this model
          pre-empts what a Family or Object may declare
          about compatibility.

AD-4-4  Consistency with carried deferrals. The
        declaration → entrypoint → discovery chain is
        locality-neutral: it names roles and acts, not
        node arrangements, and remains compatible with
        future evaluation of CRI-1 (Registry Locality &
        Resolution) and CRI-2 (Lattice Validation)
        [F].
```

---

## 6. Boundaries `[F]`

```text
AD-B1  No advertisement record class is created.
AD-B2  No advertisement Family is created or implied.
AD-B3  No advertisement identity scheme is created.
AD-B4  No advertisement protocol, freshness or
       composition doctrine is defined (RA-FED:5).
AD-B5  FM-4's A-1..A-4 content requirement is cited,
       not altered or restated.
AD-B6  TM-1, FM-7, TY-8 and TP-1..TP-9 are not
       reopened; the determination operates entirely
       within them.
AD-B7  No compatibility rule content is selected
       (RA-API:4).
```

---

## 7. Success-Condition Reading `[F]`

```text
How does a Family advertise?
    Its Owning Domain declares the four FM-4 facts
    (A-1..A-4) into the registry entrypoint surface.
    The declaration is the advertisement — not a
    Record, not versioned, identified by the Family
    designation it declares (AD-1..AD-3).

How does a consumer discover authoritative state?
    Discovery expressions select over advertised
    Families and declared attributes (AI-23), yielding
    Locators and identity candidates; authoritative
    state is then obtained by validated reference
    resolution (D-9 RF-5). Discovery narrows;
    references bind; the Record's own declared state
    is authoritative (RF-5-3).
```

---

## 8. Acceptance Mapping

| Criterion | Satisfied by |
|---|---|
| AC-REL-5 advertisement position determined | §2 (AD-1: Declaration; G-8 resolved) |
| AC-REL-7 consistency with Core / TM-1 / FM-7 / TY-8 | §1 settled inputs; §6 boundaries; FM-4 content cited not restated |
| AC-REL-8 basis for RA-API:4 | §5 AD-4-3 compatibility routing; discovery/reference chain complete without further foundational work |
| G-8 (carried from RA-TAX:2 FM-4 routing) | RESOLVED — record-class question answered: Declaration |

## 9. Carried and Routed Items `[O]`

| Item | Status | Destination |
|---|---|---|
| Advertisement protocol, freshness, propagation, composition | Routed (FM-4 open-space table; AD-4-2) | RA-FED:5 |
| Cross-Domain advertisement facing | Routed (D-8 §6) | RA-FED:5 |
| Ownership conflicts over Family designation | Recorded posture (AD-3-3) | Governance / future authority |
| Compatibility advertisement content | Routed (CP-3, EP-7) | RA-API:4 |
| CRI-1 / CRI-2 | RECORDED, DEFERRED (commission §11) | Closure reconciliation framework |

---

```text
END OF ARTEFACT

────────────────────────────────────────────
Status:                  SUBMITTED
Tranche:                 RA-REL:3 — Registry Relationships
Programme:               REGISTRY-ARCHITECTURE
Next authority event:    RA-REL:3 Submission Review
Companion deliverables:  D-8 registry-relationship-model-v1.md
                         D-9 registry-reference-model-v1.md
────────────────────────────────────────────
```
