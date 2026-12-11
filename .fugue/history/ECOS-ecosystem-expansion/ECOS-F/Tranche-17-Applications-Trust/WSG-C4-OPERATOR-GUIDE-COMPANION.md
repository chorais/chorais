# WSG-C4 — Operator Guide Companion

> Commission: AUTHORITY-ECOS-F-17-WS-G-CANONICAL-01 (§11 WSG-C4)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Date: 2026-12-10 · Status: EXECUTED · ACCEPTED (CANONICAL-01-DISPOSITION-01 §1, 2026-12-10)
> Companion to WSG-C1/C2/C3. Written for operators; no programme-history knowledge required.

## 1. What this companion is

A single index into the three canonical examples from the operator's
seat: what to read first, what to run, and what "good" looks like. Every
command below was executed and its output verified on 2026-12-10
(sandboxes `/tmp/conf-lens-demo`, `/tmp/exch-demo`); the canonical
examples carry the full transcripts and citations.

## 2. The three questions, and where each is answered

| Question | Read | Run (essence) |
|---|---|---|
| *What is confidence?* | WSG-C1 | `assertion create … --confidence 0.86` → `assertion show` → `query` threshold filter → `understand -confidence …` |
| *How does knowledge move without losing provenance?* | WSG-C2 | `lattice-exchange -mode export …` → hand over exchange point → `-mode import …` → inspect provenance + governance records |
| *Why does the understanding change when the lens changes?* | WSG-C3 | `understand -lenses lens-governance` vs `-lenses lens-operational`; chain-order swap; `-conflict-strategy visibility` |

## 3. Five-minute first contact with the runtime

```sh
cd /path/to/lattice && go build -o /tmp/lattice ./cmd/lattice
mkdir -p /tmp/op-store

# create → show → query (confidence is visible at every step)
/tmp/lattice assertion create OP-001 -provider filesystem -location /tmp/op-store \
  --statement "Operator first contact" --confidence 0.9
/tmp/lattice assertion show OP-001 -provider filesystem -location /tmp/op-store
/tmp/lattice query -provider filesystem -location /tmp/op-store \
  -payload $'from:\n  - FA-ASSERTION\nwhere:\n  - canonical confidence>0.5'

# feel a lens change (needs a store with Active lens/perspective records — see WSG-C3 §5)
/tmp/lattice understand -location /tmp/ex-lens-estate -perspective lens-observer \
  -question "…" -evidence OP-001 -confidence 0.9 -lenses lens-governance
/tmp/lattice understand … -lenses lens-operational        # digests differ — by design
```

## 4. Things that will refuse, on purpose (operator expectations)

The runtime fails closed. These refusals are the system protecting
evidence and governance — expected behaviour, each verified:

| You will see | Because | Where verified |
|---|---|---|
| `Canonical Confidence "1.2" is not a canonical confidence value: the value exceeds 1` | Values are decimals in [0,1]; never clamped | WSG-C1 §4 |
| `ET-1 invoke [E-ENUM-MEMBERSHIP] … only an Active … perspective is executable` | Draft perspectives/lenses are not governance-released | WSG-C1 §4; WSG-C3 §9 |
| `0 accepted, 1 refused (agreement matched: false)` (exit 0) | Exchange import requires the identical agreement; refusals are recorded evidence, store untouched | WSG-C2 §6.1 |
| `ET-1 exchange-write: write-once refusal … file exists` (exit 1) | Exchange points and reports are write-once evidence surfaces | WSG-C2 §6.2 |
| `artefact digest mismatch: manifest …, received …` | Tampered transport is refused; refusal recorded as a governance record | WSG-C2 §6.3 |
| `ET-1 persist: record already exists` (lrv, same root) | The reference runtime is clean-room/write-once; replay into a fresh root | WSG-C1 §6.2 |

## 5. Operator rules of thumb

1. **Understand is read-side.** It never mutates the store (verified by
   file census). Proposals/candidates/engrams are written by lifecycle
   surfaces under governance.
2. **Refusals are evidence.** Record them; don't retry around them.
   Exchange refusals persist as real governance documents.
3. **Exchange points are hand-over units.** The directory *is* the
   transport; never edit anything inside it — import re-verifies every
   digest.
4. **Second import of the same point needs `-report <path>`** — the
   default import report is write-once.
5. **lrv is the reference instrument, not a daily driver.** Use it for
   descriptor-driven canonical runs and journal replay; operational work
   belongs to `lattice` / `lattice-exchange`. Never modify `lrv` behaviour
   — changes require an explicit Authority act (Protected Programme Asset).
6. **Stewardship domains are capabilities, not services.** Lattice,
   Synaptic, Pathfinder, Synthesis, Iceberg, RegistryHub and Governance
   name *responsibilities*; the commands you run are their operational
   surfaces. Do not look for a "synaptic server" — there is none (CF-WSG-4).

## 6. Reading order for new operators

1. WSG-C1 §2 (canonical explanation of confidence) — ten minutes, no
   prerequisites.
2. WSG-C2 §2–§4 (exchange in principle and in practice).
3. WSG-C3 §2 (the lens idea, via the five-subject corpus) then §5 (run it).
4. This companion §4–§5 as the standing reference.
5. Only then, if needed: the models of record in
   `ECOS-F/shared-understanding/` — each canonical example cites the exact
   passages, so you read what is authoritative, not everything.

## 7. What is deliberately NOT here

- Operator surfaces for Iceberg preservation workflows (snapshot/archive/
  recovery/rehydration) — not yet built; scheduled P4 (WSG-D5 §1) behind
  authority gates AG-1/AG-3.
- Administrative surfaces for RegistryHub — scheduled P3.
- Governance interaction surfaces — scheduled P3/P5 posture (AG-4).
- Any application runtime — none exists; future work.

Recorded as open work, never claimed present (Presence ≠ Influence).

**Confidence Score: 85 · Level: HIGH** — every command verified by
execution; open gaps disclosed.
