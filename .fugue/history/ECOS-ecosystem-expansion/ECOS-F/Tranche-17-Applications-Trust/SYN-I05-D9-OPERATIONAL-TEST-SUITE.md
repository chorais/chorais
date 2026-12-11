# SYN-I05-D9 — Operational Test Suite

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05 · Deliverable D9 (act §"Required Deliverables"; ADDENDUM-01 Part III traceable test matrix)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 (WS-G) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-05-DISPOSITION-01)
> Evidence discipline: **Fact** (verified in doctrine, code or run evidence, cited), **Inference** (reasoned from facts), **Assumption** (unverified).

## 1. Purpose

This deliverable is the operational test suite of record: the executable Synaptic battery (`make evidence-synaptic`), its unit-test base, and the leg → TM-1..TM-25 / WSG-SYNP / CE-1..8 / AC coverage matrix. Evidence snapshot of record: `lattice/tests/results/ECOS/ECOS-F/Tranche-17-Applications-Trust/WSG-I05-Synaptic/` (31 leg captures + 2 materialised renders).

## 2. Test base (Fact)

- **Unit:** `go test ./internal/synaptic/` — 19 tests, all green (lifecycle, vocabulary, acceptance policy, contradiction, provenance, batch, dedup, temporal, rung-reduction).
- **Build/vet:** `go build ./...`, `go vet ./internal/... ./cmd/...` — clean.
- **Battery:** `make evidence-synaptic` → `scripts-synaptic/build-estate.sh` (estate + batch declaration) + `scripts-synaptic/exercise.sh` (31 legs). Every leg's outcome was verified against the expected classification before acceptance (D10 §3).

## 3. Leg inventory and observed outcomes (Fact — all verified)

| Leg | Surface | Observed outcome |
|---|---|---|
| 01 | relate auto-accept (Causes, 0.90, trusted) | AUTO ACCEPT, exit 0 |
| 02 | relate low confidence (0.55) | REVIEW REQUIRED (below floor 0.70) |
| 03 | relate unknown predicate | REVIEW REQUIRED (vocabulary extension) |
| 04 | relate retired predicate `type` | AUTO REJECT |
| 05 | relate phantom subject | AUTO REJECT (phantom reference) |
| 06 | relate `-batch` 1203 submissions | auto-accepted 1 · review 3 · escalation 1 · duplicates 1198 · conflicts 1 · persisted 13 · exit 0 |
| 07 | contradictions `-impact` | 1 Logical entity, severity high, impact map populated |
| 10/11 | CE-2 competing trusted sources | accept + ESCALATION REQUIRED (Logical), both retained |
| 12/13 | CE-3 confidence reversal 0.92→0.12 | accept + ESCALATION REQUIRED (Source, delta 0.80) |
| 14/15 | CE-4 temporal windows 2023/2026 | accept + REVIEW REQUIRED (`temporal distinction:`) |
| 16/17 | CE-5 Supports vs Contradicts | accept + ESCALATION REQUIRED (Semantic) |
| 18/19 | CE-7 same claim different actor | accept + ESCALATION REQUIRED (Source provenance) |
| 20/21 | explain / trace accepted relationship | full chain reconstructed, `missing links: none` (AC-11) |
| 22 | trace crafted `fa-relationship-901` | exit 0, missing evidence link **disclosed**, never fabricated |
| 30/31 | relate Supports / Contradicts accepted | AUTO ACCEPT both |
| 32/33 | synthesis over influence-a / influence-b | exit 0; different result digests; materialised renders emitted |
| 34 | influence comparison | INFLUENCE CONFIRMED: digests differ, type visible in renders, 3 FA-RELATIONSHIP manifest blocks |
| 40–45 | refusals: bare, unknown sub, 3 future surfaces, missing -location | all exit 2, typed usage refusals |

## 4. A1 Part III traceable test matrix (Fact)

| TM | Area | Requirement | Evidence | Result |
|---|---|---|---|---|
| TM-1 | Candidate | candidate created | `01-` (`candidate: FA-RELATIONSHIP/rel-cand-…`) | PASS |
| TM-2 | Candidate | schema validated | `04-`/`05-` rejections; unit suite | PASS |
| TM-3 | Assertion | assertion created | `01-` (`assertion: FA-RELATIONSHIP/rel-assert-…`) | PASS |
| TM-4 | Governance | review invoked | `02-`, `03-`, `15-` | PASS |
| TM-5 | Governance | decision issued | `21-` decision trace step | PASS |
| TM-6 | Governance | escalation supported | `11-`, `13-`, `17-`, `19-` | PASS |
| TM-7 | Promotion | relationship promoted | `01-` (`relationship: FA-RELATIONSHIP/rel-act-…`) | PASS |
| TM-8 | Provenance | source preserved | `20-` provenance block; `21-` source step | PASS |
| TM-9 | Revision | revisions retained | `13-` (CE-3 history preserved) | PASS |
| TM-10 | Contradiction | contradiction surfaced | `07-`, `11-` | PASS |
| TM-11 | Vocabulary | vocabulary governed | `01-`/`03-`/`04-` + D4 | PASS |
| TM-12 | Persistence | relationship stored | `01-` persisted lines; legs 20–22 read-back | PASS |
| TM-13 | Discovery | Pathfinder consumption | extended-vocabulary reconciliation (D4 §2); estate-record availability (20–34) | PASS (surface posture — see D7 §4) |
| TM-14 | Understanding | Synthesis consumption | `32-`/`33-`/`34-` influence reproduction | PASS |
| TM-15 | Governance | Auto Accept | `01-`, `10-`, `12-`, `14-`, `16-`, `18-`, `30-`, `31-` | PASS |
| TM-16 | Governance | Auto Reject | `04-`, `05-` | PASS |
| TM-17 | Governance | Review Required | `02-`, `03-`, `15-` | PASS |
| TM-18 | Governance | Escalation Required | `11-`, `13-`, `17-`, `19-` | PASS |
| TM-19 | Conflict | provenance conflict | `19-` (CE-7) | PASS |
| TM-20 | Conflict | temporal conflict | `15-` (CE-4) | PASS |
| TM-21 | Conflict | logical conflict | `11-` (CE-2) | PASS |
| TM-22 | Recovery | replay reproducible | unit suite; deterministic classification (pinned policy constants) | PASS |
| TM-23 | Audit | promotion reconstructable | `21-` (`missing links: none`) | PASS |
| TM-24 | Boundary | no Synthesis ownership violation | D7 §5 audit | PASS |
| TM-25 | Boundary | no governance bypass | D7 §5 audit | PASS |

## 5. WSG-SYNP acceptance tests (Fact)

SYNP1-T1/T2/T3 → legs 01/04–05/21 · SYNP2-T1/T2/T3 → legs 01/02/05 · SYNP3-T1/T2/T3 → legs 01/03/04 · SYNP4-T1/T2/T3 → legs 07/11, 17 + Synthesis availability (32–34) · SYNP5-T1/T2/T3 → D8 (estate placement, lineage, no delete path) with leg 20–22 read-back · SYNP6-T1/T2/T3 → legs 20/21/07. **All PASS.**

## 6. CE coverage (Fact)

CE-1 → 10/11/13 · CE-2 → 10/11 · CE-3 → 12/13 · CE-4 → 14/15 · CE-5 → 16/17 · CE-6 → 07 impact map · CE-7 → 18/19 · CE-8 → 06 batch. **All exercised; all dispositions in D5 §5.**

## 7. Mandatory regression coverage (Fact — fixture reuse, no recreation)

The preserved corpus is untouched by this realisation: FX-A/B/C/D/E/F and EX-SUN were not regenerated; `/tmp/syn-*`, `/tmp/d04-*`, `tests/results/.../WSG-D04*` and prior evidence directories were not modified. The battery built a **new** estate (`/tmp/synaptic-estate`) from the same certified generated fixtures. Relationship influence is additionally reproduced **on the Synaptic estate itself** (legs 32–34), which is the AC-7 regression demonstration required by the act. Determination: **PASS**.
