# ECOS-F:9:2 — D-6: M-7 Mapping (M7-1..M7-10 → Implementation Obligations)

> Deliverable of ECOS-F:9:2 (commission §5 D-6; specification only).
> Executor: Fugue agent · Date: 2026-11-27. Commission question served:
> Q7 (AC-9-2-6).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Maps the
> governing milestone conditions (AUTHORITY-M-7-DEFINITION-01) to the
> specification clauses that define them and the future implementation
> obligations that must discharge them. M-7 remains unachieved; nothing
> here modifies the definition (N-6).

## 1. Mapping table

| Milestone | Specification basis (this estate) | Implementation obligation (future work unit) | Evidence obligation (future) |
|---|---|---|---|
| **M7-1** — a realised RE-EVALUATE capability exists | D-1 concept model; REQ-9-01..REQ-9-10 | **:9:4** — implement the engine atop the :7:3 foundations per D-1/D-2/D-3 (REVAL request, input assembly, evaluation, outcome production, routing) | Live REVAL requests and outcomes on the certified estate |
| **M7-2** — accepted Understanding artefacts consumable as re-evaluation inputs | D-2 RI-1 class + A-1..A-7; S-3 contracts | **:9:4/:9:5** — implement RI-1 consumption through the S-3 contracts (read-only, B-1..B-5/IP/IX-conformant, provider-neutral M6-9 posture) | Demonstrated consumption of admitted `ecos/understanding/<name>@<version>` artefacts in live re-evaluations |
| **M7-3** — outcomes deterministic for equivalent inputs | REQ-9-03; D-1 replay-context field; LC-4 scheduling determinism | **:9:4** — pin every nondeterminism source (resolver state, timing) into the replay context or exclude it from evaluation | Deterministic-reproduction demonstrations: same pinned input set → same outcome class/content |
| **M7-4** — provenance-traceable re-evaluation | REQ-9-02/REQ-9-06; NSR-4; A-5 | **:9:4/:9:5** — CR-5 carriage on every request, outcome and lifecycle record; lineage chain trigger→request→outcome→routing | Lineage inspection: every re-evaluation trace reconstructable from appended lineage |
| **M7-5** — re-evaluation never persists trust content | REQ-9-07; NSR-3; A-3; PO-3 | **:9:4/:9:5** — enforce verdict-free records; reject verdict-bearing inputs | Demonstration that no lifecycle record carries/cache/persist a verdict; use-time consumption shown |
| **M7-6** — re-evaluation respects replay doctrine | REQ-9-08; D-4 §3.1 | **:9:4** — pinned-input replay, deterministic reproduction, typed fail-closed handling, verdict-free replay reporting per RP-1..RP-6 / FM-1..FM-5 lineage | Replay demonstrations incl. fail-closed handling of malformed/failing inputs (FCQR-8-01 guidance analog: exercise nil/degraded resolver states) |
| **M7-7** — re-evaluation respects boundary doctrine | NSR-5; A-4; PO-2; D-4 §3.4 | **:9:4/:9:5** — boundary-conformant Understanding consumption; refusal paths for prohibited crossings (IP/IX vocabulary) | Boundary behaviour evidence on canonical B-1..B-5 identifiers; no prohibited crossing (FCQR-8-07 guidance: value-content-aware checks where applicable) |
| **M7-8** — lifecycle progression governed and auditable | REQ-9-04; LC-6; RO-2 always-produced | **:9:4/:9:5** — governance routing records for every outcome; audit trail complete | Audit demonstration: every lifecycle progression traceable to a governance act, every re-evaluation to its routing record |
| **M7-9** — no distributed execution capability required | NSR-6; REQ-9-09; A-6 | **:9:4/:9:5** — single-node realisation; governed consumption of distributedly-originating inputs without distributed machinery | Posture evidence: engine and lifecycle surfaces operate single-node; distributed-origin consumption demonstrated |
| **M7-10** — independent validation confirms | The adopted baseline: **:9:6** certification assembly → **:9:V-01** independent validation (per the :8:10 → :8:V-01 pattern) | **:9:6** — assemble CP-4-extension certification package (no new certification family; CP4-C1..C8 floor re-demonstrated); **:9:V-01** — disproof-favouring validation | Validation determination against the assembled package; PASS/WITH-OBSERVATIONS posture with dispositions |

## 2. Minimum specification estate for implementability (Q7)

The estate defined by D-1..D-5 is the minimum required for M7-1..M7-9 to
become implementable:

- **Engine definition** (D-1: REVAL request, REQ-9-01..10) — required for
  M7-1/3/6.
- **Input admissibility** (D-2: RI-1..RI-6, A-1..A-7) — required for
  M7-2/5/9.
- **Closed outcome space** (D-3: RO-1..RO-5, PO-1..PO-10) — required for
  M7-4/5/8 and the zero-grant property.
- **Lifecycle concept boundaries** (D-4: LC-1..LC-6 + doctrine
  interactions) — required for M7-6/7/8 and for the :9:3 machinery
  specification to have a fixed target.
- **Normalised constraints** (D-5: NSR-1..NSR-7) — the conformance frame
  every implementation clause must satisfy (M7-5/7/9).

Two items remain open at :9:2 grade and are recommended to :9:3 (D-7):
the full normative machinery specification for S-2 surfaces (stimulus
classes, schedule model, projection model) and the certification-
requirements mapping (CP-4 extension mapping incl. FCQR-8-03
disposition). M7-10 requires the completed two-half estate.

## 3. Finding

**F-9-2-D6-1.** Every milestone condition M7-1..M7-10 maps to explicit
specification clauses, a named future implementation obligation, and an
evidence obligation — with :9:4/:9:5 as the realisation work units and
:9:6/:9:V-01 as the certification/validation posture per the adopted
baseline. The minimum implementable estate is identified, and its two
open items are routed to :9:3. M-7 remains unachieved; nothing herein
modifies its definition. AC-9-2-6 is served at candidate grade.

*End of D-6.*
