# TD7 — Service Interaction Matrix

Commission: AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01
Work Package: TD-7 (Service Integration Analysis, including the commission's
expanded candidate matrix)
Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-TENSION-DEFINITION-01-DISPOSITION-01)
Date: 2026-12-11

## 1. Service Roles

Legend (per commission): **D** = Derives · **S** = Steward · **P** =
Participant · **C** = Consumer · **H** = Host · **N** = Not Participating.

| Service | Producer | Consumer | Steward | Notes |
|---|---|---|---|---|
| RegistryHub | No | Possible | No | May expose definitional records; registry family definitions may carry definitional tension as context only. |
| Pathfinder | Possible | Yes | No | Discovery pressure may surface tension candidates (corpus-scoped); discovery influence remains CF-PFR-2, NOT ESTABLISHED — Pathfinder shall not silently promote that finding. |
| Synaptic | Yes | Yes | No (derives relationship tension; proposes data-only) | Relationship-tension derivation surface of record (SYN-TP1 preserved). `classifyAgainstGraph`, `ListContradictions`, impact map already compute the primitives. |
| Synthesis | Yes | Yes | No (derives understanding tension) | Understanding-axis derivation surface: MPV posture disagreement (provider_llm.go:173 disclosure), replay divergence-of-record (TD-SYN-7), generation carriage types. Engram candidates never directly consumed (DESIGN-04 D-6 unchanged). |
| Governance | No | Yes | No | Advisory consumer only (TD6 TI-1..TI-4; PX-1..PX-4). Governance activity itself is a valid tension *source* (Governance axis, TD3 §3.5) but governance never derives its own deciding evidence (ADR-0124 D-3). |
| Lattice (persistence) | No | Possible | No | Hosts authoritative record state from which tension is derived; hosts no tension record class (P-2 doctrine, TD4). |
| Iceberg | No | Possible | No | Preservation/replay support only; nothing tension-shaped is authoritative, so nothing tension-shaped is preserved (TD4 §6). |
| `internal/tension` (future) | Yes (primitive) | — | No | Foundational leaf package (TD2 AP-2); infrastructure, not a stewardship service. |

## 2. Expanded Candidate Matrix (per commission)

| Tension Type | Registry | Pathfinder | Synaptic | Synthesis | Governance | Lattice | Iceberg |
|---|---|---|---|---|---|---|---|
| Assertion | N | P | P | P | C | H | H |
| Relationship | N | P | D/S¹ | P | C | H | H |
| Understanding | N | P | P | D/S¹ | C | H | H |
| Governance | N | N | P | P | D/S¹² | H | H |
| Definition (historical) | N | N | N | N | C | H | H |

¹ **S is used in the restricted commission sense only** — the deriving
service "stewards" the *derivation surface* for its axis. No service stewards
tension itself: the primitive is foundational and has no stewardship service
of record (TD3 §5). This is the single deliberate correction to the
commission's candidate matrix, made for consistency with TD3.

² Governance derives nothing for its own decisions; Governance-axis tension
is derived *over* governance record state by the primitive/readers, and
governance only consumes. The D marker denotes the derivation surface's
domain location, not a governance act.

## 3. Integration Notes Per Service

- **Synaptic:** on any future implementation, relationship-tension derivation
  wraps existing machinery (`NegationOf`, conflict classification, `ReversalDelta`,
  `AcceptanceFloor`) rather than duplicating it. SYN-TP1 conditions 1–5 all
  hold.
- **Synthesis:** the provider disclosure obligation
  (`cmd/lrv/provider_llm.go:173` — "disclose the tension in EXPLANATION —
  never reconcile it away") becomes the mechanical contract of the
  Understanding axis. The `cmd/lrv/main.go:673` rule ("comparative verdicts
  are derived from recorded journal digests only — no divergence is narrated
  into existence") is preserved verbatim in spirit: understanding tension is
  derived from recorded divergence, never narrated.
- **Governance:** reeval's `governanceRouting` / `routingDestination` is the
  consumer-side integration point of record. No policy change is made or
  implied by this act.
- **Lattice / Iceberg:** read-only host posture; no new record classes; no
  persistence changes (P-2).
- **RegistryHub / Pathfinder:** non-participants today; "Possible" consumer
  status is future-scoped and requires its own authorisation.

## 4. Determination

Service responsibilities are defined per §1–§3. No service's existing
ownership, boundary or doctrine is altered by this matrix.

AC-T7 (service responsibilities defined): SATISFIED.
