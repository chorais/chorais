# ECOS-F:10:0 — D-1: Platform Surface Model

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-1; review only —
> no implementation authorised).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission questions served: Q1, Q2, Q3 (AC-10-0-1, AC-10-0-2).

## 1. Method

The candidate surface inventory was assembled from three evidence
classes, all read this session: (a) the commission's mandated surface
list (act §5 TO-1..TO-5: deployment, configuration, secrets,
authentication, packaging; TO-6 operator-facing surfaces); (b) the
actual validated capability estate in the lattice repository
(`internal/understanding`, `internal/reeval`, `internal/lifecycle` with
their CLI entry points `cmd/understanding`, `cmd/reeval`,
`cmd/lifecycle`, plus platform-adjacent CLIs `cmd/registergen`,
`cmd/certify`, `cmd/conformance`, `cmd/restartcheck`); and (c) the
certified boundary estate carried from F:8/F:9 (consumption-only
posture, trust use-time only, SI-1 single-node, zero grant paths).
No surface is defined here that has no identifiable consumer in the
validated estate; no capability behaviour is redefined.

## 2. Q1 — What constitutes a Platform Surface

**Definition (proposed for F:10 adoption):**

A **Platform Surface** is an operator-facing executable or declarative
control point that makes the already-validated capability estate
(`ecos/understanding`, `ecos/reeval`, `ecos/lifecycle`) deployable,
configurable, operable and observable in production conditions,
**without modifying the semantics, governance posture, or evidence
behaviour of any validated capability**.

Three properties distinguish a Platform Surface from a capability:

| Property | Capability (owned by F:8/F:9 estates) | Platform Surface (owned by F:10) |
|---|---|---|
| Authority | Produces or consumes assessment/evidence; bound by governance doctrine | Operates the machinery that produces/consumes; bound by operational doctrine |
| State | Creates lineage, provenance, progression records | Creates deployment/configuration/operational records only |
| Trust | Trust content is evaluated use-time, never persisted | Handles credentials/protective material without ever becoming a trust evaluator (F10-R-2) |
| Change | Modified only through certified work units | Modified through operator-controlled, auditable configuration and packaging |

The test for surface membership: *"Does operating this surface require
or alter any certified capability behaviour?"* If yes, it is not a
surface — it is a capability concern and is out of F:10 scope.

## 3. The Platform Surface taxonomy (PS-1..PS-8)

### PS-1 — Deployment Surface

- **Definition:** the mechanism by which a validated, packaged estate
  instance is installed and initialised in a target environment.
- **Grounding:** the estate is currently a single Go module
  (`lattice`) with CLI entry points; deployment is the governed act of
  standing up an instance of that module against a Store seam and
  Registry state.
- **Owns:** deployment model (single-node per SI-1), instance
  initialisation, environment placement, deployment verification.
- **Must not:** create new runtime topology (no distributed execution —
  SI-1); alter capability init behaviour.

### PS-2 — Configuration Surface

- **Definition:** the formal, declarative, auditable model by which
  operational parameters are supplied to the deployed estate.
- **Grounding:** capabilities already accept operational inputs (store
  location, register state, trust use-time posture); today these are
  invocation-level rather than a governed configuration plane.
- **Owns:** configuration schema, configuration provenance (what was
  configured, when, by whom, under which authority record), configuration
  validation.
- **Must not:** become a quasi-governance state store; encode trust
  decisions; mutate lineage or progression records (F10-R-6, D-6).

### PS-3 — Authentication Surface

- **Definition:** the operational mechanism establishing *who is
  operating the platform* for administrative and operational actions.
- **Boundary note (Q4):** authentication answers "is this a legitimate
  operator?"; identity (as a capability — attested, portable identity
  across estates) remains an F:12 candidate (D-4). Authentication here
  is platform-plane only.
- **Owns:** operator credential verification for administrative actions,
  authentication failure handling (fail-closed).
- **Must not:** create or evaluate capability trust; leak into
  provenance or lineage; expand into identity architecture (F10-R-3).

### PS-4 — Secrets Surface

- **Definition:** the handling discipline for protective material
  (credentials, keys, tokens) required for operation.
- **Doctrine anchor:** "Secrets protect operation. Secrets do not
  create trust" (opening act §7 F10-R-2 response).
- **Owns:** secrets provisioning to the deployment, secrets lifecycle
  (rotation, revocation), absence-of-persistence guarantees (secrets
  never enter lineage, provenance, evidence, replay digests, or
  configuration records).
- **Must not:** become a trust-evaluation system; persist anywhere in
  the certified evidence estate.

### PS-5 — Packaging Surface

- **Definition:** the deterministic, verifiable mechanism producing
  distributable artefacts of the validated estate.
- **Grounding:** the REGENERATION GATE (`cmd/registergen -verify`,
  empty-diff, byte-reproducible CLI behaviour demonstrated through the
  F:9 estate) is the existing packaging-integrity precedent; packaging
  generalises that discipline to distribution.
- **Owns:** artefact construction, artefact verification, build
  reproducibility, version provenance of every packaged capability.
- **Must not:** package capability states that are not certified;
  diverge packaged artefacts from repository truth (F10-R-5, D-6).

### PS-6 — Distribution Surface

- **Definition:** movement of packaged artefacts from build origin to
  deployment target with integrity evidence. *(Additional surface —
  not enumerated in the commission list; proposed for adoption.)*
- **Rationale:** packaging (PS-5) and distribution are distinct failure
  domains; conflating them would place transport integrity inside
  artefact construction.
- **Owns:** distribution channels, integrity verification at receipt,
  distribution records.
- **Must not:** modify artefacts in transit; carry identity/federation
  semantics (F12-B territory).

### PS-7 — Operations Surface

- **Definition:** the day-to-day operator control plane: startup,
  shutdown, restart, health verification, log/telemetry access.
- **Grounding:** `cmd/restartcheck` already evidences a restart-verification
  posture; operations generalises it.
- **Owns:** operational procedures, health/readiness checks, operational
  event records.
- **Must not:** provide paths around governance (F10-R-4); execute or
  simulate any governance act.

### PS-8 — Observability Surface

- **Definition:** operator-facing visibility into the operating estate
  (what ran, what failed, what was refused). *(Additional surface —
  proposed.)*
- **Rationale:** operational readiness cannot be demonstrated (Q8,
  M-8 candidate frame) without operator-visible evidence of platform
  behaviour; without an explicit surface, observability would leak
  ad hoc into every other surface.
- **Owns:** operational logging discipline, event visibility, the
  boundary between operational records and certified evidence records.
- **Must not:** transform operational observation into assessment
  (no evaluation, no scoring, no re-evaluation triggering).

## 4. Q2 — Surfaces required to operate the validated estate in production conditions

| Estate | Production-condition requirement | Serving surfaces |
|---|---|---|
| `ecos/understanding` (F:8; artefact admission, provenance, replay, trust use-time, boundary) | Deployable instance; configuration for store/registry seams; packaging that preserves artefact integrity; operational visibility of admission/refusal | PS-1, PS-2, PS-5, PS-7, PS-8 |
| `ecos/reeval` (F:9; engine, zero grant paths, pinned replay, fail-closed admission) | Same, plus: configuration must never alter the nil-resolver fail-closed posture or replay pinning; packaging must preserve pinned-replay digests | PS-1, PS-2, PS-5, PS-6, PS-7, PS-8 |
| `ecos/lifecycle` (F:9; stimulus, scheduling, review, projection, progression) | Same, plus: scheduling configuration must remain declarative/deterministic/certified-state constrained; operators must never become a stimulus source that bypasses admissibility | PS-1, PS-2, PS-5, PS-7, PS-8 |
| Cross-estate (Register Revision 14, REGENERATION GATE, certification estate) | Packaging/distribution that reproduces the certified state byte-for-byte; operational restart verification | PS-5, PS-6, PS-7 |

Authentication (PS-3) and secrets (PS-4) serve the operator plane for
all four rows; they never enter the capability planes.

## 5. Q3 — Explicit F:10 exclusions (surface-level)

The following are **not** Platform Surfaces and are out of F:10 scope:

1. **Identity architecture** — F:12 candidate (mandate revision F12-A).
2. **Snapshot Runtime** — F:12 candidate (F12-A).
3. **Sub-Lattice Realisation / Discovery / Trust / Lineage / Replay /
   Consumption** — F:12 candidates (F12-B).
4. **Concurrency architecture, Sharding, Snapshot Distribution,
   Runtime Scale Controls** — F:12 candidates (F12-C; not presently
   assumed foundational).
5. **Distributed execution of any kind** — pause-gated; SI-1;
   explicitly excluded by the opening act §6.
6. **Any capability semantics** — Understanding, Re-Evaluation,
   Lifecycle behaviour is consumed, never redefined (TO-7).
7. **Certification/validation machinery changes** — CP-4 floor
   conclusions are not revisited (opening act §6).

## 6. Adoption recommendation

The Authority is asked to adopt, at :10:0 review, the taxonomy
**PS-1..PS-8** as the authoritative Platform Surface model for F:10,
noting that PS-6 (Distribution) and PS-8 (Observability) are
executor-proposed additions beyond the commission's enumerated list,
grounded in the Q2 production-condition analysis (§4).

*End of D-1.*
