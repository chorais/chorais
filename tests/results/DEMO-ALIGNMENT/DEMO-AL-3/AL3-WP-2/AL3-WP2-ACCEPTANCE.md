# AL3-WP2-ACCEPTANCE.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 Runtime Alignment Corrections
**Evaluation against:** AL3-WP2-COMMISSION-01 §7 (AL3-WP2-AC-1..AC-11)

---

## AC-1 — All Q1 archive-or-classify dispositions completed

```text
PASS
```

`/ws/presence`, `/ws/observability`, `/ws/registry`, `/ws/cluster` → ARCHIVE
(executed; AR-1). `/auth/me` → CLASSIFIED (A-1). `ws_error_formatter.py` and
`mesh_ws.ts` assessed and retained with recorded findings. Evidence:
`AL3-WP2-IDENTITY-ALIGNMENT.md`, `AL3-WP2-ARCHIVE-REGISTER.md`.

## AC-2 — Identity-plane classification questions resolved

```text
PASS
```

`/auth/me` classified `(GET) → READ` with enforced `require_permission`
dependency; login/logout deliberately recorded as unclassified authentication
mechanics. Evidence: `authorisation.py:136-143`, `security.py:977-995`,
47/47 authorisation+security tests.

## AC-3 — Truthful-unknown remediations completed where authorised

```text
PASS
```

Presence surfaces render verbatim runtime values with a truthful
`unknown_nodes` bucket; registry convergence renders `converged: None` when
no evidence exists; no fabricated producer introduced. Evidence:
`AL3-WP2-TRUTHFULNESS-CORRECTIONS.md`.

## AC-4 — Narrative-correction batch completed

```text
PASS
```

R-05, R-09, R-10, R-16, R-21 all executed or verified-no-edit-required.
Evidence: `AL3-WP2-NARRATIVE-CORRECTIONS.md`.

## AC-5 — Every archive action satisfies AL3-P7 and AL3-P13

```text
PASS
```

Nine estates archived verbatim to `archive/DEMO-ALIGNMENT/` with full
P13 records (location, ownership history, authority chain, rationale,
restoration instructions, capability impact) and verbatim preservation of
restoration-critical text. Evidence: `AL3-WP2-ARCHIVE-REGISTER.md`;
`archive/DEMO-ALIGNMENT/README.md` § AL:3 additions.

## AC-6 — No source deletion performed

```text
PASS
```

DELETE = PROHIBITED honoured: all removals were verbatim moves into the
archive tree; test-class withdrawal preserved verbatim in the register.

## AC-7 — No historical estate destroyed

```text
PASS
```

Git history + archive copies + this register retain every estate.
Historical documentation (`docs/deliverables/`, `docs/design/`, `docs/audit/`)
was not rewritten (T-3).

## AC-8 — No fabricated producer introduced

```text
PASS
```

No Track A/B/D change creates synthetic data. Every new rendered value
traces to a recorded runtime field; absent evidence renders `None`/`unknown`.

## AC-9 — No capability ledger entry records REDUCED without authority

```text
PASS
```

Ledger: 11 IMPROVED · 5 UNCHANGED · 0 REDUCED.
Evidence: `AL3-WP2-CAPABILITY-LEDGER.md`.

## AC-10 — Authority-path corrections preserve or improve security posture

```text
PASS
```

`/auth/me` gated; proxy requires authenticated session + CSRF and no longer
masks deliberate 4xx as 500. No auth surface was loosened.

## AC-11 — Corrected items demonstrate measurable alignment improvement

```text
PASS
```

Per-item alignment deltas are recorded in the capability ledger (L-1..L-16).
The corrected estate's alignment improves measurably: identity plane UNKNOWN
→ classified; presence/registry/proxy surfaces fabricated-or-misaligned →
evidence-backed; narrative surfaces inflated → evidence-consistent. Updated
alignment positions are stated per ledger row for incorporation into the
runtime-alignment inventory.

---

## Verification evidence index

| File | Result |
|---|---|
| `verify-authorisation-test-output.txt` | 47 passed (authorisation + security suites) |
| `verify-truthfulness-fabric-perf-test-output.txt` | 80 passed (operator-live, fabric AL4-WP4, performance AL4-WP5, P6 truthfulness) |
| `verify-hitl2-websockets-test-output.txt` | 17 passed |
| `verify-presence-build-output.txt` | presence SPA build exit 0 |
| `verify-import-smoke.txt` | `import sutarti.web.api` ok |
| broader sweep (session-recorded) | 378 sutarti-k unit tests passed; 40 HITL-3/registry tests passed |

**ACCEPTANCE: ALL 11 CRITERIA PASS — no variance.**
