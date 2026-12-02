# ECOS-F-12-2-d2 — Node Test Assessment
## Sub-Lattice Determination Work Unit · ECOS-F:12:2

Tranche: ECOS-F:12 — Topology, Authority and Knowledge-System Architecture

Deliverable: D-2 of 7

Record class: **Work-unit determination record — review-ready.** Evaluates every candidate sub-lattice interpretation against the Node Test (N-2), satisfying AC-12-2-4 ("no candidate may bypass the node test") and determining open assumption AC-2. Ineffective until AUTHORITY-ECOS-F-12-2-REVIEW-01 accepts it (charter §5.3).

---

## 1. The Instrument

N-2 (accepted :12:1), the governing F:12 admission discipline:

```text
Node Test (N-2)

  "Would the construct survive any reasonable
   implementation change?"

A construct enters the topology plane (as a node, per
N-1: node = authority domain) only if it is invariant
across implementation choices. Constructs that depend
on a mechanism, store, runtime shape or placement
belong to the mechanism plane (N-4 layer discipline).
```

AC-12-2-4 requires this test be applied to **every** candidate sub-lattice interpretation. Six candidates exist across the estate. None bypasses the test.

---

## 2. Candidate Evaluation Table

| # | Candidate | Source plane | N-2 outcome | Plane verdict |
|---|---|---|---|---|
| K-1 | Sub-lattice as runtime boundary | Mechanism (instances, stores, process domains) | **FAIL** — a runtime boundary is an implementation fact; a reasonable implementation change (re-sharding, re-hosting, store consolidation) erases or redraws it | Mechanism plane; must not appear in identifiers (RIA-04 posture — locator/naming layer never encodes runtime partitioning as if structural; recorded as :12:3 input, recommendation-grade) |
| K-2 | Sub-lattice as nested ownership domain | Authority plane **iff** recorded act | **PASS — as a topology node, not as a sub-lattice.** It passes *because* it is an authority domain (N-1) established by a recorded authority act (nested-lattice condition 2b; ADR-0152 D-G); without the act it is presentation only and fails N-2 | Topology plane, under existing node vocabulary + N-5 nesting discipline; the "sub-lattice" word is retired (TD-7) |
| K-3 | Sub-lattice as locality partition | Locator/placement plane | **FAIL** — locality is placement- and locator-layer (ADR-0152 D-F; ADR-0144); a reasonable implementation change re-places the data | Locator/placement plane; :12:3 input (W-1, recommendation-grade) |
| K-4 | Registry family as sub-lattice | Record/family plane | **FAIL — by ratified negation.** ADR-0159 §8/D-2: "a family forms neither a lattice nor a sub-lattice in the authority sense"; FFM-06 DISCHARGED | Family structural participation (ADR-0159 §5); outside topology |
| K-5 | Bridge as sub-lattice | Deployment pattern | **FAIL — by ratified negation.** ADR-0135: "Not A Topology Construct"; the bridge is a deployment pattern over the ratified exchange doctrine | Deployment pattern; :12:6/:12:7 handoff estate |
| K-6 | Collection as sub-lattice | Reference-structure plane | **FAIL** — a collection is a governed reference structure (C-R1/ADR-0125), not an authority domain; it holds no authority to be invariant about, and its hierarchy is organisational, never authority structure (d4 §5) | Reference-structure plane; :12:5 collaboration-surface candidate |

---

## 3. Determination SL-2 — No Sub-Lattice Reading Passes N-2 as a Sub-Lattice

```text
SL-2  Node-test evaluation outcome:

      - No candidate sub-lattice interpretation satisfies
        N-2 *as a sub-lattice*.

      - The only candidate that satisfies N-2 at all (K-2)
        does so because it is an authority domain — i.e.
        it enters the topology plane as a topology node
        under a recorded authority act, not as a
        "sub-lattice".

      - K-1, K-3, K-4, K-5, K-6 all FAIL N-2 and are
        re-homed to their own planes (mechanism, locator/
        placement, family, deployment, reference-
        structure respectively).

      Consequence: the topology plane requires no
      "sub-lattice" vocabulary. Existing node vocabulary
      (DT-2, N-1..N-6) plus the recorded-act nesting
      discipline (N-5) is complete.
```

**AC-12-2-4 compliance:** all six candidates evaluated; none bypassed.

---

## 4. Open Assumption AC-2 Determined

AC-2 (:12:1 assumptions register): *"Sub-lattices are valid topology nodes."* Status was UNDETERMINED, routed to :12:2. Per SD-12-1-R3, downstream work may not assume it true; :12:2 must determine it.

```text
AC-2 — DETERMINED: NEGATIVE.

  A sub-lattice is not a topology node.

  No construct named "sub-lattice" qualifies for node
  admission. Where nested authority lawfully exists, the
  construct that is the topology node is the authority
  domain itself (DT-2/N-1) — the "sub-lattice" label
  contributes nothing and is retired (TD-7).

  AC-2 does not remain open. It is discharged by
  determination, review-ready, effective on Authority
  acceptance.
```

This is the strongest form of the challenge the commission demanded (§8, AC-12-2-11): the assumption was not assumed, softened or deferred — it was evaluated against the ratified admission instrument and rejected.

---

## 5. TR-10 Statement

Where authority does **not** live: in any candidate that failed N-2 — none of K-1, K-3, K-4, K-5, K-6 holds authority, and no node admission occurs without it. Where authority **does** live: in the authority domain whose recorded act establishes K-2's nesting — the node plane, through governance. Node admission is an authority phenomenon, never a naming or structural phenomenon.

---

## 6. Boundaries Observed

- No addressing, discovery, registry, federation or mesh determination performed; K-1/K-3 plane verdicts are recorded as :12:3 inputs at recommendation grade only (AC-12-2-9 satisfied).
- No implementation, no new record classes, no Register mutation (RM-12), no pause lifted.
- DT-1/DT-2/DT-6 consistency held (AC-12-2-7): nothing here contradicts the accepted :12:1 estate; SL-2 *operationalises* it.
- Protected concept Topology untouched (TR-7/TD-1); C-3 untouched (:12:7).
- Zero code change; Lattice `56e0536` clean; Register Revision 14; thirteen standing pauses UNLIFTED.
