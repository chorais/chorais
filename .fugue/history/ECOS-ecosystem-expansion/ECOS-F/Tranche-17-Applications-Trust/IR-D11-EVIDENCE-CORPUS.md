# IR-D11 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What is the complete, reproducible evidence corpus for this realisation — code, tests, verification runs and doctrine bindings — such that the Authority (or any successor executor) can independently re-derive every determination in IR-D1..IR-D10?

## 2. Realised code (the primary evidence)

Package `internal/iceberg` in the Lattice runtime (`github.com/chorais/lattice`) — ten source files, ~2,530 lines:

| File | Lines | Realises | Key doctrine bindings |
|---|---|---|---|
| `doc.go` | 42 | Package posture: AG-4 preserved; single runtime, single node | IPD-PD-1; commission non-goals |
| `taxonomy.go` | 250 | Classes A–F; nine artefact kinds with fail-closed `ProfileOf`; PL-0..PL-3; RH-1..RH-5; RP-1..RP-4; StateKind REFERENCE/REPLAY/RECONSTRUCT/RESTORE | IPD-D1; IPD-D3 §3; IPD-D4; IPD-D7 |
| `trigger.go` | 499 | T1..T6, lawful direction vocabularies, mandatory precedence metadata, pure `ResolveTriggers` with eight-stage validation order and composition semantics | IPD-D2 (ATP-1..6); Addendum A1 |
| `policy.go` | 96 | Pure `Apply` decision engine: de-escalation lawfulness (+ disclosed Class F taxonomy-floor carve-out), retired floor | IPD-D3 §3/§6; DEL-3 |
| `catalogue.go` | 282 | Preservation Catalogue: entries, transition records, fail-closed admission, `RebuildCustody`, wire-grade export | IPD-D3 §6; DR-1/DR-5 |
| `rehydrate.go` | 338 | `Rehydrate` (RH-1..RH-5, five-outcome model, four states, entitlement + access gates, integrity precheck) and governed `Restore` | IPD-D4; PD-IPD-6a; DEL-3/DEL-4; ISR-4 |
| `replay.go` | 142 | `RegistryReplayFingerprint`, `VerifyRegistryReplay`, `VerifyUnderstandingReplay` | RP-1..RP-4; AC-B2-6; RAT-B2-F-1 |
| `hooks.go` | 102 | Four trust seams with fail-closed defaults (`DenyAllHistoricalAccess`, `NoEncryptionHook`, `NoRetentionDowngrade`, `MemoryAuditSink`) | ISR-1..ISR-5 |
| `service.go` | 123 | Composition root: mandatory seams, `Admit`/`AdmitStore`, `ApplyTriggers` (records before surfacing), audit | IR-1..IR-10 |
| `readiness.go` | 256 | Read-only live `ReadinessReport` across DR-1..DR-10 with computed evidence | IPD-D9 §3; IR-9 |

## 3. Test evidence

`internal/iceberg/iceberg_test.go` (775 lines, IRT-1..20) and `internal/iceberg/trigger_test.go` (325 lines, IRT-21..32) — 32 test functions, all passing (IRT-19 exercised jointly with IRT-8/11/12; in-test annotations name the pairing). Fixtures are the **byte-stable** repository/understanding fixtures consumed read-only; no fixture was edited. Seeded chains use the certified registry Create/Update/Remove surface and the full exported understandingevent construction floor, so the tests exercise the same doctrine surfaces production code does.

## 4. Verification runs of record

```
go build ./...                          → clean
go vet ./internal/iceberg/...           → clean
go test ./internal/iceberg/...          → ok (all 32 tests pass)
go test ./internal/... ./sdk/...        → ok (all packages; sdk 52/52 pre-existing tests undisturbed)
```

## 5. Doctrine bindings consumed (unamended)

- **Design package:** IPD-PD-1..PD-8 (Iceberg stewardship DEFINED; taxonomy; trigger hierarchy; rehydration model; historical reconstruction; current/historical truth; DR requirements; ISR handoff).
- **Requirements frameworks:** IR-1..IR-10 (realisation), IRT-1..IRT-32 (acceptance), IP-G1..G9 (+A1's IP-G8/G9), AC-IPR-16..20 (conflict handling, precedence enforcement, fail-closed behaviour, catalogue lineage, zero-variance replay).
- **Inherited doctrine:** DEL-3 (retirement closes), DEL-4 (tombstone chain-identity binding), PD-IPD-6a..e (truth-kind discipline), RR-PD-1..PD-10 (Registry Resolve), RP-1..RP-4 (replay ladder), RH-1..RH-5, ATP-1..ATP-6, PL-0..PL-3, DR-1..DR-10, ISR-1..ISR-5, SP-5 (no silent elision), RAT-B2-F-1 (explicit corruption failure), AC-B2-6 (replay identity survives persistence).
- **Boundaries preserved:** AG-4 (no listeners/transport/trust enforcement); TSP-1..TSP-3 (fail-closed seams); WS-S ownership of trust; WS-I ownership of mesh/federation; Discovery Influence NOT ESTABLISHED; Tension advisory-only; `lattice://node/identifier` style addressing PRESERVED · UNDEFINED · NOT AUTHORISED FOR IMPLEMENTATION.

## 6. Execution-time corrections (for the Authority's inspection)

1. **`policy.go` de-escalation guard** narrowed with the doctrine-grounded Class F taxonomy-floor carve-out (T6 ∧ Class F ∧ PL-1 → PL-0), exposed by IRT-14; grounded verbatim in IPD-D3 §3 (IR-D3 §2.2).
2. **`rehydrate.go` Restore + `readiness.go` probes** extended to honour registry-posture terminality (DEL-4) alongside catalogue-lifecycle terminality, exposed by IRT-15 (IR-D7 §2.3; IR-D8).

Both corrections strengthen conformance; neither amends doctrine, semantics or accepted determinations. No other production file outside `internal/iceberg/` was modified by this commission.

## 7. Corpus inventory

- Commission instruments: AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01 + Addendum A1 (Authority record).
- Deliverables: IR-D1..IR-D11 (this set), aggregated byte-faithfully as `WSG-IR01-ALL_DELIVERABLES.md` via `chorais/scripts/regen-ir01-aggregate.py`; verification hash recorded in the session-log (§59), never inside the aggregate.
- Session record: §59 of the Tranche-17 session log.

## 8. Determination

The evidence corpus is **COMPLETE and REPRODUCIBLE**: every determination in IR-D1..IR-D10 traces to named code, named tests, executed verification commands and cited doctrine; the acceptance battery that governed the work is itself part of the corpus; and the two execution-time corrections are disclosed with their doctrinal grounding. The corpus is the executor's evidence for the Authority's acceptance review of AUTHORITY-ECOS-F-17-WS-G-ICEBERG-PRESERVATION-REALISATION-01.
