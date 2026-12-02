# ECOS-F-12-1-d4 — Topology Vocabulary Disposition
## Topology Determination Work Unit · ECOS-F:12:1

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-4 of 7

Record class: **Work-unit determination record — review-ready.** Answers TQ-5 and TQ-6; discharges charter F12-CR-7 ("terminology disambiguation table is a :12:1 first deliverable") and the C-13 topology portion routed to Annex D discipline. Effective upon Authority acceptance only.

---

## 1. The Five Senses of the Carrying Word

:12:0-d4 §2.1 recorded five senses of "topology" in the estate. :12:1's disposition of each:

| Sense | Estate source | Disposition |
|---|---|---|
| T-sense-1 | Protected concept `concept:topology` (TOP-01 candidate owner wording) | **QUARANTINED** (TR-7, TD-1 below) — outside F:12 authority; never defined, never used as doctrine by F:12 |
| T-sense-2 | Deployment/infrastructure topology (ADR-0142 plane; F:10 topology-agnosticism lineage) | **PRESERVED — SUBORDINATE MECHANISM PLANE**; F:12 usage name: "fabric/infrastructure topology" or "deployment topology"; never architectural (DT-1, DT-3) |
| T-sense-3 | Authority-boundary topology (ADR-0155) | **CANONICAL** — the only architectural sense (DT-1) |
| T-sense-4 | Documentation/visualisation usage ("the topology diagram") | Surface rendering only; may depict either sense 2 or 3; never load-bearing |
| T-sense-5 | Programme topology-agnosticism (F:10.10) | **RETAINED — SUBORDINATED** as a mechanism-plane discipline, not an architectural claim (DT-3) |

Usage rule (binding on all F:12 work units upon Authority acceptance): **the bare word "topology" is not permitted in F:12 determination text.** Determinations write "topology (authority-boundary sense)" or "topology (infrastructure sense)". Bare usage in quoted ratified material is preserved verbatim with the sense noted on first quotation.

---

## 2. TQ-5 — Census Model Survival (TM-1..TM-9)

| Model | Source | Disposition (TQ-5) |
|---|---|---|
| TM-1 | ADR-0142 fabric-instance model (routing/infrastructure plane) | **SURVIVES — SUBORDINATED.** Adopted as the subordinate mechanism-plane model (DT-4/DT-5); its identity constructs (Fabric Id, Node Id), boundary doctrine ("Fabric routes. Fabric does not decide.") and invariants are consumed unchanged; its topology non-selection is *resolved* by :12:1, not overridden — ADR-0142 reserved the architectural question; this unit answers it one plane up |
| TM-2 | ADR-0155 authority-boundary model | **SURVIVES — CANONICAL.** The Multi-Authority Peer model and the clarification (deployment shapes implementation-class; authority boundaries the only architectural topology) are confirmed and extended (DT-1, DT-2 node model) |
| TM-3 | ADR-0129 discovery/membership mechanics | **SURVIVES — LAYER-DISTINCT MECHANICS.** Consumed unchanged; its degenerate single-node case anchors DT-6; its partition mechanics feed :12:7 |
| TM-4 | ADR-0143 node/mesh membership model | **SURVIVES — LAYER-DISTINCT MECHANICS.** The four-concept model (Identity/Membership/Participation/Authority-never-conferred) composes cleanly with the authority topology (N-4); membership record classes and lifecycle remain mechanics |
| TM-5 | ADR-0144 placement policy framework | **DEFERRED — F:13.** Placement mechanics; uncommissioned; consumed only as lineage |
| TM-6 | Nested-lattice analysis | **SURVIVES — OPERATIONALISING INPUT.** Its discipline ("topology presents; never invents authority by nesting") adopted as standing constraint N-5; its sub-lattice conditions (C-1/C-2/C-3) remain :12:2's |
| TM-7 | RegistryHub/RA analyses | **SURVIVES — OPERATIONALISING INPUT.** The node test adopted as doctrine (N-2); RegistryHub nodehood settled negatively (NF-4); RA-06's local/remote boundary confirmed as an authority boundary |
| TM-8 | IA-09 fabric/mesh authority model | **NOT A TOPOLOGY MODEL — DEFERRED TO :12:7.** The record asserts authority for a topology plane (C-3's subject). ADR-0155 D-8's recorded supersession of IA-09 §1.4 is consumed as ratified posture. :12:1 neither adopts nor re-adjudicates it; the topology frame (AT-4) is agnostic between the C-3 outcomes |
| TM-9 | Protected concept Topology | **QUARANTINED.** TR-7/TD-1; no canonical definition exists; canonicalisation workflow unowned and outside F:12 authority |

**Summary (TQ-5):** seven survive (two canonical/operationalising, four subordinate mechanics, one deferred to F:13); one is deferred as a non-topology authority claim (:12:7); one is quarantined. **No census model is rejected outright** — the estate's topology material is layer-compatible once senses and planes are fixed, which was :12:0's census finding, now at determination grade.

---

## 3. TQ-6 — Subordinate / Rejected / Deferred Register

```text
SUBORDINATE (preserved, never architectural):
  TM-1 fabric/infrastructure model   → mechanism plane (DT-4)
  TM-3 discovery/membership mechanics → mechanics (feeds :12:7)
  TM-4 membership model               → mechanics (N-4)
  T-sense-2 deployment topology       → mechanism plane (renamed-scoped)
  T-sense-5 topology-agnosticism      → mechanism-plane discipline (DT-3)

DEFERRED:
  TM-5 placement (→ F:13, uncommissioned lineage)
  TM-8 IA-09 authority claim          → :12:7 (C-3)

QUARANTINED (outside F:12 authority):
  TM-9 / T-sense-1 protected concept Topology (TR-7)

REJECTED: none. No estate model is overturned by this unit.
```

---

## 4. Annex D v2 — Terminology Candidates (TD-1..TD-6)

:12:0-d4 §3 proposed six Annex D candidates at recommendation grade. :12:1 refines them into the review-ready Annex D v2 additions below. Per the charter, Annex D is ":12:1's first deliverable, binding thereafter" — binding upon the accepting Authority act.

```text
TD-1  "topology" / protected concept Topology
        The protected concept `concept:topology` (TOP-01 candidate
        wording) is QUARANTINED: no canonical definition exists; the
        canonicalisation workflow (source-owner review → protected-
        concept review → lexicon inclusion or equivalent recorded
        authority act → discovery validation, per TOP-03-C01) is
        UNOWNED and remains outside F:12 authority. F:12 records never
        define, use as doctrine, or cite the protected concept as
        authority. Flag remains: separate authority review required.

TD-2  "topology" (architectural usage)
        Canonical sense: authority-boundary topology (ADR-0155 D-8).
        Subordinate sense: fabric/infrastructure topology or
        deployment topology (ADR-0142 plane). Bare "topology" is not
        permitted in F:12 determination text. Discipline: sense
        qualified on first use in every record; quotations preserved
        verbatim with sense noted.

TD-3  "node"
        Topology node = authority domain (N-1); admission by node test
        (N-2). Runtime node = ADR-0143 membership subject. The two are
        never conflated; "runtime node" or "member node" is used for
        the mechanism-plane subject.

TD-4  "location" / "locator"
        "Location" = ADR-0142 D-4 runtime operational locator (no
        semantic standing). "Locator (L3)" = ADR-0152 architectural
        addressability layer (designation references authority, never
        confers it). Never interchangeable (DT-7).

TD-5  "membership"
        Sense 1: node membership in a fabric instance (ADR-0143;
        mechanics). Sense 2: authority-domain participation (ADR-0155;
        topology). Sense 3: family membership (ADR-0158; governance).
        Scope-qualified in every use; never conflated (three distinct
        record planes).

TD-6  "topology-agnostic"
        Retained ONLY as the mechanism-plane semantic-invariance
        discipline (F:10.10; ADR-0129 D-2). Never used as an
        architectural claim that Lattice lacks topology. The
        authority-boundary topology is determined and does not vary
        with deployment selection (DT-3).
```

---

## 5. Findings Register

| ID | Finding | Grade |
|---|---|---|
| VF-1 | The five-sense separation plus the two-plane model resolves every recorded topology vocabulary collision without rejecting any estate record | Determination |
| VF-2 | The bare-word ban is the operative F12-CR-7 mitigation for "topology"; TD-2 carries it | Determination |
| VF-3 | Annex D v2 is review-ready; binding upon Authority acceptance; F:13 entry-estate item per charter §9 | Determination |
| VF-4 | TM-8's disposition preserves :12:7's freedom: supersession consumed, adjudication not pre-judged | Scope record |

Zero code change; Lattice `56e0536`; Register Revision 14; thirteen standing pauses UNLIFTED; RM-12 no mutation.
