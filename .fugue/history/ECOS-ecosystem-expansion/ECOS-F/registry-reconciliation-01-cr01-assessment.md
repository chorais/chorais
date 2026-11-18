# ECOS-F Authority Reconciliation Act

## Registry Ownership, Reference Semantics And Resolution Doctrine

### Deliverable 1 — CR-01 Reconciliation Assessment

Status: Authority-Directed Reconciliation Review (Identify, Compare, Reconcile, Recommend — no new doctrine, no ADRs, no ownership reassignment)

---

# Question

Is CR-01 (RegistryHub vs Lattice Core ownership of canonical definitions /
the Contract Registry):

```text
Real Contradiction
Terminology Drift
Ownership Drift
Role vs Implementation confusion
```

---

# Evidence

## ADR-0115 (Ratified)

```text
D-3 (L232-234): Perspectives and Lenses are governed Registry
Artefacts stewarded by RegistryHub, not Knowledge Fabric artefacts.

D-4 (L256): RegistryHub owns Perspectives, Lenses, Goals,
Strategies, Capabilities, Registrations, Definitions.
Principle: "RegistryHub provides canonical definitions
consumed by Knowledge Fabric services."
```

Reaffirmed by ADR-0140 (L315-328): "RegistryHub owns canonical
definitions (ADR-0115; Registry Owns Meaning, ADR-0119)".

Note: ADR-0115 never uses the phrase "Contract Registry"; its grant
is canonical definitions / definitions ownership.

## PSU-006

```text
L99-117:  Lattice Core is the authoritative persistence platform,
          over multiple logical storage categories.
L141-149: "Knowledge, Registry and Governance represent logical
          persistence categories. They are not independent Core
          subsystems."
L186-202: "Registry Store — Responsible for: Contracts,
          Perspectives, Lenses, Collections, Registry Artefacts
          and related definitions."
L473-479: "Registry artefacts are persisted records. Runtime
          registries are execution projections."
```

RegistryHub is never mentioned in any PSU.

## Implementation (code evidence)

```text
chorais/execution/hub.py L2-9: RuntimeRegistryHub is an
"in-memory immutable facade" that "delegates to each category
registry without owning any adapter logic itself".

hub.py L264-286: aggregated categories are providers, memory,
safety, personas, clusters, pipes, pipe_chains, workspace,
scenas (+ ingress, governors, plugin-injected extras).
Contracts, perspectives and lenses are NOT hub categories
in the current implementation.

plugin_identity_contract.py L4-6: "the RegistryHub does not
host registration; it operates on Registry Objects".

hub.py L406-415 (ADR-0104 §11.5): the hub never synthesises
Registry Entries; synthetic admission is forbidden; loud
failure.
```

---

# Reconciliation Assessment

## Finding

CR-01 is **not a single-kind finding**. It decomposes into three
compatible roles that the corpus words as one ownership claim:

```text
1. Meaning ownership (stewardship):
   RegistryHub owns canonical definitions.
   Authoritative: ADR-0115 D-3/D-4, reaffirmed ADR-0140.

2. Persistence custody:
   Lattice Core persists registry artefacts as records in a
   logical Registry Store category.
   Authoritative: PSU-006 L99-149, L186-202, L473-479 —
   and this does not contradict (1): PSU-006 itself says
   registry artefacts are persisted records from which
   runtime projections are constructed.

3. Runtime projection (implementation):
   RuntimeRegistryHub is an execution-time, in-memory,
   immutable facade over category registries. It owns no
   adapter logic, hosts no registration, synthesises nothing.
   Authoritative: hub.py L2-9, L406-415.
```

## Classification

```text
Real Contradiction:        Partial — only at wording level.
Terminology Drift:         Yes — "owns" is used for both
                           meaning-ownership and persistence-
                           custody across PSU and ADR layers.
Ownership Drift:           No — no evidence either side
                           reassigned the other's role.
Role vs Implementation:    Yes — the dominant confusion.
                           ADR-0115 grants a stewardship ROLE;
                           the PSUs describe a persistence
                           CATEGORY; the code implements a
                           PROJECTION FACADE.
```

The critical PSU wording ("Lattice Core owns: Contract Registry",
PSU-002 L105-137; "Registry Store — Responsible for: Contracts...",
PSU-006 L186-202) conflates persistence custody with definition
ownership. Read against PSU-006.6 (registry artefacts are persisted
records; runtime registries are projections), the PSU layer is
defensible as custody — but the word "owns" makes it read as a
competing meaning-claim against ADR-0115.

The implementation evidence additionally shows the runtime hub
carries neither contract nor perspective/lens categories today —
consistent with ED-29's framing of RegistryHub as a reusable
entrypoint implementation whose families are not yet exposed.

## Disposition

CR-01 resolves as **Role vs Implementation confusion with
Terminology Drift**, reconcilable without amending any ADR:

```text
RegistryHub  → owns canonical definitions (meaning, stewardship)
Lattice Core → persists registry artefacts (custody, substrate)
Runtime hub  → execution projection facade (implementation)
```

This reading honours ADR-0115 (Ratified wins), preserves PSU-006's
persistence architecture, and matches observed code behaviour.

---

# Recommendation

```text
Classification: Authority Clarification

A short authority note (or future reconciliation-act recording)
should state the three-role separation explicitly and require the
PSU layer's "owns" language for the Registry Store to be read as
persistence custody, not definition ownership. No ADR text
changes; PSU wording correction happens through the normal PSU
revision process.
```

Secondary observation (no action under this act): the runtime hub's
current category set does not include contract/perspective/lens
categories; whether they belong there is an implementation question,
not a doctrine one, and aligns with ED-29's unscheduled federation
work.
