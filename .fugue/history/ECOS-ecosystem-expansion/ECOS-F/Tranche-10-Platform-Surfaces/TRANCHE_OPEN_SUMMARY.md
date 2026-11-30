# ECOS-F:10 — Platform Surfaces · Tranche Open Summary

> Informational and non-authoritative (FM-M1). The authoritative records
> of this tranche remain the session log (`session-log.md` — also the
> TIER-3 charter-of-record), `DECOR.md`, ADRs, and authority records.

## Purpose

ECOS-F:10 establishes the operational platform surfaces required for
governed operation of the already-certified capability estate. The
capability estate delivered by ECOS-F:8 (Understanding) and ECOS-F:9
(RE-EVALUATE engine, `ecos/reeval`; lifecycle machinery,
`ecos/lifecycle`) now needs to be deployable, configurable, operable and
governable in operation. The governing question of the tranche is:
**"Can the validated capability estate be safely deployed, configured,
operated and governed?"** The programme transitions from Capability
Realisation toward Operational Realisation.

## Success Criteria

- The mandated platform surfaces are defined and realised: deployment,
  configuration, secrets handling, authentication and operational trust
  boundaries, packaging and distribution, and operator-facing platform
  surfaces (TO-1..TO-6).
- All certified architectural boundaries established by F:8 and F:9 are
  preserved (TO-7); CP4-C1..CP4-C8 remain satisfied.
- The milestone expectation **M-8 Platform Operational Readiness** is
  defined (final wording is an F:10 responsibility) and pursued to
  achievement through the programme's specification → realisation →
  certification → validation pattern.
- No non-objective is violated (see Out of Scope).
- Tranche closure is an Authority act following the established pattern.

## In Scope

- Operational deployment model (TO-1).
- Configuration model (TO-2).
- Secrets-handling requirements (TO-3) — secrets protect operation;
  secrets do not create trust.
- Authentication and operational trust boundaries (TO-4) —
  authentication and identity are distinct concerns.
- Packaging and distribution requirements (TO-5).
- Operator-facing platform surfaces (TO-6) — administrative access does
  not invalidate governance doctrine.
- Boundary preservation across F:8/F:9 certified surfaces (TO-7).
- Identification (not realisation) of interactions with F:12 candidate
  capabilities (Identity, Snapshot Runtime, Sub-Lattice Realisation),
  routed to F:12 review.

## Out of Scope

- Re-opening Understanding, Re-Evaluation, or Lifecycle.
- Modifying M-6 or M-7.
- Creating distributed execution machinery.
- Lifting F:12 pauses or realising any F:12 candidate capability.
- Revisiting CP-4 conclusions.
- Creating new reasoning capability.
- Identity architecture work (authentication ≠ identity; identity is an
  F:12 candidate).
- Trust persistence or propagation in any operational design.

## Expected Deliverables

- An authoritative scope, work-unit structure and final milestone
  definition (M-8) established through the tranche's opening review
  activities — note: **no work unit is commissioned by the opening act**;
  the next eligible Authority action is commissioning the first ECOS-F:10
  work unit.
- Platform-surface specifications and realisations for deployment,
  configuration, secrets, authentication/trust boundaries, and packaging
  (scope at activation per the mandate; detailed work units pending
  commissioning).
- Boundary-preservation evidence against the F:8/F:9 certified estate.

## Potential Follow-On Work

- ECOS-F:11 — Advanced Repository Capabilities (NOT OPENED; parallel-
  capable after the first successor tranche).
- ECOS-F:12 — Foundational Completion Review Domain (pause-gated,
  conditional): interaction findings from F:10 route to F:12 review.
- ECOS-F:13 — Integration, Hardening & Certification (CP-F).

## Executive Summary

ECOS-F:10 — Platform Surfaces opened 2026-11-30 under
AUTHORITY-ECOS-F-10-OPENING-01 (EFFECTUAL UPON ISSUE) as the next
mandatory tranche in the ECOS-F completion path, following the closed
and validated ECOS-F:9 (M-7 ACHIEVED). Its job is operational, not
cognitive: define and realise the deployment, configuration, secrets,
authentication, packaging and operator-facing surfaces through which the
already-certified capability estate is deployed, configured, operated
and governed — consuming, never redefining, the validated capabilities.
The tranche carries a mandated risk register (surface creep, secret
governance leakage, authentication expansion, operator-plane governance
drift), preserves all ratified boundaries, lifts no pauses, and opens no
F:12 capability. The opening act commissions no work unit; the first
ECOS-F:10 work unit and the final M-8 milestone wording await Authority
commissioning through the tranche's opening review activities.
