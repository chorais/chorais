# ECOS-F-14-DS — Execution Record

Work Unit: ECOS-F:14 — Canonical Scenario Corpus, Demonstrations and Validation Corpus (behavioural validation programme executed alongside the pending F:14:4 review)
Commission: AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01
Mandated corpus: chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/ (shared-understanding/, implementation-architecture/, platform-decisions/); ADR-0145..ADR-0150; Lattice Implementation Feasibility Report
Standing instruction: scenarios must "emerge from programme intent rather than being synthetic examples"; **optimise for truth, not completion**.

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

Execution date: 2026-12-02
Lattice HEAD at execution: 4cc637f (ECOS-F-14-3 preservation baseline; **no implementation changes in this unit** — all evidence is additive test/CLI artefacts and uncommitted working-tree files; no preservation grant executed)
Chorais HEAD at execution: 074b1877 (governance records additive and uncommitted)

---

## 1. Executive Summary

The canonical scenario corpus (LS-1..LS-7) was authored from the programme intent
record and executed in all three mandated modes. Seven per-scenario estates
(`/tmp/ws14ds/ls1..ls7`, fresh each — ET-1 duplicate refusal honoured), one CLI driver
transcript, one automated test suite, seven operator runbooks, documentation examples,
demonstration packs and this record. Per Commission §9, every scenario carries a
reconciliation table recording where the implementation is incomplete, missing, drifted
or wrong — the corpus records **ten honest gaps (G-1..G-10)**, headlined by G-1:
**discovery is perspective-invariant**, proven by identical ordering digests across three
scenarios. SP-7 ("discovery varies by perspective and lens") **cannot be satisfied as
written** by the current implementation and is recorded as a gap, per commission intent —
not massaged into a pass.

## 2. Deliverable Map (F14-DS-D1..D10)

| Deliverable | Artefact | Content |
|---|---|---|
| F14-DS-D1 Scenario Corpus | `ECOS-F-14-DS-d1-scenario-corpus.md` | LS-1..LS-7 with origins, data, per-scenario validation matrices (§6) and reconciliation tables (§9); honest-gap register G-1..G-10 (§4); SP-1..SP-10 coverage (§6) |
| F14-DS-D2 Test Matrix | `ECOS-F-14-DS-d2-test-matrix.md` | Scenario × mode × expectation matrix; negative-expectation rows |
| F14-DS-D3 Operator Runbooks | `ECOS-F-14-DS-d3-operator-runbooks.md` | R-1..R-7, operator-first walkthroughs with expected outcomes |
| F14-DS-D4 Documentation Examples | `ECOS-F-14-DS-d4-documentation-examples.md` | Example excerpts derived from the scenarios |
| F14-DS-D5 CLI Demonstration Scripts | `ECOS-F-14-DS-d5-cli-demonstration-scripts.md` | Mode B script documentation |
| F14-DS-D6 Automated Validation Suite | `ECOS-F-14-DS-d6-automated-validation-suite.md` | Mode A suite documentation (`tests/scenarios_test.go`) |
| F14-DS-D7 Understanding Demonstration Pack | `ECOS-F-14-DS-d7-understanding-demonstration-pack.md` | Understanding demonstrator evidence (echo demonstrator; production gap G-2 disclosed) |
| F14-DS-D8 Knowledge Evolution Demonstration Pack | `ECOS-F-14-DS-d8-knowledge-evolution-demonstration-pack.md` | UPS-2 successor chains; UPS-9 boundary disclosed (G-6) |
| F14-DS-D9 Perspective & Lens Demonstration Pack | `ECOS-F-14-DS-d9-perspective-lens-demonstration-pack.md` | The SP-7 negative-result pack — digest table proving perspective-invariance |
| F14-DS-D10 Aha-Moment User Walkthroughs | `ECOS-F-14-DS-d10-aha-moment-user-walkthroughs.md` | W-1..W-7 aha-moment walkthroughs with DEMONSTRATED / PARTIAL / NOT YET DEMONSTRABLE statuses |

All deliverables carry the status line: REVIEW-READY — INEFFECTIVE UNTIL
AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01.

## 3. Scenario Execution Matrix (LS-1..LS-7)

Evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.log`
(driver `.sh`; 97 commands; **94 exit-0; 3 intended honest failures**, each preceded by a
`--- NOTE:` banner).

| Scenario | Outcome | Key evidence |
|---|---|---|
| LS-1 Delayed Project | WORKS (preservation); SP-7 gap | Two contradictory assertions ACTIVE with typed `Contradictions`; DM-1 chain both candidates; digest pair `9d8dd600…` **identical** before/after perspectives |
| LS-2 Corporate Reorganisation | WORKS (lineage); content-plane gap | SUPERSEDED successor, predecessor retained; ACTIVE/RETIRED/TOMBSTONE rows; post-retirement discovery **fail-closed** (`estate inconsistency`) — intended failure #1 |
| LS-3 Product Strategy Conflict | WORKS; SP-7 gap | Three pairwise-contradicted objectives all ACTIVE and queryable; digest pair `e929d81a…` identical |
| LS-4 Family Memory | WORKS (coexistence); confidence-retrieval gap | CC 0.55 vs 0.80 memories coexist with PCP; discovery confidence-invariant (G-5) |
| LS-5 Knowledge Evolution | WORKS (assertions); UPS-9 gap | 3-version successor chain, confidence 0.60→0.72→0.84; `perspective update` → UPS-9 refusal — intended failure #2 |
| LS-6 Understanding Formation | PARTIAL | `IR-1: class "SIGNAL" is not a declared register class` — intended failure #3 (no Signal class, G-4); signals enter as assertions; understanding demonstrator `UNDERSTANDING: PASS` (evidence package preserved); engram created/verified, content withheld |
| LS-7 Meaning of "Customer" | WORKS (coexistence); SP-7 + confidence gaps | Four role definitions coexist, cross-recorded PCP; digest pair `4c12e5f7…` identical |

All negative outcomes retained verbatim in the transcript; none laundered.

## 4. Honest-Gap Register (summary; full definitions in D1 §4)

G-1 discovery perspective-invariant (SP-7) · G-2 understanding→engram production is
operator craft · G-3 retired content withheld + post-retirement discovery fail-closed ·
G-4 no Signal class (IR-1) · G-5 confidence recorded but not retrieval-selective ·
G-6 evolution realised for assertions only (UPS-9) · G-7 perspective/lens/engram content
withheld on all CLI surfaces (B-7) · G-8 no roles/permissions (classification-driven only)
· G-9 anonymous mutation (PSU-004) · G-10 successor-id derive-from-tip.

Routing: G-1, G-5 and G-7 require **future Authority disposition** (perspective-scoped
discovery, confidence-selective retrieval, content-visibility posture) — they lie outside
F:14 implementation scope and align with F:14:4 findings WTW-1/WTW-3/WTW-4. The remainder
are disclosed posture/feature boundaries consistent with prior dispositions.

## 5. Acceptance Criteria (Commission §7) — Per-Scenario Validation

Each scenario's validation matrix is recorded in D1 §5. Aggregated posture:

| Item | Result across LS-1..LS-7 |
|---|---|
| Assertions | YES in all 7 — competing understanding preserved (SP-1/SP-3/SP-4 demonstrated) |
| Discovery Queries | YES in all 7 — DM-1 chain, monotonic narrowing, persisted records |
| Explanation Chain | YES in all 7 — `explain`/`trace` legends (SP-6/SP-10 demonstrated) |
| CLI Demonstration | YES in all 7 (Mode B transcript) |
| Automated Test | YES in all 7 (Mode A suite) |
| Signals | PARTIAL — no Signal class (G-4); operator actions enter as assertions |
| Perspectives | PARTIAL — records exist, addressable, verifiable; content withheld (G-7); **no influence on discovery (G-1)** |
| Lenses | PARTIAL — same posture; **no lens input to discovery** |
| Understanding | PARTIAL — no production surface (G-2); echo demonstrator passes |
| Engrams | PARTIAL — first-class records; production is operator craft (G-2), content withheld (G-7) |

Design principles (Commission §3): SP-1..SP-4, SP-6, SP-10 demonstrated; SP-5 partial
(lineage yes, content plane withheld — G-3); SP-7 **not met** (G-1); SP-8, SP-9 partial
(G-2, G-8).

## 6. Verification Results

| Gate | Result | Evidence |
|---|---|---|
| Mode A scenario tests | `go test ./tests/ -run TestLS -v` — **7/7 PASS** | `ECOS-F-14-DS-modeA-tests.log` |
| Mode B CLI driver | 97 commands; 94 exit-0; 3 intended honest failures (LS-2 fail-closed, LS-5 UPS-9, LS-6 IR-1) | `ECOS-F-14-DS-scenarios.log` (+ `.sh` driver) |
| Full test suite | `go test ./...` — 36 packages ok | `ECOS-F-14-DS-corroborating-gates.log` |
| vet / build | clean | same log |
| gofmt | only the two pre-existing drift files (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`) — untouched, as instructed | same log |
| Understanding demonstrator | `UNDERSTANDING: PASS`; evidence package preserved | `ECOS-F-14-DS-understanding-evidence/evidence-package.yaml` |

Mode A asserts the honest gaps as expectations: digest invariance (LS-1/LS-3/LS-7), the
fail-closed estate-inconsistency error (LS-2), the UPS-9 refusal (LS-5) and the IR-1
refusal (LS-6). The tests therefore fail if a future change masks these behaviours.

## 7. Governance Compliance Statement

- Commission scope respected: scenario corpus, demonstrations, validation, runbooks,
  documentation. **No implementation change, no new registry family, no architecture
  determination, no D-3 activation, no pause lifted, no ADR-0145..0150 touched, Register
  Revision 14 in force throughout** (F14-ARCH-1 Option B / ADR-0150 posture maintained).
- F:12 determinations intact; F:13 certification outcomes untouched; F:14:4 review remains
  pending and was not influenced or advanced by this unit.
- **No commits in either repository; no preservation grant was outstanding or executed.**
  Chorais working tree carries D1..D10 + this record (additive); lattice working tree
  carries the evidence logs and `tests/scenarios_test.go` (additive). Chorais scratch
  files remain excluded from any future commit.
- Negative outcomes honest and traceable: every intended failure NOTE-bannered in Mode B
  and asserted in Mode A. No fabricated positive findings.
- This unit ran alongside the pending F:14:4 review; its findings (WTW-1..WTW-8) were
  treated as established context, not re-derived or duplicated.

## 8. Disclosed Limitations

1. LS-5's discovery phase was executed in LS-6's estate rather than its own (single-class
   LS-5 phase); the shared discovery pattern is evidenced end-to-end in LS-6.
2. The understanding realisation exercised is the echo demonstrator (`cmd/understanding`,
   IA-05); no production understanding machinery exists (G-2, WTW-1/WTW-8).
3. Engram creation references the placeholder understanding-event (`fa-understanding-event-000`);
   this is operator craft, disclosed rather than hidden (G-2).
4. Scenario estates are disposable (`/tmp/ws14ds/`); the authoritative evidence is the
   captured logs, not the estates.
5. G-9 (anonymous mutation) is carried forward from F:14:4 d6 and not re-demonstrated here.

## 9. Authority Review Recommendations

1. Receive F14-DS-D1..D10 and this record as the ECOS-F-14-DS execution estate.
2. Adjudicate the SP-7 posture explicitly: the canonical corpus's central behavioural
   claim (discovery varies by perspective and lens) is **not met** (G-1). This is a
   tranche-shaping gap consistent with WTW-1 and should be dispositioned — accepted as a
   certified-posture boundary or routed to a future implementation tranche — rather than
   tracked silently.
3. Confirm intended postures for G-3 (retired content withholding / fail-closed discovery),
   G-5 (confidence-selective retrieval) and G-7 (B-7 content plane), which bound several
   aha moments.
4. Note that D10 demonstrates the substrate aha moments convincingly (SP-1..SP-4, SP-6,
   SP-10) and records the interpretive-layer aha moments as NOT YET DEMONSTRABLE, per
   the "optimise for truth" standing instruction.
5. Authorise preservation of this unit's governance records (chorais) and evidence logs
   plus `tests/scenarios_test.go` (lattice) when review concludes.

*End of ECOS-F-14-DS execution record.*
