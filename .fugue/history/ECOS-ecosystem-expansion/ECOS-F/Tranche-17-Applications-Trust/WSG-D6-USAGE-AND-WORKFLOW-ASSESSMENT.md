# WSG-D6 — Usage & Workflow Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01 (§14 WSG-D6; §1 primary question)
> Workstream: T17-W1 WS-G — Proof Of Usability
> Deliverable class: WS-G execution-package record (Tranche-17, mutable while ECOS-F:17 is open)
> Date: 2026-12-10 · Status: EXECUTED — DELIVERED

## 0. The Question Assessed

> Can users, operators, developers and applications use the realised system
> **without requiring knowledge of RTM, CEM, Verification Packs or
> Validation Harnesses** to achieve useful outcomes? (commission §1)

Charter core principle of record (AUTHORITY-ECOS-F-16-WS-G-CHARTER-01):
a user should be able to **Import · Query · Replay · Recover · Inspect ·
Govern** knowledge without direct interaction with validation tooling.

## 1. Persona Assessments

### Operator (honest posture: USABLE CORE / EDGES OPEN)

- **Usable today (evidence: WSG-D3 §2):** intake workflow
  (`import → inspect → query → explain`), governed exchange between two
  participants (`lattice-exchange` export/import), operational posture
  (`status / doctor / diagnostics / audit / validate`), understanding
  generation and replay, runtime/store selection across fs/sqlite/postgres.
- **Not yet usable:** preservation workflows (snapshot/archive/recovery/
  rehydration — proposed), contradiction exploration, lifecycle-as-workflow
  beyond lifecycle subcommands. None claimed usable (WSG-D3 statuses).
- **Harness independence:** the operator workflows above are command-level;
  no RTM/CEM/verification-pack knowledge appears in any command contract
  (WSG-D3 §0–§2 evidence). **Fact-supported for the usable core.**

### Developer (honest posture: USABLE CORE / SDK GAP)

- **Usable today (evidence: WSG-D4 §4):** build, provider extension
  (documented pattern), knowledge authoring → import → query → explain,
  exchange walkthrough, evidence-package reading.
- **Gaps:** no public SDK package (`internal/` module visibility — WSG-D4
  §0); canonical examples (EX-CONF, EX-EXCH walkthrough doc, EX-LENS-101)
  not yet authored — the developer-experience backbone is scheduled
  (WSG-D5 P2), not delivered.

### User / applications (honest posture: NOT YET)

- No user-facing application or application-runtime surface exists of
  record (WSG-D4 §5 — Application Runtime: none realised). This is the
  honest edge of Proof Of Usability: users reach the fabric only through
  operator/developer instruments today.

## 2. Charter Workflow Coverage

| Charter verb | Coverage | Evidence |
|---|---|---|
| Import | **Covered** | `lattice import`; `lattice-exchange -mode import` |
| Query | **Covered** | `lattice query` (B-9 + object fast path) |
| Replay | **Covered (instruments)** | replay across demonstration CLIs and evidence packages; `lrv` remains the Reference replay instrument (R-17-2) |
| Inspect | **Covered** | `inspect / trace / explain / verify / enumerate / capabilities` |
| Govern | **Partial** | governance routes as descriptive data (REQ-9-05); review/challenge/approval surfaces proposed (WSG-D3 WSG-S7) |
| Recover | **Not yet** | F:12 §9 model of record; operator recovery surface proposed (WSG-D5 P4) |

## 3. Usability Friction Register

| # | Friction | Severity | Addressed by |
|---|---|---|---|
| F-1 | Canonical examples absent — new developers must read instrument headers | Medium | WSG-D5 P2 (EX-CONF/EX-EXCH/EX-LENS-101) |
| F-2 | No public SDK — integrators must shell out to CLIs | Medium | WSG-D5 P2-5 (ADR-gated) |
| F-3 | Preservation workflows unsurfaced — recovery is model-only | High (for operational adoption) | WSG-D5 P4 |
| F-4 | Governance surfaces read-only-adjacent (challenge/approval absent) | Medium | WSG-D5 P3-5 |
| F-5 | Three-runtime distinction must be taught (Reference/Operational/Application) | Low (documentation task, accepted discipline) | R-17-5 doc structure; P2 examples embed it |

## 4. Determination Against The Primary Question

**Inference (stated as such):** for the operator and developer personas,
the answer to the commission's primary question is **yes for the realised
core** — import, query, inspect, exchange, understanding, replay and
posture are achievable through documented commands without validation-
tooling knowledge. It is **no, honestly, for**: preservation/recovery as
operator workflow, governance interaction surfaces, and any user-facing
application. This is the Presence ≠ Influence discipline applied to
usability: the usable surface is exactly what exists, no more
(DISPOSITION-02 §11).

**No usability claim is made here as "proven"** — Proof Of Usability for
the tranche requires measurable demonstration under serial commissioning
(R-17-4; DECOR Exit expectations). This assessment establishes the
baseline posture and the friction register that the demonstration will
need to close.

## 5. Classification Discipline

- **Facts:** command contracts (WSG-D3/D4 citations); charter verb list;
  CF-WSG statuses.
- **Inferences:** persona postures and the §4 determination — reasoned
  strictly from realised-surface evidence; no user trials were conducted
  (none exist of record); the word "usable" is bounded to
  documented-command achievability.
- **Assumptions:** none beyond inherited foundations (R-17-1).

**Confidence Score: 82 · Level: HIGH** — every usability claim is anchored
to a cited command of record or explicitly marked not-realised; the
assessment avoids both overclaiming and false modesty by tying each
posture to the WSG-D3/D4 status discipline.
