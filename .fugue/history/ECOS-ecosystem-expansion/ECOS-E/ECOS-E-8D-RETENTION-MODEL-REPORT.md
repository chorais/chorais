# ECOS-E:8D — Retention Model Report

**Work Unit:** ECOS-E:8D — Memory Lifecycle, Persistence & Recovery Model
**Deliverable:** Retention Model Report (D-2; LIF-3)
**Tranche:** ECOS-E
**Classification:** Design Assessment — advisory; adoption decisions reserved to authority
**Authority:** figurativelycthulhu (closure reserved)

Design basis: E:8C topology (singular declaration-bound ownership per
space; owner grants access; Ownership ≠ Access), ADR-0110 (boundary
owns persistence), code evidence: retention governance today is a
single write-time payload-key check (`runtime/memory_governance.py`
L96–98 — `memory_retention_requires_flag`); `retention_hint
(short|medium|long)` is declared and validated but storage-inert
(`runtime/scena_invocation.py` L754–758, no functional consumers);
no post-write retention enforcement exists anywhere.

---

## Retention decision rights (D-2: who decides, removes, retains)

- **Retention policy is declared by the space owner** at declaration
  time — consistent with E:8C singular ownership (exactly one owner per
  space; access grantable; ownership not transferable). Retention is an
  owner declaration fact, like visibility and sharing.
- **Removal (deletion/expiry) is owner-governed.** No principal may
  delete or expire another space's records without a grant; grants
  confer access, not ownership (E:8C), and therefore never confer
  retention authority by default.
- **The boundary enforces declared retention** (policy evaluation at
  the boundary per ADR-0110); **substrates implement mechanics only**
  (TTL settings, eviction) — providers remain lifecycle-semantics-free
  and governance-neutral (ADR-0109), implementing configured expiry
  mechanics where declared but never deciding meaning.

## Per-space retention expectations (S-1…S-5)

| Space | Default retention class | Rationale | Survivor discipline |
|---|---|---|---|
| **S-1 Persona Space** | Long — persistent default | Persona memory is the platform's long-lived knowledge surface; retention survives executions and sessions by declared default. | Owner-declared expiry; deletion is explicit, never ambient. |
| **S-2 Scena Space** | Medium — scena-lifecycle-anchored | Retention anchored to the scena construct lifecycle (active → completed → archived). Replay-relevant records carry replay-deterministic identity (ADR-0111) so completed-scena memory remains selectable. | Expiry may be inherited from the scena lifecycle declaration. |
| **S-3 Assembly Space** | Medium — assembly-engagement lifetime | Records persist for the assembly's engagement; archival after declared completion. | Owner (assembly construct) declares; expiry inherited from assembly declaration. |
| **S-4 Shared Lane** | Explicit only — no default persistence | Sharing is explicit per E:8C (INV-8C-1); a lane exists only by owner declaration, and its retention class is declared with the lane. No ambient persistence for shared surfaces. | Retention declared at grant/lane declaration time; revocation of the lane declaration ends retention. |
| **S-5 Global Space** | Long/Permanent — write-restricted, attribution mandatory | Global records exist only through explicit declaration and governance (E:8C INV-8C-2; ambient globality rejected). Retention default is long; permanence only by explicit owner declaration. | Expiry overrides require owner action; attribution mandatory for any record claiming permanent retention. |

## Continuity with declared surfaces

- The inert `memory_write_policy.retention_hint (short|medium|long)`
  (`scena_invocation.py` L754–758) is the natural declaration carrier
  for record-level retention class once lifecycle is implemented:
  `short|medium|long` map onto the retention classes above, resolving
  within the bounds declared by the space owner. Its disposition
  (consume-as-carrier vs retire) is routed to implementation with this
  report as design input.
- The governance enforcer's `memory_retention_requires_flag`
  (`memory_governance.py` L96–98) already anticipates retention
  declarations as write-time payload gates — the enforcement seam
  exists; the policy semantics do not yet.
- No post-write retention enforcement exists anywhere in the codebase
  (negative evidence); this model defines the target, not current
  behaviour.

## Answering the commission's questions

- **How long should memory survive?** Per the space's declared
  retention class (table above); never ambient, never implicit.
- **Who decides?** The space owner, at declaration time; record-level
  `retention_hint` resolves within owner-declared bounds.
- **Who can remove it?** The owner (directly) or a granted principal
  (within grant scope, operation-time governance-checked).
- **Who can retain it?** The owner; retention extension is an owner
  act and cannot be acquired by write access alone.

## Disposition

| Acceptance | Outcome |
|---|---|
| LIF-3 Retention model assessed | Owner-declared per-space retention classes; S-1…S-5 expectations determined; inert `retention_hint` identified as declaration carrier; boundary-enforced, substrate-mechanical split |
