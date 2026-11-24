# AL3-WP2-CAPABILITY-LEDGER.md

**Programme:** DEMO-ALIGNMENT · **Tranche:** DEMO-AL:3 Runtime Alignment
**Work Package:** AL3-WP-2 — Capability Ledger (AL3-P12 non-regression gate)
**Gate:** every action records Capability Before / Capability After / Net Change (IMPROVED · UNCHANGED · REDUCED). A REDUCED finding suspends delegated closure.

---

## Ledger

| # | Action | Capability Before | Capability After | Net Change |
|---|---|---|---|---|
| L-1 | `/auth/me` classified READ + `require_permission` gate (`authorisation.py:136-143`, `security.py:977-995`) | identity endpoint unclassified, ungated (UNKNOWN alignment) | classified, gated, inspectable via published map | IMPROVED |
| L-2 | WS-3 parity test walker recurses into nested `/auth` router (`test_sutarti_operator_authorisation_x146.py:107-129`) | identity plane invisible to one-authority parity checks | identity plane observable by the same checks | IMPROVED |
| L-3 | HITL-2 WS estate archived (AR-1) | 4 mounted channels, zero producers, zero consumers | channels unmounted; estate preserved with restoration text | UNCHANGED |
| L-4 | Presence GET no longer mutates `last_heartbeat` (`api.py:768`) | read route silently mutated runtime state | read route is read-only; real startup producer retained | IMPROVED (state integrity) |
| L-5 | Presence nodes/node/health truthfulness (`api.py:989-1120`) | fabricated health values, invented timestamps, unknown folded into unhealthy | verbatim runtime values; truthful `unknown` bucket | IMPROVED |
| L-6 | Registry convergence evidence model (`registry/distributed.py:126,253,275`) | hash-vs-timestamp comparison (never meaningful); vacuous `converged: True` | recorded peer content-hash comparison; real `last_sync_timestamp`; `converged: None` when no evidence | IMPROVED |
| L-7 | Cluster proxy credentials + CSRF + error fidelity (`api.py:883-925`) | anonymous-capable proxy; deliberate 4xx rewrapped as 500 | 401 without credentials; CSRF forwarded; 4xx fidelity preserved | IMPROVED (security posture) |
| L-8 | CLI/docs authentication guidance (R-05) | auth omitted from sutarti CLI docs | auth estate + successor-candidate framing documented | IMPROVED (narrative truth) |
| L-9 | Join semantics corrected (R-09) | fabricated handshake + invented response fields | truthful local-record semantics + real response fields | IMPROVED (narrative truth) |
| L-10 | Shutdown semantics corrected (R-10) | server-termination implied | real runtime-shutdown scope documented | IMPROVED (narrative truth) |
| L-11 | Dead-flag help strings + epilog (R-16) | run/test `--output` claimed format control | "Reserved — not consumed" truth; argparse definitions retained | IMPROVED (narrative truth) |
| L-12 | Visualise docs rewritten to post-E-3A truth (R-16) | pre-E-3A flags/env/formats documented | current `--type plan|scena|ir|runtime|auto` documented; fabricated options removed | IMPROVED (narrative truth) |
| L-13 | Exec echo-only wording (R-21) | persona/scenario claimed to drive execution | recorded-and-echoed semantics documented (CLI help + docs) | IMPROVED (narrative truth) |
| L-14 | Dormant presence modules archived (AR-2..AR-9) | 9 files present, zero importers | same files archived verbatim; SPA build verified exit 0 | UNCHANGED |
| L-15 | Ghost commands (R-16) | live surfaces verified clean; concern registers already truthful | no edit required; verification recorded | UNCHANGED |
| L-16 | MeshPropagation residual recorded (B-3 residual) | unwired vacuous-true convergence unchanged | recorded as residual for successor disposition | UNCHANGED |

## Gate summary

```text
IMPROVED   11
UNCHANGED   5
REDUCED     0
```

No REDUCED finding exists; delegated completion authority under FM-M7
remains intact (see `AL3-WP2-COMPLETION.md` CC-7/CC-8).

## Platform-level capability statement

The estate is more truthful (B-1..B-4, all narrative corrections), more
aligned (A-1..A-3), and no less capable than when AL3-WP-2 opened. The only
removed-from-active-service estate (HITL-2 WS channels) delivered no
capability at removal time and is fully restorable from the archive register.
