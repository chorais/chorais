# ECOS-E:9 — Capability Versioning Report

Work Unit: ECOS-E:9
Status: Executed — awaiting authority disposition

Origin: E9-7

## Problem

Capability advertisements evolve. Redis may gain delete; SQLite may gain
namespace-filtered retrieve; new backends may appear with capabilities the
first consumers never anticipated. Without versioning rules, a capability
map is a compatibility hazard: consumers written against one generation of
advertisements silently misread the next.

## Versioning model

### 1. Versioned capability mapping

The `capabilities()` mapping carries an explicit version key
(`capabilities_version`) in its returned map, and the registry-projected
`capabilities_contract` (Declaration Report) preserves it. Consumers may
branch on the version; providers may not omit it once the convention is
ratified. Alternative considered: schema-versioning the contract projection
instead. Chosen: version at the source (`capabilities()`) and propagate —
the projection is a view, and views should not mint their own versions.

### 2. Additive evolution only

Capability vocabulary evolves **additively**:

- New keys may be added.
- Existing keys may not be removed or redefined within a version.
- A semantic change to an existing key's meaning requires a version bump
  and an ADR-level decision (capability vocabulary is governed — see ADR
  Impact Assessment; the controlled vocabulary follows the ADR-0102
  pattern).

### 3. Tolerant readers

Consumers **ignore unknown capability keys**. An unknown key is never an
error; it is forward compatibility. Consumers act only on keys they know;
`required` capability checks fail only on *known-required, absent* — not on
unknown-to-the-consumer advertisements.

### 4. Vocabulary extension

New capability names enter the vocabulary through the extensible
registration precedent (`register_extensible_capability`, the ADR-0102
matching-engine pattern) — not by ad-hoc string adoption. This keeps the
vocabulary enumerable and auditable: at any time, the set of legal
capability names is discoverable, not folklore.

### 5. Failure is loud, never silent

A `required` capability mismatch fails at admission or resolution with a
typed diagnostic naming the capability, the backend, and the requirement
source (Negotiation Report §5). Version mismatch behaves identically: a
consumer requiring a capability the advertisement generation cannot express
rejects loud. **No migration ever degrades silently** — the standing
anti-patterns are the `delete_json` silent no-op and the `read_json`
wrong-key fallback, both scheduled for removal.

### 6. Registry identity impact (warning of record)

`regenerate_core_hashes.py` lifts `capabilities_contract` into the provider
identity payload. Consequence: **changing a provider's capability
declaration changes its registry identity hash.** This is correct (identity
should track advertised behaviour) but operationally significant:

- capability edits are identity-affecting changes and must be made
  deliberately, with hash regeneration;
- a capability-growth release (e.g. SQLite gaining `supports_delete`) is a
  provider identity migration, and downstream pinning on hashes will see a
  change.

This is recorded as a versioning constraint, not a defect.

## Migration behaviour

| Change | Consumer behaviour | Provider behaviour |
|---|---|---|
| Capability added to a provider | Tolerant readers unaffected; consumers may newly match | Bump `capabilities_version`; regenerate registry hashes |
| New capability name introduced | Ignored until consumer adopts | Register via extensible vocabulary |
| Key redefined | Prohibited within a version | Requires version bump + authority-ratified vocabulary change |
| Capability removed | Prohibited (additive only) | Requires supersession-level decision |

## Constraint compliance

- **C-1:** versioning governs advertisement shape, not semantics.
- **C-2:** versioning is execution-blind.
- **C-3:** additive evolution preserves the five-method contract floor.
- **C-4:** versioning makes absence expressible across generations — a
  capability that appears later is distinguishable from one that never
  existed.
