# ECOS-E:10 — Capability Evolution Model Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-5 (Capability Evolution Model)

## Problem

The capability *vocabulary* — the set of legal capability names and value
shapes — evolves independently of any single provider. ADR-0114 fixes the
versioning rules (additive evolution, tolerant readers, controlled
vocabulary, loud failure; removal prohibited absent supersession). This
report defines the vocabulary evolution processes and assesses their
relationship to those rules explicitly, as the commission requires.

## Relationship to ADR-0114 versioning rules (mandatory assessment)

All four evolution processes below operate strictly within ADR-0114
Determination 7:

| Process | ADR-0114 rule consumed | Compliance mechanism |
|---|---|---|
| Extension | Additive evolution | New names via controlled-vocabulary registration; existing keys untouched |
| Deprecation | Tolerant readers + loud failure | Deprecation marks, never removal; consumers informed, not broken |
| Replacement | Additive + controlled vocabulary | New key added alongside old; old key deprecated; removal only via supersession |
| Supersession | Removal prohibition exception | Authority-level act; ADR corpus records the successor mapping |

No process in this report amends ADR-0114. The assessment concludes:
**the four processes are fully expressible under the ratified versioning
rules; no clarification, extension or successor ADR is required for
vocabulary evolution itself.** [Claim about sufficiency — supported by
E-S: ADR-0114 Determination 7 text; no observed pressure exceeds it]

## Extension (EVO-2)

New capability names enter through the extensible-registration precedent —
the ADR-0102 matching-engine pattern (`register_extensible_capability`).
This keeps the vocabulary enumerable and auditable at any time. [Evidence:
E-S — ADR-0102 pattern in codebase; E:9 Capability Versioning Report §4]

Observed extension pressure already exists in the memory family and is
additively expressible:

- CED-16: mutation–persistence metadata interaction (TTL
  clearing/transfer, DEL synthesis on expiry, expiry propagation,
  overwrite semantics) — maps to Class C declarative facts. [Evidence:
  E-S — delta ledger L85]
- CED-15: approximate-retrieval fidelity conditions (index state, scan
  strategy, tenant interference) — maps to condition-bearing Class C
  declarations, with the protocol-vocabulary question remaining ROUTED to
  AE-7 (unchanged). [Evidence: E-S — delta ledger L84]
- CED-13: persistence loss-bound attributes and configuration/deployment
  conditions — maps to `durability_conditions` Class C facts. [Evidence:
  E-S — delta ledger L82]

None of these pressures force a vocabulary change beyond additive
extension at implementation time; none is authorised now.

## Deprecation (EVO-4)

- A deprecated capability name remains legal, declared, and consumed —
  flagged as deprecated in vocabulary metadata.
- Deprecation never changes runtime behaviour (loud failure semantics
  unchanged); it is a governance annotation.
- Misadvertisement findings may effectively deprecate a claim (Faiss
  `index:"faiss-compatible"`); formal deprecation is the corrective
  pathway: correct the declaration or demonstrate the behaviour.

## Replacement and supersession (EVO-4, continued)

- Replacement = new name + deprecation of old name, both additive; the old
  name survives until a supersession act removes it.
- Supersession = authority act replacing a vocabulary element; it is the
  only removal pathway and requires ADR-corpus recording. This report
  neither triggers nor designs any supersession.
- Identity-affecting vocabulary changes (a key whose value semantics
  shift) are deliberate migrations under the registry-hash discipline.

## Versioning interaction

Vocabulary evolution and per-provider versioning compose: a vocabulary
extension may appear first in one provider's `capabilities()` output; its
`capabilities_version` bumps if the provider's own consumers branch on
shape. Vocabulary evolution never forces a version bump on unaffected
providers (tolerant readers).

## Constraint compliance

No capability-model change; no protocol change; ADR-0114 untouched. The
conclusion "no ADR action required for vocabulary evolution" is an
assessment output for the ADR Impact Assessment, not an authorisation.
