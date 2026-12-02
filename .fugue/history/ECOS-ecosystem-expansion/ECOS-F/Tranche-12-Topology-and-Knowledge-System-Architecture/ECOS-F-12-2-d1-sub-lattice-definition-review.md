# ECOS-F-12-2-d1 — Sub-Lattice Definition Review
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-1 of 7

Record class: **Work-unit determination record — review-ready.** Addresses commission governing questions SQ-1, SQ-2 and SQ-5; consumes the :12:1 estate (DT-1/DT-2/DT-6, N-1/N-2/N-5), C-1, TM-6 and Annex D v2; produces determination SL-1 and the C-1 disposition SL-4. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. Question Restated

SQ-1: **Does a Sub-Lattice exist as a valid architectural construct within Lattice 1.0?**

This question is owned by :12:2 under the binding AD-12-0-R4/R5 (C-1 routed here) and the charter §5.2 :12:2 ownership row. The determination must rest on the accepted :12:1 estate — DT-1 (topology (authority-boundary sense) is the canonical architectural meaning of topology), DT-2 (node = authority domain), DT-6 (single-authority-domain reduction doctrine) — and must not require addressing, registry, federation, mesh or Lattice↔Chorais determinations (commission §9; AC-12-2-8/AC-12-2-9).

---

## 2. The Three Readings

The estate records "sub-lattice" under three candidate readings (nested-lattice analysis, TM-6; per :12:0-d2 census). Each is examined at its actual record class.

| Reading | Claimed nature | Governing evidence at record class |
|---|---|---|
| R-1 Runtime Boundary | A partition of runtime/mechanism structure (separate instance, store, process domain) | ADR-0152 D-F: sub-lattice addressability is **locator-layer only** — Fabric Scope participates in locator construction as locator context across fabric instances; "Fabric Scope ≠ Authority Designation"; "Fabric Scope is NEVER authority, authority source or authority grant" |
| R-2 Nested Ownership Domain | A lattice-in-a-lattice owning its own authority over a subset of the estate | Nested-lattice analysis reading 2 — valid **only under conditions** (single ownership per category; explicit ownership delegation by recorded authority act); ADR-0152 D-G: structural delegation arrives "as an explicit authority act amending this model", never implied by syntax; N-5: topology PRESENTS nesting; it must not INVENT authority by nesting |
| R-3 Locality Partition | A locality/colocation or placement grouping | ADR-0152 D-F locator-layer classification; placement policy (ADR-0144) is placement-layer, not topology-layer |

**Label-collision caution:** the nested-lattice analysis numbers its own adoption conditions C-1/C-2/C-3. Those are analysis-internal condition labels, **not** contradiction-register entries. Throughout this deliverable, bare C-1/C-2 denote contradiction-register entries (Annex C), per the bare-word discipline of Annex D v2 (TD-2 analogue applied to register identifiers).

---

## 3. Determination SL-1 — Sub-Lattices DO NOT EXIST

```text
SL-1  Sub-Lattices DO NOT EXIST as a first-class architectural
      construct in Lattice 1.0.

      The word "sub-lattice" names no construct at the
      authority-boundary plane (DT-1/DT-2). Each recorded
      reading of the word decomposes into a construct that
      already exists at another plane:

        R-1 Runtime boundary      → mechanism-plane fact
        R-2 Nested ownership      → an authority domain that is
          domain                    a topology node under a
                                    recorded authority act
        R-3 Locality partition    → locator/placement-plane fact

      No reading survives as a distinct architectural
      construct requiring new vocabulary, new authority or
      new topology structure.
```

**Grounds:**

1. **The node plane already contains everything R-2 could name.** Under DT-2, a node is an authority domain. A nested ownership domain, where lawfully established by a recorded authority act (nested-lattice condition 2b; ADR-0152 D-G), *is* an authority domain and therefore *is* a topology node. Calling it a "sub-lattice" adds no architectural content beyond the existing node vocabulary plus the recorded nesting relation (N-5). Where no such act exists, the nesting is presentational only and invents no authority (N-5).
2. **R-1 and R-3 fail the node test by construction** (d2 §3): runtime boundaries and locality partitions are mechanism-plane facts that "do not survive any reasonable implementation change" — precisely the criterion N-2 excludes from the topology plane.
3. **The estate's only adopted "sub-lattice model" is addressability-class.** ADR-0152 D-F (ratified, ADDR-01 Fabric Scope Clarification adopted) is the sole sub-lattice model the record adopts — and it is explicitly locator-layer only, never authority. ADR-0159 D-2/§8 (ratified 2026-11-26) then fixes the terminal position:
   > "a family forms neither a lattice nor a sub-lattice in the authority sense, the only adopted sub-lattice model remaining the ADDR-01 Fabric Scope Clarification consumed unchanged, FFM-06 DISCHARGED"
   
   The ratified record therefore already knows of no authority-sense sub-lattice.
4. **The estate's negations corroborate.** ADR-0135 (ratified) negation "Not A Topology Construct" (the bridge is a deployment pattern, not a topology primitive); ADR-0159 §13: Authority Domains are the only federation participants; F8-FC1 records "One Logical Lattice" as the collection model's standing assumption with multi-lattice/federated-collection support explicitly deferred, not established.
5. **The design-concerns corpus contains zero occurrences** of "sub-lattice" or nesting in the entire design-concerns estate (evidence sweep performed during this work unit; execution record §1). No interview candidate, signal or tension entry asserts a sub-lattice construct. The concept has no live constituency in the working estate.

**SQ-1 answer: NO** — as a first-class construct. Sub-lattices do not exist in Lattice 1.0.

**SQ-2 answer:** each reading resolves as per the table in §2: R-1 mechanism-plane, R-2 topology-node-under-recorded-act, R-3 locator/placement-plane. No reading is "a new construct".

**SQ-5 answer:** ADR-0152 D-F addresses **addressability behaviour only**. It does not explain — and does not claim to explain — sub-lattice behaviour as structure, governance or authority. Its Fabric Scope Clarification is a locator-layer device. It is therefore consistent with SL-1: it defines how a locator may name a fabric scope, not what a sub-lattice is.

---

## 4. The C-1 Disposition (SL-4)

C-1 as registered (:12:0-d1 §C-1): *"Sub-lattice has no ratified first-class structural construct"* — classified **T-2 primary** (terminology collision), **T-6 secondary** (architectural tension, "partly — the structural question is genuine"), routed to :12:2. :12:0 pre-stated the rule that if :12:2 locates a supersession record, C-2's classification may be revised; for C-1 itself the register holds the two-position structure: one side records no ratified construct, the other side carries the addressing-scope-only adoption.

```text
SL-4  C-1 disposition: RESOLVED.

      By decomposition and negative determination:

      - The T-2 (terminology collision) core is resolved by
        SL-1 + TD-7: the word "sub-lattice" is retired from
        F:12 architectural usage; the senses it collided
        across are re-homed (mechanism plane, node-under-
        recorded-act, locator plane).

      - The T-6 residual ("the structural question is
        genuine") is answered in the negative: the structural
        question dissolves because the authority-boundary
        plane already expresses every lawful structure the
        word gestured at — as topology nodes in recorded
        nesting relations (N-5), not as sub-lattices.

      Grade: Determination (review-ready; closes via the
      accepting Authority act per AD-12-0-R2).
```

No supersession record was located for C-1 (unlike C-2, d4); the resolution is by determination, not by reference. The register entry closes only through AUTHORITY-ECOS-F-12-2-REVIEW-01.

---

## 5. What a Sub-Lattice Is Not (Commission §11)

```text
A sub-lattice is NOT:
  - an authority domain        (the word names no authority;
                                where nested authority exists
                                lawfully, the construct is a
                                topology node — DT-2/N-1)
  - a topology node            (no candidate reading satisfies
                                N-2 as a sub-lattice — d2)
  - a lattice                  (F8-FC1: one logical lattice is
                                the standing model; ADR-0159 §8:
                                a family forms neither lattice
                                nor sub-lattice)
  - a knowledge owner          (collections own no knowledge —
                                C-R1; nothing downstream owns it
                                either)
  - a registry family          (ADR-0159 §8 negation)
  - a bridge                   (ADR-0135: Not A Topology
                                Construct)
  - an addressing scope        (Fabric Scope is locator context,
                                never authority — ADR-0152 D-F)
  - a federation participant   (ADR-0159 §13: Authority Domains
                                only)
```

---

## 6. TR-10 Statement (Priority Review Item)

Where authority does **not** live under SL-1: in sub-lattices (which do not exist), in runtime boundaries, in locality partitions, in fabric scopes, in the mere presence of nesting. Where authority **does** live: in authority domains — the topology nodes — through governance exercised under recorded acts; nesting presents structure and never invents authority (N-5). No new authority plane is created by this determination; the cataphatic positive-attribution gap (TR-10) is narrowed, not closed, and remains routed to :12:5/:12:7 per the :12:1 assumptions register (AC-5).

---

## 7. Boundaries Observed

- No addressing, discovery, registry-architecture, federation, mesh or Lattice↔Chorais determination performed (commission §9); ADR-0152 D-F is consumed at its recorded grade only.
- No implementation, no runtime topology, no new record classes, no Register mutation (RM-12), no pause lifted.
- Protected concept Topology untouched (TR-7/TD-1); C-3 untouched (:12:7).
- Annex D v2 discipline held: bare-word "topology" always qualified (TD-2); node senses qualified per TD-3.
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.
