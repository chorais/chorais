# ECOS-F Part 1

## Final Authority Review And Reconciliation Closure Act

### Deliverable 3 — Reference Doctrine Closure Assessment

Status: Authority-Directed Review. Assesses closure of CR-02 and CR-03 against evidence. Closes nothing unilaterally — recommends closure for authority recording.

---

# Scope

```text
CR-02  References: pointer vs knowledge artefact
CR-03  Reference Resolution Locus
RC-02  Reference content vs status layering (prior act)
RC-03  Resolution locus under reference classes (prior act)
```

---

# CR-02 — Can PSU-002 and PSU-007 both remain simultaneously true?

```text
Answer: YES.
```

The two statements operate at different layers and never collide:

```text
PSU-002 L517-539 — "References provide Identity only."
  Layer: reference PAYLOAD. A reference contains
  {ContractType, RecordId} (L481-497) and provides no
  meaning, confidence, ranking, importance or relationship
  semantics.

PSU-007 L97-111 — "References are knowledge artefacts.
  References are not merely storage pointers."
  Layer: reference STATUS. References are substrate citizens
  whose resolution is a knowledge/lifecycle/traversal
  activity.
```

Both hold simultaneously in the reading **a reference is an
artefact whose payload is identity**. Corroboration:

```text
ADR-0140 IR-3 (L587-591): references never embeddings — content
  is never embedded in place of a reference. This requires
  references to be real, typed substrate constructs (status)
  whose content is a pointer-equivalent identity (payload).
ADR-0140 IR-4: cross references are typed by target contract —
  matches PSU-002's ContractType field exactly.
ADR-0140 IR-5: reference integrity is structural; semantic
  integrity stays with semantic services — the payload/status
  split at schema grade.
ADR-0142 R-1 (L434-440): artefacts addressable by ratified
  identity regardless of placement — identity-only payload,
  location-independent status.
```

No architectural contradiction remains. The prior framing of
CR-02 as a "direct inter-PSU contradiction" was an artefact of
reading both statements at the same layer.

```text
Classification: RESOLVED (by reconciliation reading; pending
authority recording — see Deliverable 5, RC-02).
```

---

# CR-03 — Reference Resolution Locus (Core vs Discovery)

```text
Answer: RESOLVED — the concerns are already separate, in both
doctrine and implementation.
```

Doctrine:

```text
PSU-007.1 (L125-136): "Identity references, locator references,
registry references and discovery references represent distinct
reference classes with different resolution semantics."
PSU-007.3 (L269-276): weak-reference resolution uses candidate
discovery and selection "rather than direct identity lookup".
PSU-007.4 (L326-333): resolution should reuse candidate-selection
principles rather than introducing a separate architecture.
PSU-002 L503-513: Core supports Reference Validation, Reference
Resolution, Batch Resolution, Reference Traversal — deterministic
identity-reference operations.
ADR-0126: discovery constructs candidates.
```

The class taxonomy assigns each resolution kind to its owner:
identity references → Core (deterministic lookup); weak/discovery
references → Discovery (candidate construction). PSU-002's
"Core owns Reference Resolution" is true **of the identity class**;
the discovery routing of PSU-006.18/PSU-007.3 is true **of the
weak/discovery classes**. No overlap conflict remains.

Implementation corroboration — the split already exists in code:

```text
Deterministic lookup path: hub get_entry(category, name) exact-key
  (hub.py L388-404); abyss version registries
  (natos/abyss.py L502-587); plugin identity parsing
  (plugin_identity_contract.py L128-148).
Candidate/discovery path: cognition resolver key-candidate
  expansion (resolve.py L76-111); shorthand resolution with
  injected lookup (plugin_identity_contract.py L179-205);
  plugin registry discovery via entry points (discovery.py
  L149-843).
```

```text
Classification: RESOLVED (by class separation; pending authority
recording — see Deliverable 5, RC-03).
```

---

# Layered Model — does it fully reconcile the conflict?

```text
Identity             — what a thing is (ratified identity;
                       version-inclusive where doctrine says so:
                       plugin §6.3 "version is part of identity")
Locator              — where/how it is currently reachable
                       (ADR-0142 D-4: operational, no semantic
                       standing; PSU-007.10: locator information,
                       not identity)
Discovery Expression — how a class of things may be found
                       (PSU-007.2/.3: candidate classes resolved
                       through discovery and selection)
```

Yes — fully, at the evidence level:

```text
Every examined doctrine element fits one layer without remainder:
  PSU-002 payload rule        → Identity layer
  PSU-006.18 routing          → Locator/Discovery layers
  PSU-007.1 classes           → the layer taxonomy itself
  ADR-0140 IR-2/IR-3/IR-4/IR-5 → Identity payload, typed
                                 references, structural integrity
  ADR-0142 R-1/D-4            → identity vs locator separation
  ADR-0144 D-1                → locator consumed by placement
  Implementation              → three-term enforced separation
                                (shorthand / identity / address)

The formal concept boundary (where each layer begins, ends,
intersects) is not ratified anywhere and remains ED-30's
registered space (KQ-01..KQ-05) — a boundary-definition task,
not a contradiction.
```

```text
Classification of the layered model: Partially Resolved —
fully supported by evidence (see Deliverable 5, RC-02/RC-03),
formally owned by ED-30 for boundary definition. Nothing
further is required from core architecture.
```

---

# Closure Summary

```text
CR-02:  Resolved — reconcile as payload/status layering.
CR-03:  Resolved — reconcile as reference-class ownership split.
Residual: concept-boundary definition only → ED-30 (unchanged).
Architectural contradiction remaining: NONE.
```
