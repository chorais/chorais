# ECOS-F:10:0 — D-3: Surface Interaction Model

> Deliverable of ECOS-F:10:0 — Platform Surface Definition Review
> (commission AUTHORITY-ECOS-F-10-0-COMMISSION-01 §4 D-3; review only).
> Executor: Fugue agent · Date: 2026-11-30 · Read-only: no lattice writes.
> Commission question served: Q2 (AC-10-0-1, AC-10-0-2).
> Grounding: the model below is written against the actual validated
> estates read this session in the lattice repository (`internal/`,
> `cmd/`), not against abstract descriptions.

## 1. Estate ground truth (verified this session)

| Estate | Namespace | Package (`internal/`) | Files | CLI (`cmd/`) |
|---|---|---|---|---|
| Understanding (F:8) | `ecos/understanding` | `understanding` | admission, artefact, boundary, evidence, identity, provenance, provider, replay, resolve, trust, understanding_test | `understanding` |
| RE-EVALUATE (F:9) | `ecos/reeval` | `reeval` | admission, artefact, engine, evidence, governance, identity, inputs, outcomes, replay, trust, reeval_test | `reeval` |
| Lifecycle (F:9) | `ecos/lifecycle` | `lifecycle` | admission, artefact, construct, evidence, governance, identity, integration, kinds, progression, projection, review, scheduling, stimulus, lifecycle_test | `lifecycle` |
| Register / certification platform-adjacent machinery | Register estate | `registryseam`, `certify`, `assertion`, `provenance`, `record`, `contract`, `harness`, `query`, `store`, `semantic`, `discovery`, `determination`, `authoritytrust`, `invocation`, `assessment`, `behaviour`, `behaviourgen`, `evolution`, `fabric`, `restartcheck`, `registergen` | — | `registergen`, `certify`, `conformance`, `lattice`, `behaviourgen`, `semantic-matrix`, `restartcheck` |

Repository truth at execution: `go build ./...` PASS; `go vet ./...`
PASS; `go run ./cmd/registergen -verify` → **REGENERATION GATE: PASS
(empty diff)**, Register Revision 14 unchanged.

## 2. Interaction classes

Every platform-surface ↔ estate interaction is classified into exactly
one of three classes. The classification is the F:10 specification
obligation for each future surface element.

### Class C — Consume (permitted)

The surface reads estate state, artefacts, evidence or CLI behaviour
without modification. Consumption never alters behaviour.

Examples: packaging reads the estate to produce distributable
artefacts; observability reads operational outcomes; deployment
verifies estate presence; configuration supplies store/registry seam
locations already accepted at invocation level.

### Class S — Supply (permitted, constrained)

The surface provides operational inputs (configuration, credentials,
environment) to the estate. Supply is constrained: the supplied value
may only select among behaviours the estate already exposes; it may
never enable a behaviour the estate refuses, and it may never
constitute a trust evaluation.

Examples: configuration providing the Store seam location; secrets
provisioning credentials for operational access; deployment placing
the register state.

### Class X — Cross (prohibited)

Any interaction that would modify capability semantics, create or alter
lineage/provenance/progression, constitute or simulate a governance
act, introduce trust content into any estate, or bypass a certified
surface. Class-X interactions are named so later specification work can
dark-test against them.

## 3. Per-estate interaction model

### 3.1 `ecos/understanding`

| Surface | Class | Interaction | Constraint |
|---|---|---|---|
| PS-1 Deployment | C | Install an instance; verify artefact admission surface present | No artefact creation at deploy time |
| PS-2 Configuration | S | Store/registry seam locations; provider configuration | Configuration never admits artefacts (admission remains estate-owned and fail-closed) |
| PS-3 Authentication | — | **None.** No interaction with understanding estate | PB-3: operator legitimacy only |
| PS-4 Secrets | S | Credentials for operational access to store/registry | PB-2: secrets never enter provenance/trust; never persisted in evidence |
| PS-5 Packaging | C | Package the estate's artefact/integrity state | Must reproduce certified artefacts byte-for-byte |
| PS-7/PS-8 Operations/Observability | C | Read operational outcomes of admission/refusal | Refusals are surfaced, never retried with mutated inputs at the platform plane |

**Doctrine preserved:** Understanding Boundary Clause and BC-1..BC-8
untouched; no Understanding regeneration (F:9 VT-7 posture carried);
provenance/AppendOnlyLineage read-only.

### 3.2 `ecos/reeval`

| Surface | Class | Interaction | Constraint |
|---|---|---|---|
| PS-1 Deployment | C | Deploy instance with engine present | No engine execution at deploy time |
| PS-2 Configuration | S | Operational parameters (store location, request-source settings) | Configuration must not alter the nil-resolver fail-closed posture, zero-grant-path structure (REQ-9-05), or governance routing (REQ-9-04) |
| PS-4 Secrets | S | Operational credentials only | Trust model untouched: trust remains use-time; no secret becomes trust input |
| PS-5/PS-6 Packaging/Distribution | C | Package engine + pinned-replay integrity state | Pinned replay digests (REQ-9-08) must survive packaging byte-for-byte; digest-depth limitation (VL-10 lineage, O-1) carried as known assurance limitation, not platform-resolved |
| PS-7/PS-8 Operations/Observability | C | Observe engine outcomes, replay verification, refusals | Outcomes remain in the closed RO-1..RO-5 space; operators cannot invoke or simulate reconsideration |

**Doctrine preserved:** zero grant paths (no surface can produce
`executed=true`/`grants=true` — PB-9); RI-5 stimulus-event fail-closed
posture untouched; pinned replay integrity; Assessment Never Grants →
Re-Evaluation Never Grants → Governance Determines.

### 3.3 `ecos/lifecycle`

| Surface | Class | Interaction | Constraint |
|---|---|---|---|
| PS-1 Deployment | C | Deploy instance with lifecycle machinery present | No lifecycle progression at deploy time |
| PS-2 Configuration | S | Scheduling parameters (declarative, deterministic, certified-state constrained) | Scheduling remains declarative; runtime scheduling never becomes planning (F:9 D-2 doctrine); configuration is never a stimulus source bypassing admissibility (RI-5 carried) |
| PS-3 Authentication | — | **None.** | PB-3 |
| PS-4 Secrets | S | Operational credentials only | Never enters review state; trust refusal during open review preserved (VT-5 posture) |
| PS-5/PS-6 Packaging/Distribution | C | Package machinery + progression evidence integrity | Progression audit records (M7-8) must survive packaging unchanged |
| PS-7/PS-8 Operations/Observability | C | Observe stimulus consumption, review states, progression; restart verification via `restartcheck` posture | Progression remains governed/auditable/monotonic; operators cannot inject progression steps or lift pauses |

**Doctrine preserved:** SR-1..SR-7 and BX-9-1..BX-9-9; progression
terminates only in Record Outcome / Re-Evaluation Outcome / Governance
Act; Understanding consumed but never regenerated.

### 3.4 Register / certification platform-adjacent machinery

| Surface | Class | Interaction | Constraint |
|---|---|---|---|
| PS-2 Configuration | S | Register state location for deployment | Register Revision 14 lineage preserved; no operational write path |
| PS-5 Packaging | C | REGENERATION GATE as packaging-integrity precedent | Gate must pass empty-diff on any packaged artefact (PB-12) |
| PS-7 Operations | C | Restart/health verification (`cmd/restartcheck` posture) | Restart never re-computes governance outcomes |

## 4. Prohibited-interaction register (Class-X catalogue, for dark-testing)

X-1 Platform-initiated capability execution that mutates authority state.
X-2 Configuration value that enables a refused/fail-closed behaviour.
X-3 Secret or credential content entering any lineage, provenance,
evidence, replay-digest or progression record.
X-4 Operator action creating a governance-equivalent record (register
write, pause lift, progression step, reconsideration).
X-5 Packaging divergence between repository truth and distributed
artefact.
X-6 Operational telemetry consumed as assessment input by any estate.
X-7 Authentication/identity artefacts treated as trust evidence by any
estate.
X-8 Deployment-time or restart-time recomputation of certified outcomes.
X-9 Any surface bypassing a certified CLI/API path to reach estate
internals.

## 5. Adoption recommendation

The Authority is asked to adopt the three-class interaction model
(C/S/X), the per-estate tables (§3) and the Class-X catalogue (§4) as
the binding Surface Interaction Model for F:10 specification work, with
X-1..X-9 designated dark-test targets for the F:10 verification estate.

*End of D-3.*
