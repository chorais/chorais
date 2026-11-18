# ECOS-E:8C — Ownership Model Report

**Work Unit:** ECOS-E:8C — Memory Composition & Sharing Model
**Deliverable:** Ownership Model Report (SPC-4, GOV-5)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: ADR-0107…0111 (normative); E:8B Topology Recommendations
(ownership findings); FC-005 Memory Ownership Report (ownership gap);
APS-MEM-001 AP-7/AP-9; code evidence cited by path/line.

---

## Starting position (ratified)

E:8B observed: below the declaration, memory is unowned — space owner =
deployment declaration (by default), entry owner = nobody, sharing owner
= nobody. FC-005 recorded ownership as *layered but discontinuous*. The
ratified direction (E:8B recommended target, consumed by this design):
space ownership = declaration; entry ownership = producing execution
identity; sharing ownership = declared. ADR-0111 adopted: providers own
storage; the boundary owns carriage; executions own their identities.

## Ownership rules per space kind (SPC-4)

| Kind | Owner | Basis |
|---|---|---|
| S-1 Persona Space | The persona declaration | Persona id is declared, stable, registry-unique |
| S-2 Scena Space | The scena declaration | Scena id declared; `scena extends` is lineage, not ownership |
| S-3 Assembly Space | The assembly declaration | `assembly_id` immutable in `ExecutionContext` (`context.py` L465–469) |
| S-4 Shared Lane | The declaring construct (its owner) | A lane is owned by whoever declares it; grants are the owner's acts |
| S-5 Global Space | The deployment | Deployment owns provider declaration values (FC-003A model, normative) |

Entry-level: every record in any space is attributed to its producing
execution (execution-unique identity) with scoping labels
(persona/scena where declared) per ADR-0111 — attribution, not access
control. Providers never derive ownership (ADR-0109 invalid concerns).

## Ownership rule determinations (GOV-5)

- **Can ownership be shared? No.** Every space has exactly one owner.
  Co-tenancy (multiple principals accessing one space) is *granted
  access*, never co-ownership. This prevents the unowned-sharing
  condition E:8B recorded (P-B5: "nobody / everyone").
- **Can ownership change? No — not at runtime.** Ownership is bound to
  the owning declaration. Change occurs only by declaration revision
  across a deployment revision. Runtime ownership transfer would
  recreate the discontinuity FC-005 recorded.
- **Can ownership be delegated? Write access, yes; ownership, no.** An
  owner may grant another principal *write* access to a space (a
  delegated-write grant) while retaining ownership, attribution
  responsibility, and revocation authority. Ownership delegation is not
  supported — there is no evidence of a need and it complicates
  revocation semantics.
- **Can ownership be inherited? No — access may be inherited via
  declared lineage.** `scena extends` may grant an extending scena
  *access* to the extended scena's space through a declared composition
  reference, subject to the owner's visibility policy. Inheritance
  carries access, never ownership.

## Ownership boundaries (ratified, unchanged)

| Concern | Owner | Source |
|---|---|---|
| Storage semantics | Providers | ADR-0109 |
| Carriage / attribution / promotion | Memory Boundary | ADR-0110, ADR-0111 |
| Execution identities | Executions | ADR-0111 |
| Space ownership | Declaring constructs | This design |
| Sharing grants | Space owners | This design |
| Namespace policy | E:8C (this concern) → ADR-0112 | ADR-0110 non-responsibilities |
| Lifecycle / retention / eviction | E:8D | Commission non-scope |

## Disposition

| Acceptance | Outcome |
|---|---|
| SPC-4 Space ownership assessed | Per-kind owner table; singular ownership; declaration-bound |
| GOV-5 Ownership governance assessed | Owner-only share/delegate; access-inheritance via lineage; no runtime transfer |
