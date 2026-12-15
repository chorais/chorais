# D7 — Consolidated Acceptance Matrix

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01

| Work unit | Criterion | Result | Evidence |
|---|---|---|---|
| L-1 | L1-AC-01 invocable | PASS | D2 · `main_all` import + wrapper execution |
| L-1 | L1-AC-02 same corpus | PASS | D2 · 95 files identical |
| L-1 | L1-AC-03 equivalent counts | PASS | D2 · byte-identical JSON (explicit form) |
| L-1 | L1-AC-04 exit codes | PASS | D2 · 1/1/1 pre-correction, 0/0/0 post |
| L-1 | L1-AC-05 expected-failure parity | PASS | D2 · delegation, no new handling |
| L-1 | L1-AC-06 no duplicate implementation | PASS | D2 · argv-default + delegate |
| L-1 | L1-AC-07 existing command unchanged | PASS | D2 · wrapper untouched |
| L-2 | L2-AC-01 owners identified | PASS | D3 matrix (2 gaps recorded) |
| L-2 | L2-AC-02 claims verified | PASS | D3 · suites executed green |
| L-2 | L2-AC-03 no runtime claims | PASS | D3 |
| L-2 | L2-AC-04 gaps recorded | PASS | D3 · expansions-invalid + golden .json |
| L-2 | L2-AC-05 no runtime implementation | PASS | D3 |
| L-3 | L3-01..L3-12 | ALL PASS | D4 · 23/23 conformance tests |
| L-4 | L4-AC-01..06 | ALL PASS | D5 · RC-FCP-1 routed, FCQR updated |
| L-5 | L5-AC-01..06 | ALL PASS | D6 · refusal tests, fixture preserved |

## Aggregate

- **L-1:** RESOLVED (closure recommended).
- **L-2:** ACCEPTED BOUNDARY (administrative disposition; gaps owned in D11).
- **L-3:** RESOLVED (closure recommended) — enforcement genuine, corpus 95/95.
- **L-4:** DEFERRED WITH OWNER (RC-FCP-1, FCQR Stream G).
- **L-5:** RESOLVED (intent clarified, refusal enforced).

**One Authority decision remains outstanding:** the XM8 re-pin of the two
re-authored pinned fixtures (ST-09; D8 §4 and D11).
