# WSG-C3 — Operator and SDK Acceptance Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — AWAITING AUTHORITY DISPOSITION

## 1. Purpose and Framing

This review assesses whether WS-G's operator surfaces, SDK boundaries and service-contract designs satisfy the accepted usability requirements. It is framed by a programme-relevant fact: the CLI surfaces have only **recently** been realised and promoted under their actual service names through WS-F/WS-G design and implementation. The underlying foundations (understanding engine, signals, registry, relationships) existed earlier, but there was previously no point at which they were usable by users. Usability claims are therefore assessed against the realised CLI/SDK evidence, not against assumed prior availability.

User-facing documentation for Lattice is generated into the website repo under `website/lattice` (hand-authored pages under `custom/`, pipeline-generated pages under `generated/`); its reconciliation state is covered by the DP corpus and WSG-C12.

## 2. Operator Surface Review

| Surface | Accepted evidence | Assessment |
|---------|-------------------|------------|
| RegistryHub / Registry Resolve CLI | SP-1..SP-6 zero deviations (§13–§14, §44–§45); RR-PD-1..10 | Fail-closed resolution; spine resolution model documented (RR-D3) |
| Pathfinder discovery CLI | SP-1..SP-6 zero deviations (§16–§18); Discovery Influence explicitly NOT ESTABLISHED | Discovery is inspectable without being influential — Presence ≠ Impact preserved |
| Synthesis CLI | `synthesis run -tension` protected behaviour (UT disposition §8); formation with Two-Tier Replay R1/R2 (§27) | Formation and disclosure separated; `-tension` behaviour unchanged by Understanding Tension work |
| Understanding Tension disclosure | `lattice synthesis tension` accepted surface (UT disposition §8): scope identity, assessment identity, score/band, contributor evidence, lineage, R1 replay verification, optional R2 witness, advisory-status, explicit absence reporting | Read-only; prohibited uses (decision routing, automatic escalation, governance actions) are structurally absent |
| P3 operator surfaces | P3-PD-1..5; Zero Silent Gaps (§56); P3-D1..D10 | Determination COMPLETE; deferred SDK surfaces classified DEFERRED · NOT REJECTED, not gaps |

**Assessment:** operator surfaces are usable, traceable and fail-closed. No mandatory operator-surface gap remains unresolved. The two deferred SDK surfaces (Synthesis Formation-Act, Standalone Tension) are explicit authority-reserved items, not usability failures.

## 3. SDK Review

| Element | Evidence | Assessment |
|---------|----------|------------|
| SDK-SEAM audit | 96/96 surfaces audited with Intentional Exposure classification (§11); four-boundary model; `internal/record` vacant finding | Boundary discipline established before realisation |
| SDK realisation | SDK-R1..R6; 41 tests; SDK-C1..C6; P1..P5 READY (§12/§15); **WS-G Foundational Usability Layer = Realised** | Realised and receipted |
| Parity | P3-D6 CLI/SDK parity review; P3-D7 surface consistency matrix | CLI and SDK surfaces consistent |
| Post-SDK additions | `sdk/synaptic.go`, `sdk/pathfinder.go`, `sdk/exchange.go` added during subsequent WS-G realisations (present in the lattice tree; see WSG-C9 inventory) | Additions follow the established SDK boundary model; uncommitted state disclosed, not hidden |
| Exchange Plane SDK | `sdk/exchange.go`, `cmd/lattice-exchange`, `internal/exchange` verified present during AD-DP-4 register reconciliation (§65) | Governed exchange is surfaced, consistent with RM-E sanctioned-channel determination |

**Assessment:** SDK and contract boundaries remain consistent with accepted doctrine. No unsupported capability or cross-runtime consumption claim is made: P5-D contracts are DESIGN COMPLETE (SCD disposition), P5-R remains READY · AG-4 GATED (SCD-PD-6), and no network-service realisation exists or is claimed.

## 4. Service-Contract Design Review

- S-1..S-9 contract catalogue (§46 OSSD) established the sanctioned contract families.
- SCD-D1..D10 produced the P5-D design corpus: TS-1..4 trust seams, wire serialisation, cross-language replay model, versioning rules; CF-1/CF-2 APPROVED.
- SCD-PD-7 defers the Formulate Contract Family — correctly preserved as DEFERRED · NOT REJECTED with the requirement that future contracts preserve Understanding Tension's advisory-only posture.
- SCD-PD-9 reserves distributed registry and mesh to ECOS-I.

**Assessment:** P5-D scope is complete within its authorised boundary. No contract is represented as implemented.

## 5. Determination

**WSG-G3 (Operator and SDK Integrity): PASS.** Operator surfaces are complete and fail-closed; the SDK Foundational Usability Layer is realised; contract design is complete within P5-D scope; P5-R remains correctly gated; deferred surfaces are classified, not silent.

**WSG-G2 (Operator Usability gate within this deliverable's scope): PASS** — no mandatory operator-surface gap remains unresolved.
