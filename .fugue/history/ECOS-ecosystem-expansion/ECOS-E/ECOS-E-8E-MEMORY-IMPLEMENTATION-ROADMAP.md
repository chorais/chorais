# ECOS-E:8E — Memory Implementation Roadmap

Tranche: ECOS-E:8E — RMP-1…RMP-5
Status: Advisory — awaiting authority closure; implementation work remains governed by successor commissions
Aligned to: ADR-0107…0113 (no ADR action required — see ADR Impact Assessment)

## 1. Phases (RMP-1)

**Phase 0 — Baseline guards (no behaviour change).**
- `MemoryCapabilities.supports_delete` + capability advertisement audit
  across the five backends.
- Conformance test harness pinning the `MemoryBackend` protocol surface and
  the two `InMemory*` class distinctions (new finding of record).
- Exit: green baseline; no caller changes.

**Phase 1 — Boundary skeleton + repair landing (F-8A-1, payload shape,
identity carriage).**
- New `chorais/memory_boundary.py`: `translate_in/out`, identity stamping
  (`chorais.request_id`, `chorais.correlation_id`), `promote()`,
  `restore()`.
- Re-route `MemoryInvocationEngine` persona + node paths; delete the
  `backend.write(entry, context)` defect sites (`memory/runtime.py`
  L146/L153) and the `TypeError` fallbacks (L105–107); retire
  `persistent_queue` (L143).
- `MemoryWriteEntry` retirement; FC-004B documentation duty (reserved keys).
- Exit: every Family A→B crossing goes through the boundary; F-8A-1 and
  payload divergence formally closed in code.

**Phase 2 — Deletion capability (PF-MEM-004).**
- Protocol extension: `delete(entry_id)`, declared `delete_json`,
  `supports_delete`; silent no-op removed (`memory_runtime.py` L379–383).
- Backend alignment: SQLite twin-divergence fix; Redis/Qdrant delete
  implementations; registry flag validation (FC-003B G-1 pattern).
- Deletion-fact ledger (`chorais:deletion-ledger`, four-fact tombstones).
- Exit: deletion coherent, observable, attributable on all substrates.

**Phase 3 — Namespace & composition enforcement (ADR-0112).**
- L-2 space-name derivation (`persona|scena|assembly|lane|global:{id}`);
  namespace-scoped entry ids (`{space}:{key}`) stamped at promotion.
- Backend namespace-filter repairs (SQLite WHERE, Redis index surface,
  Qdrant payload condition); optional `namespace` declaration key (L-1).
- Grant resolution (owner-declared grant tables at the boundary);
  one-level composition fan-in views; `write_visibility` consumer lands
  here.
- Exit: L-1/L-2/L-3 enforced end-to-end; P-B2 overwrite surface closed
  structurally.

**Phase 4 — Retention & lifecycle enforcement (ADR-0113 P5–P8).**
- `retention_hint` consume-as-carrier; space retention classes; boundary
  stamping (`chorais.retention`); lazy expiry evaluation; X7G40/X7G41-gated
  archive routing; per-backend expiry mechanics (Redis TTL, SQLite/Qdrant
  metadata filters).
- Exit: lifecycle semantics operational; expiry observable per backend.

**Phase 5 — Execution persistence + replay enablement (ADR-0108/0113
P2–P4, P9–P10).**
- `PersistentExecutionMemory`: snapshot model (scope stores + buffer +
  identity envelope + governance fingerprint), `exec-privileged:{request_id}`
  partition, hibernate/restore APIs, governance re-validation on restore.
- `restore(replay=True)` deterministic-selection path (Replay-Survivable
  mechanism complete).
- Exit: restart/hibernation/recovery survive process and deployment
  restarts for persisted executions; replay reconstruction possible for
  carriage-bearing surfaces.

## 2. Dependency graph (RMP-2)

```mermaid
graph TD
    P0["Phase 0<br/>Baseline guards"] --> P1["Phase 1<br/>Boundary + repairs<br/>(F-8A-1, payload, carriage)"]
    P1 --> P2["Phase 2<br/>Deletion capability"]
    P1 --> P3["Phase 3<br/>Namespace & grants"]
    P2 --> P4["Phase 4<br/>Retention & lifecycle"]
    P3 --> P4
    P1 --> P5["Phase 5<br/>Execution persistence<br/>+ replay enablement"]
    P4 --> P5
```

Hard dependencies: identity carriage (P1) precedes replay selection (P5)
and deletion lineage scoping (P2); namespace-scoped ids (P3) precede
lineage-scoped deletion and space retention classes (P4); all boundary
gates (P1) precede every semantics-bearing phase.

## 3. ADR alignment verification (RMP-3)

Every phase was checked against the ratified set: no phase requires ADR
clarification, extension, supersession, or creation (ADR Impact Assessment
§2–3). Two FC-004B documentation duties are attached to Phases 1–2
(reserved-key namespacing; delete-capability convention). Implementation
convenience nowhere overrides ratified text.

## 4. Migration plan (RMP-4)

- **Tolerant-in / strict-out:** the boundary accepts legacy dict payloads
  and pre-carriage records indefinitely; providers accept only canonical
  `MemoryEntry` from day one of Phase 1.
- **No data migration:** existing persisted records remain valid (absent
  reserved keys, non-namespaced ids tolerated by restore paths); namespace
  scoping applies to newly promoted records, with id-convention detection
  on read (`{space}:{key}` prefix match) during the transition window.
- **Capability gating:** delete/TTL mechanics activate only where
  `supports_delete`/capability flags advertise; the silent no-op is
  replaced by explicit capability errors so gaps are observable, never
  silent.
- **Rollback shape:** each phase is independently revertible; Phase 1 is
  the only wiring change (call-site re-routing) and is protected by the
  Phase 0 conformance harness.
- **Provider contracts:** zero provider execution-awareness in any phase
  (C-4/C-8 verified per phase); providers receive canonical records and
  execute mechanics only.

## 5. Executable summary (RMP-5)

- Phase exit criteria above are the executable acceptance gates; each maps
  to the tranche acceptance matrix items (P1 → REP-1/2, PER-4, BND-1/2/3;
  P2 → LIF-1/LIF-4; P3 → namespace/grant duties; P4 → LIF-2/LIF-3; P5 →
  PER-1/2/3, REP-3).
- Ordering rationale: repairs first (bounded, high-certainty), capability
  and structure next (independent, parallelisable), semantics last
  (consumes all prior surfaces).
- Execution remains reserved to successor commissions per the Ratification
  Act; this roadmap is the planning input those commissions consume.
