# ECOS-F Part 1

## Final Authority Review And Reconciliation Closure Act

### Deliverable 4 — ED-30 Boundary Assessment

Status: Authority-Directed Review. Assesses whether the final authority review has reduced, expanded or confirmed ED-30's scope. No concern is scheduled, expanded or consolidated.

---

# Question

Is the boundary:

```text
Identity / Locator / Discovery Expression
```

the correct remaining ownership boundary for ED-30 — and has this
review reduced, expanded or confirmed ED-30's scope?

---

# ED-30's Registered Scope (unchanged reference)

```text
Focus (L86-98): Identity, Addressability, Resolution, Reference
Semantics — "rather than federation itself".
Core gap (L104-128): "no authoritative position currently exists
for the boundary between: Identifier, Locator, Discovery
Expression as concepts."
Questions: RIA-01..RIA-10 (L234-456); KQ-01..KQ-05 (L462-489).
Boundaries (L493-511): shall respect ADR-0140, ADR-0142, ADR-0143,
ADR-0144, ADR-0119, ADR-0126; shall not reopen settled doctrine.
Non-scope (L517-531): URI formats, URI schemes, address
specifications, technology standards, database schemas, networking
protocols.
Relationship: supplements ED-29; does not supersede it.
```

---

# Effect of This Review on ED-30's Scope

## Area B — Reference Reconciliation Closure

The review **confirmed** the layered model as the reconciliation of
reference doctrine (Deliverable 3). It did not define the formal
layer boundary — that remains exactly ED-30's task:

```text
KQ-01  What is an identifier?            → still open
KQ-02  What is a locator?                → still open
KQ-03  What is a discovery expression?   → still open
KQ-04  How should those concepts interact? → still open
KQ-05  Ownership in identity without topology coupling → still open
```

No KQ was answered by this review at authority grade; the review
established that the evidence supports the layering (which ED-30's
investigation can now treat as a validated starting hypothesis
rather than an open question of direction).

## Area C — Registry Resolution And Expansion

The review determined that existing behaviour **validates the
exploration space** (Deliverable 5 of the Authority Reconciliation
Act; RC-07): all observed addressing forms decompose into existing
mechanisms, and the missing pieces map one-to-one onto ED-30's
existing RIA questions:

```text
Missing piece                          → ED-30 question
discovery-expression grammar           → RIA-03, RIA-07
wildcard forms                         → RIA-07
cross-family reference semantics       → RIA-06, RIA-07
resolution responsibility              → RIA-08
contextual resolution (bare shorthand) → RIA-09
identity stability under reorganisation → RIA-10
taxonomy ownership                     → RIA-04
```

No new RIA is needed; no existing RIA becomes moot.

## Area A — RegistryHub Clarification

The contract interpretation (Deliverable 2) sits **adjacent** to
ED-30, not inside it: RegistryHub's behavioural surface concerns
resolution access, whereas ED-30 concerns identity/addressability
semantics. The one overlap — resolution responsibility (RIA-08) —
was already ED-30's, and the implementation evidence (resolution
already split across hub, resolver and discovery paths) is input
to it, not a scope transfer.

## Non-Scope Integrity

```text
ED-30 non-scope (URI formats/schemes/standards) — respected: the
URI expansion analysis (Reconciliation Act Deliverable 4)
observed composition-readiness without proposing any scheme, and
this act creates no addressing doctrine.

ED-29 boundary (federation/topology vs identity semantics) —
respected: family model questions (FFM-01..FFM-08) remain ED-29's;
identity semantics remain ED-30's. The supplement-not-supersede
relationship is unaffected.
```

---

# Verdict

```text
ED-30 scope: CONFIRMED — neither reduced nor expanded.

  The Identity / Locator / Discovery Expression boundary is the
  correct remaining ownership boundary for ED-30.

  What changed is evidence, not scope:
    - the layered model is now evidence-validated as the
      reconciliation direction (Deliverable 3),
    - the implementation demonstrates each layer operating
      separately (Reconciliation Act Deliverables 3-5),
    - the missing mechanism inventory maps onto ED-30's
      existing RIA set with no additions or removals.

  ED-30 remains: Unresolved, Not Scheduled, ECOS-F Part Two,
  supplementing ED-29 — all unchanged by this act.
```
