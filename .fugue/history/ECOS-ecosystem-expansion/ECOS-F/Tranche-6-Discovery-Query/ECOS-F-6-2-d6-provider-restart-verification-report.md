# ECOS-F:6:2 D-6 — Provider & Restart Verification Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (T-21..T-24; SD-1 restart
obligations). Reports the fresh-process provider and restart evidence
for discovery behaviour across all three certified providers. Submitted
for the ECOS-F:6:2 Disposition Review; no self-acceptance occurs.

---

# 1. Method

Restart validation follows the SD-1 discipline used since ECOS-F:4 and
re-adopted here: **fresh storage roots and fresh OS processes**, never
certification artefacts inherited from prior execution. The chain is
driven through the additive `cmd/restartcheck` phases with the
authoritative phase order:

```
persist → (enumerate-verify) → discovery-persist → discovery-verify
        → discovery-compare → verify
```

`discovery-persist` and `discovery-verify` are population-mutating
(three discovery records are persisted), so they never precede
`enumerate-verify`; the final `verify` phase runs last and disposes the
provisioned PostgreSQL database. Every `go run` invocation is a
separate process; persist and verify never share a process boundary.

Canonical discovery requests executed per provider:

| Request | Scope | Expected estate |
|---|---|---|
| `disc-restart-001` | FA-ASSERTION | admitted results, denied=0 |
| `disc-restart-002` | FA-ASSERTION, FA-COLLECTION | admitted results across two classes, denied=0 |
| `disc-restart-003` | FA-RELATIONSHIP | gate-refusal denial (no ACCESS handler), denied=1, results=0 |

Reproduction requests (`disc-repro-001..003`) re-execute the canonical
requests in the verify phase; identity-independent matching asserts the
reproduced outcome agrees with the recorded one.

# 2. Per-Provider Chain Results

All phases executed 2026-11-20 against fresh roots under
`/tmp/ecos-f-6-2-restart/<provider>/`.

## Filesystem

- `persist`: full corpus persisted; manifest written.
- `enumerate-verify`: ENUMERATION RESTART VALIDATION — PASS.
- `discovery-persist`: 3 records recorded, denied tallies 0/0/1.
- `discovery-verify`: all 3 requests PASS on exists, retrieved,
  sha256_match, contract_valid, **collision_fail_closed** (re-executing
  a recorded request collides ET-1 as designed) and
  **reproduction_match**; DISCOVERY RECORDS enumerated=7 expected=7;
  DISCOVERY RESTART VALIDATION — PASS.

## SQLite

Identical chain: all phases PASS, identical per-request record digests
(`0d04b348c42bf191`, `43a06ed9f02eafca`, `fedb0f1b55b7391c`),
enumerated=7 expected=7.

## PostgreSQL

Identical chain against a live, provisioned ephemeral database (R-1
availability verified before use): all phases PASS, identical per-
request record digests, enumerated=7 expected=7; database disposed by
the final `verify` phase. RESTART VALIDATION — PASS on the full chain.

# 3. Cross-Provider Equivalence

| Comparison | Result |
|---|---|
| Discovery compare (fs × sqlite, fs × postgres, sqlite × postgres) | AGREE × 3 — identical reproduction and persistence after restart — `DISCOVERY RESTART EQUIVALENCE: PASS` |
| Enumeration compare (same pairs) | AGREE × 3 — 42 classes, identical canonical order — `ENUMERATION RESTART EQUIVALENCE: PASS` |
| Discovery-record sha256 per request | identical across all three providers (D-2 table) |

# 4. In-Process Equivalence

Complementing the fresh-process chain,
`TestDiscoveryProviderEquivalence` (T-12) demonstrates byte-identical
outcome payloads across all three providers in-process for five case
shapes (full scope, assertion scope, empty scope, out-of-scope denial,
gate-refusal denial), and `TestDiscoveryCrossProviderOrderingEquivalence`
demonstrates the ordering digest equivalence (T-14).

# 5. Population Accounting

`DISCOVERY RECORDS: enumerated=7 expected=7` on every provider. The
expected population is derived from the manifest (corpus fixtures of
class `FD-DISCOVERY-RESULT-RECORDS` — one, `fd-discovery-result-records-001`)
plus the six runtime-produced records (3 canonical + 3 reproduction).
No unexplained record exists in any provider estate.
