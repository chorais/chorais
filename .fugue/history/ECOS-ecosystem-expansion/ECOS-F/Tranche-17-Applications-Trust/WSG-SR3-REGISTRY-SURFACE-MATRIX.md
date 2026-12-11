# WSG-SR3 — Registry Surface Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§8 boundary review; §13 WSG-SR3)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Classification vocabulary of record (commission §8): Read-Only · Read-Mostly · Read/Write · Administrative · Governed.
> Evidence discipline: Fact = verified; confidence HIGH (~89%).

## 1. Capability classification matrix

Every Phase-1-relevant registry capability, classified before any implementation:

| Capability | Classification | CLI | SDK | Service API | Justification of record |
|---|---|---|---|---|---|
| `list` (enumerate/search) | **Read-Only** | ✓ (`enumerate`, `search`) | ✓ (`Enumerate`, `Search`) | deferred (OUTCOME-C) | deterministic reads against primary truth (SI-1); mutate nothing |
| `inspect` (query + audit posture) | **Read-Only** | ✓ (`query`, `audit`) | ✓ (`Query`, `Audit`) | deferred | RM-11 posture disclosure; conditions-never-records |
| `query` | **Read-Only** | ✓ | ✓ (`Query`) | deferred | tip resolution, no admission effect |
| `resolve` (defined Phase-1 semantic) | **Read-Only** | defined | defined (thin facade) | deferred | single-classification resolution per ADR-0153; fail-closed; no admission effect |
| `families` / family scopes | **Read-Only** | ✓ | ✓ (`Families`, `FamilyClasses`, `Scope`) | deferred | mechanically sourced scopes (REG-17); families own/grant/transfer nothing (REG-6/7) |
| `validate` | **Read-Only** | ✓ | ✓ (`Validate`) | deferred | conditions-never-records (RM-10) — nothing admitted or persisted |
| `reconcile` | **Read-Only** (governance-signal) | ✓ | ✓ (`Reconcile`) | deferred | read-only divergence report; divergence routes to governance attention, not to the service |
| `export` | **Read-Only** (dissemination source) | ✓ | ✓ (`Export`) | deferred | tombstones included; produces dissemination copies, never authority (WSG-SR6 §3) |
| `create` / `update` / `remove` | **Read/Write · Governed** | ✓ (steward acts) | ✗ (facade-bound; OUTCOME-C) | future, gated | Registry Mode admission RM-1/RM-2; retirement never reversed; excluded from Phase-1 service scope (commission §6) |
| Registry Authority | **Administrative · Governed** | — | — | — | doctrine-side (ADR-0152 authority designation); excluded |
| Registry Governance | **Governed** | — | — | — | family governance doctrine (ADR-0158); excluded |
| Registry Federation | **Governed** | — | — | — | ADR-0155/0159; excluded |
| Registry Trust | **Governed** | — | — | — | ADR-0157; WS-S scope (CF-WSS-1/2); excluded |
| Registry Write APIs | **Read/Write · Governed** | — | — | future | commission §6 explicit exclusion; SDK-M1 OUTCOME-C |

**Fact:** the realised SDK facade is read-only by construction
(`TestSDKRegistryReadOnlyByConstruction`); registry writes exist only as CLI
steward acts through Registry Mode admission.

## 2. Boundary verdicts of record

1. **The Phase-1 service is a read-plane service.** All six commissioned commands
   classify Read-Only. The service boundary can therefore be drawn without any
   governance coupling — reads require no coordination (WSG-SR4 SR-1) and no
   admission crossing.
2. **Write capability stays at the steward surface.** `create/update/remove`
   remain CLI governance-adjacent steward acts (admission-gated, Registry Mode).
   They are deliberately not service commands: service-ising them would invite
   the exact failure the commission §15 warns against — a Registry Service that
   silently becomes the Registry.
3. **Governed/Administrative classes are doctrine-side.** Authority, governance,
   federation and trust are owned by the ADR-0151..0159 chain and WS-S; the
   service realises none of them in Phase 1.

## 3. Stewardship-domain alignment (Fact)

The matrix maps one-to-one onto the RegistryHub stewardship surfaces of record
(WSG-D3/D5): Family Review → `families` + family-scoped views; Registry
Inspection → `inspect`/`query`/`list`; Registry Administration → CLI steward
acts (write side, out of Phase-1 scope); Registry Change History → future
(governance/write side). No surface exists without a stewardship responsibility
(commission §2 principle upheld).
