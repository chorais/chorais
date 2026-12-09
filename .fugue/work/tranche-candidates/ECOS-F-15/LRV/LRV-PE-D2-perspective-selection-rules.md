# LRV-PE-D2 Perspective Selection Rules

**Status: CANDIDATE — awaiting Authority disposition.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-EXECUTION-01 (§3 scope: Perspective Selection Rules).
Executor: Zed.

---

## R1 — The descriptor is the sole selection source

Multiplexing executes over `desc.Perspectives` as loaded and validated from the descriptor of record. There is no CLI perspective list, no environment override, no example-specific list. A multiplexed run without `-descriptor` is refused before anything executes:

> "perspective multiplexing requires -descriptor — the declared perspectives of the descriptor of record are the multiplexing source; multiplexing is never executed over a hard-coded perspective list (PERSPECTIVE-EXECUTION-01 §6)"

## R2 — Override flags remain refused

`-multi-perspective` combined with `-example` or `-lenses` overrides is refused (RAT-A1-R-F4 posture carried forward). The override check executes before the multiplexing dispatch, so a refused multiplexed run can produce no artefacts.

## R3 — Single-path mode is unchanged and digest-stable

The perspective-record identity derivation appends `-<perspective>` **only** when a perspective name is bound (multiplexed mode). In single-path mode the derivation is byte-identical to its accepted form. Recorded digest invariants therefore remain reproducible of record:

| Recorded evidence | Digest (reproducible) |
| --- | --- |
| P4 CLI-flag base journal | `adc6fa95e634c199a3a1012f65eeb17f113dad510cf44179155a262bf4dff835` — reproduced in the test suite this session (`TestCLIFlagCarriageRemainsOperational`) |
| Lens-journal pair | `f85790cb…` (of record, S3b estate) |
| Descriptor bridge verification pair | `6efad707…` (of record, A1 estate) |
| EX-K1 single-path journal pair | `96ecedee4f3e9ece82c4280edd63165eb2df41b6f3a4ef42c6dd576e5ced80aa` (of record, S4 estate — write-once; not re-executed) |

## R4 — Identity derivation and collision refusal (RAT-PE-F1)

Declared perspectives are normalised (lowercase, trimmed). An empty declaration is refused. A declaration colliding with a previously declared perspective is refused **before any runtime execution** — perspective identities that would collapse are never executed and never reconciled. Post-execution, the report builder re-verifies identity: the executed perspective-record id must carry the declared perspective name; a lost identity is refused, never repaired.

## R5 — Write-once path guards (RAT-PE-F2; A1-O2)

Derived per-perspective journal paths must (a) differ from the base path, (b) be mutually distinct, (c) not already exist on disk. The report path must not exist and must not collide with a journal path. All guards are pre-execution `os.Stat` refusals: a refused multiplexed run writes nothing, and recorded evidence paths are never overwritten. The base path itself is never written in multi mode.

## R6 — Verdict derivation is pure over recorded digests (AC-PE-9 / RAT-PE-F4)

Comparative verdicts derive from digest equality across perspective executions — nothing else. An unrecorded compared digest is refused rather than compared. **Reserved verdict disclosure:** the `Contradictory` verdict requires a recorded contradiction surface; the journal of record exposes relationship counts only (no relationship classes), so a Contradictory verdict is never derived from count data. A Different verdict stands unless a contradiction surface is recorded. The limitation is disclosed in every report, never fabricated away.

## R7 — Refusals precede execution

Every rule above is enforced before the first per-perspective run begins. Verified by RAT-PE-F1/F2 battery: refused runs leave no journal and no report on disk.
