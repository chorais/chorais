# F14-DS-D1 — Scenario Corpus

**Workstream:** WS-14-DS Canonical Scenario Corpus and Behavioural Validation Programme
**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01
**Tranche:** ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01
**Register Revision:** 14
**Lattice baseline:** `4cc637f` + uncommitted working tree (no preservation grant issued for this unit; no commits made)

---

## 1. Purpose and Authority Basis

This corpus is the canonical behavioural reference for the Lattice ecosystem, produced under
AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01. The scenarios were **not** synthetic: each is grounded in
programme intent recovered from the mandatory corpus — ADR-0145–0150, the shared-understanding,
implementation-architecture and platform-decision histories under
`chorais/.fugue/history/ECOS-ecosystem-expansion/ECOS-F/`, and the Lattice Implementation Feasibility
Report — and reconciled against the realised implementation evidence produced by ECOS-F:14:4
(AUTHORITY-ECOS-F-14-4-COMMISSION-01 deliverables d1–d10).

Per Commission §3, the corpus demonstrates how Lattice behaves differently from traditional databases,
document repositories, knowledge bases, search systems and single-source-of-truth architectures — and
per Commission §9, it records **explicitly and without masking** where the realised implementation does
not yet satisfy programme intent.

## 2. Execution Posture

Every scenario was executed in all three commissioned modes:

- **Mode A (automated tests):** `lattice/tests/scenarios_test.go` — `TestLS1..TestLS7`, all PASS
  (evidence: `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-modeA-tests.log`).
- **Mode B (CLI scripting):** `ECOS-F-14-DS-scenarios.sh` driver, 97 commands across seven fresh estates
  (evidence: `ECOS-F-14-DS-scenarios.log`; 3 non-zero exits, each an intended honest refusal recorded in §5).
- **Mode C (human walkthrough):** `F14-DS-D3` runbooks and `F14-DS-D10` walkthroughs, executable by an
  operator with no implementation knowledge, against the same command sequences.

All three modes execute the same behavioural sequences. No production behaviour was added or changed:
the unit produced `tests/scenarios_test.go` and evidence logs only.

## 3. Scenario Set Overview

| Scenario | Theme | Aha moment (intended) | Overall posture |
|---|---|---|---|
| LS-1 Delayed Project | Competing causes, perspectives, risk lens | Disagreement preserved without destroying information | WORKS for preservation; SP-7 gap recorded |
| LS-2 Corporate Reorganisation | Knowledge evolution, temporal truth, retirement | Lattice remembers what was true | WORKS for lineage; SP-5 gaps recorded |
| LS-3 Product Strategy Conflict | Dissonance handling | Truth is not overwritten | WORKS; SP-7 gap recorded |
| LS-4 Family Memory | Competing memories, confidence layering | Understanding improves without deleting alternatives | WORKS for coexistence; confidence-retrieval gap recorded |
| LS-5 Knowledge Evolution | Root-cause refinement | Lattice explains why we changed our minds | WORKS for assertions; UPS-9 gap recorded |
| LS-6 Understanding Formation | Signal→assertion→perspective→lens→understanding→engram | Understanding becomes a first-class object | PARTIAL: chain exists as records; production gap recorded |
| LS-7 Meaning of "Customer" | Definitions vary by perspective | Definitions themselves are contextual | WORKS for coexistence; SP-7 + confidence-retrieval gaps recorded |

## 4. Honest-Gap Register (Commission §9)

The following gaps are demonstrated, evidence-backed, and routed — never masked. They recur in the
per-scenario reconciliation tables.

| ID | Gap | Programme intent | Demonstrated honest outcome | Evidence |
|---|---|---|---|---|
| G-1 | Discovery is perspective-invariant (SP-7) | Discovery varies by perspective and lens | Ordering digest **identical** before/after perspective creation in LS-1, LS-3, LS-7; FA-PERSPECTIVE/FA-LENS outside the ratified discovery scope set (content-free ECOS-F:6 denial) and B-7-denied | `ECOS-F-14-DS-scenarios.log` digests `9d8dd600…`, `e929d81a…`, `4c12e5f7…` (pairs equal) |
| G-2 | Understanding→engram production is operator craft (SP-8) | Engrams represent accumulated understanding produced by understanding machinery | Engram creation references the understanding-event placeholder (`fa-understanding-event-000`, `internal/operator/craft.go`); only in-tree understanding realisation is the echo demonstrator (`cmd/understanding` → UNDERSTANDING: PASS) | LS-6 transcript; `ECOS-F-14-DS-understanding-evidence/evidence-package.yaml` |
| G-3 | Retired content withheld; post-retirement discovery fails closed (SP-5) | Lattice remembers what was true | Retired chain is located, state RETIRED, content withheld per registry query discipline; a post-retirement DM-1 chain refuses: `designated candidate … failed resolution … (estate inconsistency; fail closed)` | LS-2 transcript; asserted in `TestLS2CorporateReorganisation` |
| G-4 | No Signal record class (SM-14-D-1 posture) | Signals enter as first-class objects | `lattice lookup -class SIGNAL` → `UNRESOLVED (IR-1): class "SIGNAL" is not a declared register class`; signals enter as operator-captured assertions | LS-6 transcript |
| G-5 | No confidence-selective retrieval | Highest-confidence perspective retrieval | Confidence is recorded on documents (Canonical Confidence, Perspective Confidence Profiles) but no retrieval operator selects by it; discovery ordering is confidence-invariant | LS-4/LS-7 transcripts, Mode A assertions |
| G-6 | Knowledge evolution realised for assertions only | Evolution across understanding objects | Perspective update → typed refusal `does not declare a Supersedes binding (UPS-9)` | LS-5 transcript; asserted in `TestLS5KnowledgeEvolution` |
| G-7 | Perspective/lens/engram content withheld on all CLI surfaces | Operator-inspectable understanding objects | `show`/`query`/`trace`/`inspect` return located-but-VISIBILITY-DENIED (B-7 fail-closed); records are stored, addressable, verifiable | LS-1/LS-5/LS-6 transcripts |
| G-8 | No roles/permissions on visibility (SM-14-D-7 posture) | Role-driven visibility outcomes | Classification-driven only (Standard delivers; Mesh/withheld denied) — PSU-004 divergence already recorded at F:14:4 | F:14:4 d6 assessment; corpus scenarios avoid role claims |
| G-9 | No identity attribution on mutation | Who changed what | Anonymous record mutation (PSU-004) | F:14:4 d6; not re-demonstrated, carried forward |
| G-10 | Successor-id derivation appends to tip id | Stable chain naming | `ls5-hypothesis-2` → `ls5-hypothesis-2-2` (derive-from-tip); pre-existing behaviour, disclosed, not corrected | LS-5 transcript and Mode A comment |

## 5. Per-Scenario Corpus

### LS-1 — Delayed Project

**Origin:** shared-understanding discussions on competing understanding and perspective (F:14:4 d2
matrix rows "Perspectives", "Discovery chain"); feasibility report §understanding.
**Purpose:** engineering and sales teams hold competing causes for a delivery delay; both are stored,
both are discoverable, a risk lens mediates.

**Data:** two FA-ASSERTION records with cross-referencing `Contradictions` (typed RecordReference
mappings), distinct Provenance (Inferred vs Declared), distinct Perspective Confidence Profiles
(`engineering: 0.85`, `sales: 0.88`); two FA-PERSPECTIVE records; one FA-LENS; one FA-ENGRAM over
perspective+knowledge.

**Validation matrix (Commission §6):**

| Item | Required | Demonstrated |
|---|---|---|
| Signals | Yes | PARTIAL — no Signal class (G-4); operator acts enter as assertions |
| Assertions | Yes | YES — two contradictory assertions coexist (SP-1/SP-4) |
| Perspectives | Yes | YES as records — created, addressed, verifiable; content withheld (G-7) |
| Lenses | Yes | YES as records — same posture as perspectives (G-7) |
| Discovery Queries | Yes | YES — DM-1 chain, monotonic narrowing, persisted record |
| Understanding | Yes | PARTIAL — no understanding production surface (G-2) |
| Engrams | Yes | PARTIAL — engram formed as record via operator craft (G-2) |
| Explanation Chain | Yes | YES — `lattice explain` six-step legend, AM-7 disclosed |
| CLI Demonstration | Yes | YES — Mode B transcript LS-1 section |
| Automated Test | Yes | YES — `TestLS1DelayedProject` PASS |

**Reconciliation (Commission §9):**

| Concept | Originating Discussion | Originating ADR | Implementation Evidence | Demonstrated Behaviour | Remaining Gaps |
|---|---|---|---|---|---|
| Competing understanding preserved | shared-understanding (d2: "Perspectives") | ADR-0147 (registry admission), ADR-0140 D-1 (atomicity) | Both assertions ACTIVE; cross-typed Contradictions admitted | Disagreement preserved without destruction (SP-1/SP-4 met) | None for preservation |
| Perspective influences discovery | shared-understanding (d2: "Perspectives") | ADR-0146 (addressability/discovery) | Digest `9d8dd600…` before AND after perspectives; FA-PERSPECTIVE scope denial | SP-7 **not met** — recorded as G-1 | Perspective-scoped discovery requires Authority disposition (outside F:14 scope) |
| Engram formation | shared-understanding (d2: "Understanding→engram production") | ADR-0146 (addressing of FA-ENGRAM) | Engram record created, verified ACTIVE, VISIBILITY-DENIED content | Engram exists as addressable object (SP-8 partial) | G-2, G-7 |

**Aha moment status:** the preservation aha ("Lattice preserves disagreement without destroying
information") is **demonstrated**. The perspective-influence aha is **not yet demonstrable** and is
recorded as G-1.

### LS-2 — Corporate Reorganisation

**Origin:** shared-understanding discussions on knowledge evolution and temporal truth (d2: "Knowledge
evolution (successor chains)"); ADR-0148 lifecycle posture (UPS-2/UPS-8/DEL-3/DEL-4).

**Data:** `ls2-org-design` assertion v1 (centralised reporting) → UPS-2 successor (federated reporting);
`ls2-policy-escalation` assertion created then retired with tombstone.

**Validation matrix:**

| Item | Required | Demonstrated |
|---|---|---|
| Signals | Yes | PARTIAL (G-4, as LS-1) |
| Assertions | Yes | YES — versioned chain, tip authority (UPS-2/UPS-8) |
| Perspectives | Yes | PARTIAL — records only (G-7); corpus created none in LS-2 to keep evolution claims honest (G-6) |
| Lenses | Yes | PARTIAL — records only (G-7) |
| Discovery Queries | Yes | YES pre-retirement; **fail-closed post-retirement** (G-3) |
| Understanding | Yes | PARTIAL (G-2) |
| Engrams | Yes | PARTIAL (G-2) |
| Explanation Chain | Yes | YES — `explain` on the evolved chain |
| CLI Demonstration | Yes | YES — LS-2 section incl. tombstone rows |
| Automated Test | Yes | YES — `TestLS2CorporateReorganisation` PASS |

**Reconciliation:**

| Concept | Originating Discussion | Originating ADR | Implementation Evidence | Demonstrated Behaviour | Remaining Gaps |
|---|---|---|---|---|---|
| Knowledge evolution with retained history | shared-understanding (d2) | ADR-0148 (UPS-2, UPS-8, DEL-3, DEL-4) | SUPERSEDED successor; predecessor retained; tombstone `ls2-policy-escalation-tomb` | Lattice remembers what was true **structurally** (SP-2/SP-5 partial) | G-3: retired content withheld through CLI; post-retirement discovery fail-closed |
| Temporal truth / historical retrieval | shared-understanding (d2) | ADR-0148 | `registry enumerate` shows ACTIVE/RETIRED/TOMBSTONE; lookup lists active tips only with disclosed note | Honest historical posture; content plane withheld | Same G-3 |

**Aha moment status:** "Lattice remembers what was true" is demonstrated **at the lineage/state plane**;
the content plane of historical retrieval is not yet operable (G-3).

### LS-3 — Product Strategy Conflict

**Origin:** dissonance discussions (d2); ADR-0118 D-6 (contradiction as typed relationships).

**Data:** three FA-ASSERTION objectives (product/engineering/security) with pairwise typed
Contradictions; three FA-PERSPECTIVE; one FA-LENS.

**Validation matrix:** Assertions YES (three coexisting, cross-contradicted); Perspectives/Lenses PARTIAL
(records, content withheld); Discovery YES (digest invariance disclosed); Understanding/Engrams PARTIAL;
Explanation YES; CLI YES; Automated Test YES (`TestLS3ProductStrategyConflict`).

**Reconciliation:** dissonance handling via typed `Contradictions` relationships is IMPLEMENTED
(ADR-0118 D-6); "truth is not overwritten" is demonstrated — all three assertions remain ACTIVE and
queryable. Perspective-influenced conflict resolution is not implemented (G-1).

### LS-4 — Family Memory

**Origin:** confidence/evidence-weighting discussions (d2); ADR-0115 F1-D5 / ADR-0117 D-2 (Fact Status
ladder, confidence semantics); contract fields Canonical Confidence, Perspective Confidence Profiles
(`contracts/families/fa-knowledge.yaml`).

**Data:** two competing memories (1998 Experiential CC 0.55; 2001 Declared CC 0.80) with per-person
confidence profiles and typed Contradictions; two FA-PERSPECTIVE with confidence.

**Validation matrix:** Assertions YES; confidence layering recorded YES (Canonical Confidence +
PCP verifiable in stored documents — asserted in Mode A); Perspectives PARTIAL; Discovery YES but
confidence-invariant (G-5); Understanding/Engrams PARTIAL; Explanation YES; CLI YES; Automated Test YES.

**Reconciliation:** "Understanding can improve without deleting alternatives" — demonstrated (both
memories coexist; SP-4). "Evidence weighting influences retrieval" — **not demonstrated**: no
confidence-selective retrieval operator exists (G-5).

### LS-5 — Knowledge Evolution

**Origin:** root-cause-evolution discussions (d2); ADR-0148 UPS-2.

**Data:** `ls5-hypothesis` refined V1→V2→V3 with rising confidence (0.60→0.72→0.84); perspective
update attempted (refused UPS-9); engram over the evolved chain.

**Validation matrix:** Assertions YES (three-version chain, tip authority, predecessor history);
Discovery not run in LS-5 (single-class estate phase — chain executed in LS-6 for the shared pattern);
Understanding PARTIAL; Engrams PARTIAL; Explanation YES; CLI YES; Automated Test YES
(`TestLS5KnowledgeEvolution`).

**Reconciliation:** "Lattice explains why we changed our minds" — demonstrated for assertions
(successor chain + `explain` legend). Evolution of perspectives/lenses/engrams is typed-refused
(UPS-9) — G-6. Successor naming derives from the tip (`-2-2`) — G-10, disclosed, uncorrected.

### LS-6 — Chorais Understanding Formation

**Origin:** signal→understanding→engram chain discussions (d2: "Understanding→engram production",
"Discovery chain"); SM-14-D-6 (F:14:4 scenario matrix).

**Data:** IR-1 Signal refusal disclosed; two signal-capturing assertions; DM-1 discovery request
`ls6-chorais-request`; FA-PERSPECTIVE + FA-LENS; understanding demonstrator run
(`go run ./cmd/understanding` → UNDERSTANDING: PASS; evidence package preserved at
`ECOS-F-14-DS-understanding-evidence/evidence-package.yaml`); FA-ENGRAM over perspective+knowledge.

**Validation matrix:** Signals PARTIAL (G-4); Assertions YES; Perspectives/Lenses PARTIAL (G-7);
Discovery YES; Understanding PARTIAL (echo demonstrator passes; no production surface — G-2);
Engrams PARTIAL; Explanation YES (`query -trace`, `explain`, `inspect` honest negative); CLI YES;
Automated Test YES (`TestLS6UnderstandingFormation`).

**Reconciliation:** the six-stage chain Governance→Visibility→Discovery→Addressing/Resolution executes
end-to-end and the understanding demonstrator passes — but "understanding becomes a first-class object"
is only **partially** true: engrams are first-class records, their production is operator craft (G-2),
their content is withheld (G-7), and no re-evaluation/maturity machinery exists (d2: "Re-evaluation
loop", "Engram maturity").

### LS-7 — The Meaning of "Customer"

**Origin:** definitional-contextuality discussions (d2); LS-7 commission specification (§5).

**Data:** four FA-ASSERTION definitions (Finance/Sales/Support/Legal), Fact Status Accepted, per-role
Perspective Confidence Profiles cross-recorded (e.g. finance definition carries `legal: 0.40`);
four FA-PERSPECTIVE with role confidences; DM-1 discovery before/after; one FA-ENGRAM.

**Validation matrix:** Assertions YES (four coexisting definitions — SP-3/SP-4); Perspectives PARTIAL
(records; content withheld); Lenses PARTIAL; Discovery YES, digest-invariant across perspectives (G-1);
confidence layering recorded YES, retrieval-selective NO (G-5); Understanding/Engrams PARTIAL;
Explanation YES; CLI YES; Automated Test YES (`TestLS7MeaningOfCustomer`).

**Reconciliation:** "definitions themselves are contextual" — demonstrated at the storage and query
plane: each definition is independently discoverable and queryable, and all four coexist.
"Get the customer definition using the highest-confidence perspective" — **not operable** (G-5).
Perspective-scoped retrieval — **not operable** (G-1).

## 6. Design Principles Coverage (Commission §3)

| Principle | Coverage |
|---|---|
| SP-1 competing understanding stored | Demonstrated (LS-1/3/4/7) |
| SP-2 understanding evolution stored | Demonstrated for assertions (LS-2/5); G-6 beyond |
| SP-3 ambiguity preserved | Demonstrated (LS-4/7 coexisting definitions) |
| SP-4 disagreement preserved | Demonstrated (typed Contradictions, LS-1/3/4) |
| SP-5 historical understanding preserved | Partial: lineage/state plane yes; content plane withheld; post-retirement discovery fail-closed (G-3) |
| SP-6 explain why a conclusion exists | Demonstrated (`explain`/`trace` legends) |
| SP-7 discovery varies by perspective and lens | **Not met** — G-1, evidenced by identical digests |
| SP-8 engrams = accumulated understanding | Partial — records exist; production machinery absent (G-2) |
| SP-9 authority/visibility influence discovery | Partial — classification-driven only (G-8); NO-AUTHORITY and VISIBILITY-DENIED outcomes demonstrated |
| SP-10 system remains explainable | Demonstrated (deterministic legends, content-free denials) |

## 7. Reconciliation Requirement (Commission §9) — Estate-Level Summary

Where the implementation is incomplete, missing, drifted or wrong relative to originating discussions,
ADRs and the feasibility report, the difference is recorded above and in F:14:4 deliverables d1–d4
(ADR Claim Matrix — 152 claims; Shared Understanding Matrix — 47 concepts; Platform Decision Matrix;
Implementation Architecture Matrix). This corpus adds scenario-level behavioural evidence for the
concepts most material to Lattice's differentiation; it does not reopen any F:14:4 determination.

## 8. Evidence Index

- Mode B transcript: `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.log` (97 commands; 3 intended honest non-zero exits)
- Mode B driver: `ECOS-F-14-DS-scenarios.sh` (same directory)
- Mode A suite: `lattice/tests/scenarios_test.go`; log `ECOS-F-14-DS-modeA-tests.log`
- Corroborating gates: `ECOS-F-14-DS-corroborating-gates.log` (vet/build/gofmt/full-suite green)
- Understanding evidence: `ECOS-F-14-DS-understanding-evidence/evidence-package.yaml`
