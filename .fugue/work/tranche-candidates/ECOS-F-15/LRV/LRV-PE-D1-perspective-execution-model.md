# LRV-PE-D1 Perspective Execution Model

**Status: CANDIDATE — awaiting Authority disposition. COMPLETE · ACCEPTED is the Authority's determination and is not self-recorded.**

Parent Commission: AUTHORITY-ECOS-F-15-LRV-PERSPECTIVE-EXECUTION-01 (filed of record).
Governing principle: Trust is placed in evidence, not in execution.
Executor: Zed, under the commission's Trusted Evidence Bridge classification.

---

## 1. Realised Model

The commission (§2) requires **one descriptor → multiple perspective executions** using the same descriptor of record. The realised model:

```
Descriptor of record (single source of truth, §6)
        ↓  declared perspectives are the multiplexing source
Harness — `-multi-perspective` execution-path selection (§3)
        ↓  one independent run per declared perspective
Runtime — the unchanged single-run body (§4 non-goals honoured)
        ↓  per perspective
Journal — independent J-1..J-15 journal, digest, replay evidence (§7)
        ↓
PE-D5 Comparative Difference Report — derived from recorded digests only
```

Implementation surface: `lattice/cmd/lrv/main.go` (`runMultiPerspective`, `buildPerspectivesReport` and their derivation helpers) and `lattice/cmd/lrv/main_test.go`. **Executor scope statement:** this commission edited only those two files; no package under `lattice/internal/` was modified — candidate logic, governance, replay semantics, discovery behaviour and understanding generation are byte-identical to their accepted state (commission §4).

## 2. Execution Path Mechanics

1. `run(cfg)` retains its single-error signature and single-path body. When `cfg.multiPerspective` is set it dispatches to `runMultiPerspective(cfg)` as its first act — execution-path selection only.
2. `runMultiPerspective` loads and validates the descriptor of record (`descriptor.LoadValidated`) — the same fail-closed bridge accepted under LRV-H1-A1.
3. For each declared perspective, a per-run configuration binds the declared name (`perspectiveName`) and a derived journal path (`journal-exk1-<perspective>.yaml` pattern), then calls the **unchanged** `run()` single-path body.
4. The single-path body's only awareness of perspective multiplexing is the perspective-record identity derivation: `fa-perspective-lrv-<example-id>` gains a `-<perspective>` suffix **only** when a perspective name is bound. In single-path mode the derivation is byte-identical to its accepted form — the recorded digest invariants are untouched (PE-D2 §4).
5. Each written journal is read back and verified (`journal.Verify`) before it may participate in the comparative report. A journal that does not verify is refused — never summarised from memory.

## 3. What the Model Does Not Do

- It does not write the base journal path in multi mode — the base path is reserved for single-path evidence and is never overwritten (write-once, A1-O2).
- It does not select perspectives from anywhere but the descriptor. There is no hard-coded perspective list, no example-specific branch, no per-perspective handler (AC-A1-R-7 posture maintained).
- It does not merge, reconcile or collapse perspectives. Every perspective gets a full independent runtime run (RS-3..RS-15) and a full independent journal.
- It does not change what the runtime generates. The only new lineage carrier is the perspective-record identity itself, which propagates through the realised digest chain exactly as any other identity would.

## 4. Demonstrated Instance

§13 of the commission: EX-K1 re-executed across its three declared perspectives from the same descriptor of record (`lattice/tests/descriptors/EX-K1.yaml`, descriptor digest `bc73f33e2cf75e44220d9f28bf34156593407276e236e027a86fa3e3c7399af7`). Three journals, three distinct digests, shared descriptor digest, plus the PE-D5 report — recorded in PE-D3 §3 and PE-D5 of this pack.
