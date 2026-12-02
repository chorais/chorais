# ECOS-F-12-4-d2 — Registry Family Analysis
## Registry Architecture Review Work Unit · ECOS-F:12:4

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Commission analysis record.** Answers RQ-5, RQ-6 (commission §6) and commission §8 (Registry Family Review). Consumes ADR-0158, ADR-0159, the registry-families pre-concern analysis (RA-01..RA-09), the nested-lattice registry hierarchy analysis (W-1..W-6, Conditions C-1..C-3), the registry identity/addressability analysis (RIA-02, RIA-06), TR-5 (family-ownership evidence weakness), and C-4/C-5 substrate. Analysis-grade until accepted by review act. Terminology per Annex D v2 / TD-7R.

---

## 1. TR-5 Evidence Recovery (commission §8 — "shall not assume prior analyses are correct")

TR-5 (:12:0 tension register) records that the family-ownership inventory has the weakest evidence trail in the estate — an unrecorded act statement — and directs :12:4 to attempt evidence recovery before determination. Recovery performed:

```text
RECOVERED (materially discharges the weakness at the
family level):

  ADR-0158 — Registry Family Governance Model, RATIFIED
  2026-11-26 (AD-ADR-FAM-01-SUBMISSION-01), postdates the
  registry-families pre-concern analysis and supplies the
  ratified family doctrine the pre-concern analysis lacked:

    - D-1   Family (Governance) = declared governance
            grouping of related authority domains; ratified
            negations (not an Authority Domain, not a
            federation mechanism, not a resolution construct,
            not a trust verdict, not a visibility policy,
            not an owner)
    - D-5   families own nothing; governance remaining
            local; never-transfer triad (ownership, authority,
            trust)
    - D-6   the only family-scoped authority claim is the
            TM-1 delegated definition authority, held locally,
            granted by a Domain, never self-originated
    - D-5   the corpus's "families own their own resolution"
            re-attribution: families hold structure; domains
            own and resolve; trust stays local — the RA-09
            ownership-phrasing supersession completed
            doctrinally

STILL UNRECORDED (carried, not recovered):

  The original family-ownership inventory act statement
  itself remains unrecorded. The ratified doctrine now
  governs regardless; the historical act's absence is a
  GOV records-hygiene item, not an architectural gap.
  Flagged for Authority attention (d6 §6).
```

Consequence: the :12:4 family determination rests on **ratified doctrine**, not on the pre-concern analyses. The pre-concern analyses are consumed as candidate inputs (consistent with the C-4/C-5 record-class discipline).

---

## 2. REG-6 — Do Registry Families Exist? (RQ-5; RG-12-4-B)

```text
REG-6  REGISTRY FAMILIES EXIST — as GOVERNANCE CONSTRUCTS.

       The commission's candidate categories are dispositioned:

         Governing construct      NO  — a family governs the
                                       grouping, never authority
                                       evaluation (ADR-0158 D-4
                                       Steward Clarification)
         Organisational construct YES — primary identity:
                                       declared governance
                                       grouping of related
                                       authority domains
                                       (ADR-0158 D-1)
         Discovery construct      NO  — family structure is not
                                       a discovery filter class
                                       (ADR-0159 D-8)
         Taxonomy construct       NO  — taxonomy holdings
                                       belong to the separate,
                                       disjoint Family (Taxonomy)
                                       construct (ADR-0158 D-1
                                       reconciliation)
         Derived construct        NO  — families are declared
                                       into existence by their
                                       governing authority
                                       (Declaration Admission
                                       Governance, ADR-0154);
                                       not derived from
                                       topology, transport,
                                       runtime shape or
                                       references (ADR-0158 D-2
                                       membership never inferred)

       DETERMINATION. "Registry Family" is not a separate
       first-class registry-architecture construct. The estate's
       ratified Family doctrine (ADR-0158/ADR-0159) IS the
       registry-family architecture: a Registry Family is a
       Family (Governance) construct whose declared structure
       groups related Authority Domains and their registry
       estates. Its registry-side content is:

         a. DECLARED SCOPE of the member domains' registries
            (which categories each holds — ADR-0140 D-6
            single-ownership preserved)
         b. DECLARED GOVERNANCE STRUCTURE for the grouping
            (membership, boundary, lifecycle)
         c. DECLARED FAMILY BOUNDARY — governance scope;
            crossing it changes nothing (ADR-0158 D-3)

       Two-sense reconciliation (registry-families pre-concern
       analysis §Terminology Disambiguation, consumed and
       CONFIRMED against ADR-0158):

         Sense 1 (ECOS-C, intra-instance): the runtime category
         registries composed by a hub facade — these are
         REGISTRIES (REG-1 surfaces), not "families" in any
         architectural sense. The word survives only as
         implementation vocabulary.

         Sense 2 (cross-system, RA-02): Chorais/Lattice/
         Synaptic groupings — these are Family (Governance)
         constructs over registry estates. Ratified doctrine
         governs their authority content (REG-7 below).
```

**Authority statement:** registry families hold declared structure; they hold no authority, no trust, no ownership and no records above a domain (FM-5 preserved).

---

## 3. REG-7 — Registry Family Authority (RQ-6)

```text
REG-7  What authority a Registry Family possesses:

         NONE of its own. The only family-scoped authority
         claim in the estate is the TM-1 delegated definition
         authority — held locally, granted by a Domain, never
         self-originated (ADR-0158 D-6). No new family
         authority regime is created by declaring a registry
         family.

       What authority a Registry Family NEVER possesses
       (never-transfer triad, ADR-0158 D-5, extended to the
       registry plane):

         AUTHORITY  — no family act widens or narrows any
                      member domain's authority scope; family
                      membership cannot modify authority,
                      trust, resolution or visibility
                      (ADR-0158 D-6)
         OWNERSHIP  — families own nothing; no family act
                      creates ownership of any registry entry
                      (ED-29 binding constraint honoured)
         TRUST      — membership is not an input to Layer A
                      (authority trust) or Layer B (use
                      trust); family structure is not a trust
                      subject (ADR-0159 D-9)
         RESOLUTION — resolution authority remains
                      RG-1..RG-5-complete at the owning
                      domain; membership creates no additional
                      regime (RG-6 rejection extends)
         FEDERATION — only Authority Domains participate in
                      federation (ADR-0159 D-7); only FED-4
                      engages it (ADR-0158 D-8); families
                      federate nothing
```

---

## 4. Registry Estate Ownership — the C-4/C-5 substrate (cross-reference d5)

```text
REG-8  Registry ownership model determined at the registry
       plane (full contradiction dispositions at d5):

       DEFAULT POSTURE: registry estates are owned by their
       Authority Domain. The Contract Registry is owned by the
       platform domain of its estate (PSU-001 posture, inside
       its single-instance boundary); capability services do
       not own their own record models.

       NESTING DISCIPLINE: Core-owned registries do not nest by
       default (nested-lattice W-6): a consuming or nested
       context does not own its own contract registry merely by
       existing. Any scoped or additional registry estate is an
       EXPLICIT GOVERNANCE DECLARATION by the owning authority
       (nested-lattice Condition 2b), never a default of
       nesting, family membership or topology.

       SPLIT OWNERSHIP PROHIBITED: two registries both owning
       the same meaning is refused at every level (ADR-0140 D-6
       absolute; nested-lattice Condition 2a). Mirrored or
       cached entries across levels are replication or caching
       (ADR-0144 acquisition trio) — operational choices, never
       dual ownership.

       FAMILY-OWNED REGISTRIES: the RA-02 "family-owned
       registry" reading is NOT adopted. Under ratified
       doctrine a family owns nothing (REG-7); what RA-02
       described as family ownership resolves to: each member
       DOMAIN owning its own registries, with the family
       holding declared scope of those estates. Ownership
       follows authority domains; family grouping presents it.

       REGISTRYHUB ENTRYPOINT: the entrypoint role is
       architectural (REG-1); RegistryHub is implementation
       (REG-5). Ownership attaches to the domain, never to the
       hub component.
```

**Authority statement:** registry ownership follows Authority Domains; deviations require explicit governance declarations by recorded authority; topology (authority-boundary sense) presents ownership structure and never invents it.

---

## 5. ADR-0159 Consumption — Family Federation Doctrine Placement

```text
REG-9  ADR-0159 (RATIFIED 2026-11-26) is family-FEDERATION
       doctrine: the consumption of declared family structure
       as governed declared state within federated
       interactions. Commission restriction: :12:4 does not
       determine federation. Consumption posture:

         ADOPTED AS RATIFIED INPUT — ADR-0159's determinations
         stand as ratified architecture and are not re-litigated
         here (its D-14: no doctrine reopened).

         CONSISTENCY VERIFIED — ADR-0159 D-2 records that a
         Family forms NEITHER a lattice NOR a sub-lattice in
         the authority sense, and that the estate's only
         adopted sub-lattice model is the ADDR-01 Fabric Scope
         Clarification (family addresses participate in locator
         construction as locator context, never as authority).
         This is LAYER-CONSISTENT with the accepted F:12
         determinations:
           - Sub-Lattice is not a topology primitive (SL-1,
             :12:2) — ADR-0159 D-2 concurs at the authority
             plane
           - Sub-Lattice survives only as locator/organisation/
             visibility-plane usage (TD-7R) — ADR-0159 D-2's
             locator-context reading is the same plane
           - AKS is a composition, not a construct (AKS-2) —
             consistent with family structure being consumed as
             declared state, not constituting spaces

         FENCED — ADR-0159's federation-CONTENT determinations
         (D-1, D-3..D-13) are consumed as the standing
         federation estate for :12:6, not as :12:4
         determinations. :12:6 shall consume them jointly with
         ADR-0155 FED doctrine and the C-10 trust-vocabulary
         mapping (TR-6).
```

---

## 6. Evidence Estate Quality Note (TR-5 residual)

The family-ownership inventory's unrecorded act statement remains unrecorded despite recovery. Per AD-12-C-7 discipline the gap is flagged, not silently absorbed: it is recorded at d5 §5 and d6 §6 as a GOV records-hygiene item. The architectural determination (REG-6..REG-8) does not depend on the missing record, because ratified doctrine (ADR-0158 D-5/D-6) now governs the subject the act would have addressed.
