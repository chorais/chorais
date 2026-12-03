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
# ECOS-F-14-DS — D10: Aha-Moment User Walkthroughs

Commission: AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01
Deliverable: F14-DS-D10 Aha-Moment User Walkthroughs
Companion artefacts: D1 scenario corpus (§5 aha statuses), D3 operator runbooks (R-1..R-7), D5 CLI demonstration scripts, D6 automated validation suite, execution record.

Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

---

## 1. Purpose

The commission's design intent is that each canonical scenario produces a distinct
"aha moment" — the behavioural demonstration that separates Lattice from traditional
databases, document repositories, knowledge bases, search systems and single-source-of-truth
architectures (Commission §1).

This deliverable presents each aha moment as a **user walkthrough**: what a human operator
sees and does, in which mode (A: automated test, B: CLI script, C: human walkthrough),
with an explicit status that mirrors the D1 §5 aha-moment statuses. Where an aha moment
is **not yet demonstrable**, the honest outcome and its gap register entry (D1 §4, G-1..G-10)
are stated in operator-facing terms — no walkthrough is written as if the behaviour existed.

## 2. Aha-Moment Register (mirrors D1 §3/§5)

| # | Scenario | Aha moment (commission §4/§5 wording) | Status | Basis |
|---|---|---|---|---|
| W-1 | LS-1 Delayed Project | Lattice preserves disagreement without destroying information | **DEMONSTRATED** (preservation aha); perspective-influence aha NOT YET DEMONSTRABLE (G-1) | Both contradictory assertions remain ACTIVE and discoverable; typed `Contradictions`; ordering digest `9d8dd600…` identical before/after perspectives |
| W-2 | LS-2 Corporate Reorganisation | Lattice remembers what was true | **DEMONSTRATED at the lineage/state plane**; content plane withheld (G-3) | SUPERSEDED successor with predecessor retained; ACTIVE/RETIRED/TOMBSTONE enumerate rows; post-retirement discovery fails closed |
| W-3 | LS-3 Product Strategy Conflict | Truth is not overwritten | **DEMONSTRATED** | Three mutually contradictory objectives all remain ACTIVE and queryable; pairwise typed Contradictions |
| W-4 | LS-4 Family Memory | Understanding can improve without deleting alternatives | **DEMONSTRATED** (coexistence aha); evidence-weighting aha NOT YET DEMONSTRABLE (G-5) | 1998 (CC 0.55) and 2001 (CC 0.80) memories coexist with per-person confidence profiles; no confidence-selective retrieval operator exists |
| W-5 | LS-5 Knowledge Evolution | Lattice explains why we changed our minds | **DEMONSTRATED for assertions**; evolution beyond assertions typed-refused (G-6) | Three-version successor chain with rising confidence; `explain` legend; `perspective update` → UPS-9 refusal |
| W-6 | LS-6 Chorais Understanding Formation | Understanding becomes a first-class object | **PARTIAL** | Engrams are first-class addressable records, but production is operator craft (G-2), content withheld (G-7), no Signal class (G-4) |
| W-7 | LS-7 The Meaning of "Customer" | Lattice understands that definitions themselves are contextual | **DEMONSTRATED at the storage/query plane**; perspective-scoped and confidence-selective retrieval NOT YET OPERABLE (G-1, G-5) | Four role definitions coexist and are independently discoverable; digests invariant across perspectives |

**Honesty rule applied throughout:** an aha moment is DEMONSTRATED only where
executable evidence shows the *intended* behaviour; PARTIAL or NOT YET DEMONSTRABLE
is stated wherever the demonstration shows the substrate but not the behaviour.
This mirrors D1 §5 and the Mode A assertions, which encode the gaps as test expectations.

## 3. Walkthroughs

Each walkthrough references its D3 runbook (R-1..R-7) for the full command sequence,
its D5 demonstration script section for Mode B, and its D6 suite entry (`TestLS1`..`TestLS7`)
for Mode A. Mode C is the runbook itself performed by a human against a fresh estate.

### W-1 — Delayed Project (R-1)

**Aha text for the operator:**
> You are looking at two teams that blame each other for the delay. In a database,
> one of these rows would have overwritten the other. In Lattice, both assertions are
> still ACTIVE, each one *names the other* as a contradiction, and both are discoverable.
> Nothing was destroyed to make room for agreement.

**What the operator sees (Mode B):** two `registry create` commands with typed
`Contradictions` cross-references; `registry enumerate` showing both ACTIVE; a DM-1
discovery chain (`lattice query` → `discover`) returning both candidates; the digest of
the discovery ordering printed twice — identical before and after the perspectives were
created. That second line is the honest boundary: **discovery does not yet vary by
perspective** (G-1). The engram over perspective+knowledge is created and verifies ACTIVE.

**Modes:** A `TestLS1DelayedProject` PASS (asserts both coexistence *and* the digest
invariance). B transcript section LS-1. C runbook R-1.

**Status: DEMONSTRATED (preservation aha).** The companion aha — that the *risk lens
changes what discovery returns* — is NOT YET DEMONSTRABLE and is recorded as G-1.

### W-2 — Corporate Reorganisation (R-2)

**Aha text for the operator:**
> The company reorganised. The old design is not deleted — it is superseded. You can
> enumerate the registry and see the whole story: the ACTIVE successor, the RETIRED
> predecessor, the TOMBSTONE of the retired policy. The lineage is the memory.

**What the operator sees (Mode B):** `registry update` producing a SUPERSEDED tip;
predecessor history retained and addressable; `registry enumerate` showing the three
states; `lookup` listing active tips only. Then the honest boundary: asking discovery
to resolve through the retired chain **fails closed** with `estate inconsistency;
fail closed` rather than returning stale content, and retired `show` withholds content (G-3).
Lattice remembers *what was true and when it stopped being the tip* at the lineage/state
plane; the *content* of retired history is not retrievable through the CLI today.

**Modes:** A `TestLS2CorporateReorganisation` PASS (asserts the fail-closed chain error).
B transcript section LS-2 (including the intended-failure NOTE banner). C runbook R-2.

**Status: DEMONSTRATED at the lineage/state plane; content plane withheld (G-3).**

### W-3 — Product Strategy Conflict (R-3)

**Aha text for the operator:**
> Product wants speed, engineering wants stability, security wants hardening. Three
> objectives, pairwise contradictions. Query the estate: all three are still there.
> The conflict is *data*, not a bug to be resolved by last-write-wins.

**What the operator sees (Mode B):** three assertions created with pairwise typed
`Contradictions`; three perspectives; a DM-1 discovery returning all three; the invariance
digest pair (`e929d81a…` identical) disclosing that the perspectives do not yet reorder
it (G-1). `registry validate` confirms all three remain ACTIVE.

**Modes:** A `TestLS3ProductStrategyConflict` PASS. B transcript section LS-3. C runbook R-3.

**Status: DEMONSTRATED.**

### W-4 — Family Memory (R-4)

**Aha text for the operator:**
> One memory from 1998, one from 2001, and they disagree. Both carry confidence: 0.55
> and 0.80. Neither is deleted. The estate holds the *disagreement itself* as structure —
> and the newer memory does not erase the older one, it simply carries more confidence.

**What the operator sees (Mode B):** two assertions with Canonical Confidence and
per-person Perspective Confidence Profiles; `registry show` confirming the stored
confidence values (asserted in Mode A); both discoverable. The honest boundary: asking
for "the highest-confidence version" has no operator — discovery is confidence-invariant (G-5).

**Modes:** A `TestLS4FamilyMemory` PASS (asserts stored confidence). B transcript
section LS-4. C runbook R-4.

**Status: DEMONSTRATED (coexistence aha); evidence-weighting aha NOT YET DEMONSTRABLE (G-5).**

### W-5 — Knowledge Evolution (R-5)

**Aha text for the operator:**
> The hypothesis was refined twice. Ask the chain: V1 is superseded by V2, V2 by V3,
> each with rising confidence. Run `lattice explain` and the system walks you through
> *why the current answer is the current answer*. Changing your mind left a trace.

**What the operator sees (Mode B):** `registry update` twice, producing the successor
chain (`ls5-hypothesis` → `-2` → `-2-2`, derive-from-tip naming disclosed as G-10);
tip authority in lookup; confidence rising 0.60 → 0.72 → 0.84 across the chain. The honest
boundary: attempting `perspective update` returns the typed UPS-9 refusal — evolution is
realised for the assertion class only (G-6).

**Modes:** A `TestLS5KnowledgeEvolution` PASS (asserts the UPS-9 refusal). B transcript
section LS-5. C runbook R-5.

**Status: DEMONSTRATED for assertions; beyond-assertion evolution typed-refused (G-6).**

### W-6 — Chorais Understanding Formation (R-6)

**Aha text for the operator:**
> A signal arrives. It becomes an assertion. Assertions gain a perspective. Perspectives
> are viewed through a lens. Understanding is formed. Understanding crystallises into an
> engram — a first-class object with its own address, that you can resolve and verify.

**What the operator sees (Mode B):** the intended signal step is refused — `IR-1: class
"SIGNAL" is not a declared register class` — and the signal enters as an operator-captured
assertion (G-4, NOTE-bannered). The remainder of the chain executes: assertions, perspective,
lens, the understanding demonstrator (`UNDERSTANDING: PASS`, evidence package preserved),
and engram creation with a resolvable, verifiable address. The honest boundary: the engram's
production is operator craft over a placeholder understanding-event reference (G-2), and its
content is withheld on every CLI surface (G-7).

**Modes:** A `TestLS6UnderstandingFormation` PASS (asserts the IR-1 refusal). B transcript
section LS-6 (including the IR-1 NOTE banner). C runbook R-6.

**Status: PARTIAL** — the chain exists as records; production machinery (G-2), content
visibility (G-7) and the Signal class (G-4) are recorded gaps.

### W-7 — The Meaning of "Customer" (R-7)

**Aha text for the operator:**
> Ask "who are our customers?" and Finance, Sales, Support and Legal each have a different
> definition — and all four live side by side, each tagged with how confident the *other*
> functions are in it. The question has four true answers, and the estate knows it.

**What the operator sees (Mode B):** four definition assertions (Finance/Sales/Support/Legal),
each with cross-role Perspective Confidence Profiles (e.g. the finance definition carries
`legal: 0.40`); four perspectives; a DM-1 discovery returning all four; the digest invariance
pair (`4c12e5f7…` identical) disclosing that perspective-scoped retrieval ("using the Sales
perspective") and confidence-selective retrieval ("highest confidence perspective") have no
operator today (G-1, G-5).

**Modes:** A `TestLS7MeaningOfCustomer` PASS. B transcript section LS-7. C runbook R-7.

**Status: DEMONSTRATED at the storage/query plane; perspective-scoped and
confidence-selective retrieval NOT YET OPERABLE (G-1, G-5).**

## 4. Mode Equivalence Statement

Per Commission §8, every walkthrough is executable in the three modes:

| Mode | Surface | Evidence |
|---|---|---|
| A — Automated testing | `lattice/tests/scenarios_test.go`, `TestLS1..TestLS7` | 7/7 PASS (`ECOS-F-14-DS-modeA-tests.log`); each test asserts working behaviour **and** the honest gap |
| B — CLI scripting | `ECOS-F-14-DS-scenarios.sh` → `.log` | 97 commands, 94 exit-0, 3 intended honest failures, each NOTE-bannered |
| C — Human walkthrough | D3 runbooks R-1..R-7 | Fresh estate per scenario; commands and expected outcomes documented operator-first |

The three modes demonstrate equivalent behaviour: Mode A asserts the same digests,
refusals (IR-1, UPS-9, fail-closed estate inconsistency) and confidence values that
Mode B transcripts capture and Mode C runbooks instruct.

## 5. Routing Note

The aha moments that are NOT YET DEMONSTRABLE (W-1 perspective influence, W-2 content
plane, W-4 evidence weighting, W-6 production machinery) reduce to the gap register
G-1, G-2, G-3, G-5 and G-7. These are routed — not fixed — consistent with the commission's
reconciliation requirement (§9) and the F:14:4 findings WTW-1/WTW-3/WTW-4 already before
the Authority. No implementation change is authorised within this work unit.

*End of F14-DS-D10.*
# F14-DS-D2 — Test Matrix

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## 1. Mode Coverage Matrix

Every scenario is executable in Mode A (automated testing), Mode B (CLI scripting) and Mode C (human
walkthrough). All three modes execute the same behavioural sequence (Commission §8).

| Scenario | Mode A (automated) | Mode B (CLI transcript) | Mode C (human walkthrough) |
|---|---|---|---|
| LS-1 Delayed Project | `TestLS1DelayedProject` PASS | 19 commands, `ECOS-F-14-DS-scenarios.log` | D3 runbook R-1; D10 walkthrough W-1 |
| LS-2 Corporate Reorganisation | `TestLS2CorporateReorganisation` PASS | 15 commands | R-2; W-2 |
| LS-3 Product Strategy Conflict | `TestLS3ProductStrategyConflict` PASS | 11 commands | R-3; W-3 |
| LS-4 Family Memory | `TestLS4FamilyMemory` PASS | 9 commands | R-4; W-4 |
| LS-5 Knowledge Evolution | `TestLS5KnowledgeEvolution` PASS | 10 commands | R-5; W-5 |
| LS-6 Understanding Formation | `TestLS6UnderstandingFormation` PASS | 14 commands (incl. understanding demonstrator) | R-6; W-6 |
| LS-7 Meaning of Customer | `TestLS7MeaningOfCustomer` PASS | 19 commands | R-7; W-7 |

Totals: Mode B = 97 commands; 94 exit 0; 3 intended honest non-zero exits (LS-2 post-retirement
discovery fail-closed; LS-5 UPS-9 refusal; LS-6 IR-1 Signal refusal). Mode A = 7/7 PASS.

## 2. Scenario Validation Matrix (Commission §6)

Legend: ● demonstrated · ◐ partial (gap recorded, per Commission §9) · — not exercised in that scenario.

| Scenario | Signals | Assertions | Perspectives | Lenses | Discovery Queries | Understanding | Engrams | Explanation Chain | CLI Demo | Automated Test |
|---|---|---|---|---|---|---|---|---|---|---|
| LS-1 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-2 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● / ◐ G-3 post-retire | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-3 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-4 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-5 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | — | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-6 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-7 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |

## 3. Behavioural Assertions Asserted in Mode A

| Scenario | Working behaviour asserted | Honest-gap asserted |
|---|---|---|
| LS-1 | Both contradictory assertions ACTIVE; 2 discovery results; engram ACTIVE/verifiable | Ordering digest invariant across perspectives (G-1) |
| LS-2 | UPS-2 successor ACTIVE; tombstone exists; retired status RETIRED | Post-retirement chain refuses with "estate inconsistency" (G-3) |
| LS-3 | Three cross-contradicted assertions ACTIVE; 3 discovery results | Digest invariant (G-1) |
| LS-4 | Two memories coexist; Canonical Confidence + PCP recorded in stored documents | Confidence does not select retrieval ordering (G-5) |
| LS-5 | Three-version chain with retained predecessors | Perspective update refused with UPS-9 (G-6) |
| LS-6 | Signal-capture assertions ACTIVE; discovery resolves; engram ACTIVE/verifiable | No Signal class; engram production is operator craft (G-2/G-4) |
| LS-7 | Four definitions ACTIVE; 4 discovery results before and after perspectives | Digest invariant (G-1) |

## 4. Gate Results

- `go test ./tests/ -run TestLS -v` → 7/7 PASS (`ECOS-F-14-DS-modeA-tests.log`)
- `go test ./...` → 36 packages ok, 0 failures (`ECOS-F-14-DS-corroborating-gates.log`)
- `go vet ./...`, `go build ./...` → clean; `gofmt -l .` → only the two pre-existing drift files
  (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`), untouched per
  disclosure discipline.
- No production code changed; no commits made (no preservation grant for this unit).
# F14-DS-D3 — Operator Runbooks

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

Human walkthroughs (Mode C) for LS-1..LS-7. Each runbook is executable by an operator with **no
implementation knowledge**. Prerequisites for all runbooks:

1. A `lattice` binary (`go build -o lattice ./cmd/lattice` at the lattice repository root, or a
   supplied release binary).
2. One fresh working directory per scenario (estates are created on first use; a used estate refuses
   re-admission of the same identities — this is correct behaviour).
3. The command convention used throughout: lifecycle commands take `-config <estate>/.lattice/config.yaml`
   after the positional arguments; registry/topology/address commands take
   `-provider filesystem -location <estate>` after the operation.

The authoritative command sequences are the Mode B transcript
(`lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.log`);
each runbook below names the transcript section it mirrors. Full documents for every record created are
listed in the transcript — an operator can diff their own session against it.

---

## R-1 — Delayed Project (LS-1)

**You will feel:** two teams blame each other for a delay; Lattice keeps both stories, labels the
contradiction, and neither overwrites the other.

1. Create the engineering cause and the sales cause as two registry records. Each declares the other in
   its `Contradictions` field, and each carries its own confidence profile (`engineering`, `sales`).
   Copy the two `registry create` commands from transcript §LS-1.
2. Run `lattice lookup ls1- ...` — both causes are listed.
3. Run `lattice discover -id ls1-discovery-baseline ...` — note the ORDERING DIGEST line.
4. Create two perspectives and a risk lens (`perspective create` ×2, `lens create`). Ask for one with
   `perspective show` — Lattice answers honestly: located, ACTIVE, **content withheld** (fail-closed
   plane). This is expected behaviour, not an error.
5. Run `lattice discover -id ls1-discovery-with-perspectives ...` — the ORDERING DIGEST is identical to
   step 3. **This is the recorded honest gap:** discovery does not yet vary by perspective.
6. Form an engram (`engram create -perspective … -knowledge …`), then `verify` and `trace` it.
7. Ask each cause separately (`lattice query assertion://ls1-eng-cause`, `…ls1-sales-cause`) — both
   deliver, both coexist.
8. Close with `lattice explain assertion://ls1-eng-cause` — the six-step resolution legend.

## R-2 — Corporate Reorganisation (LS-2)

**You will feel:** the organisation changed its mind; Lattice keeps the old truth as history without
letting it masquerade as current truth.

1. Create `ls2-org-design` (centralised reporting). Discover; note the digest.
2. `assertion update ls2-org-design -statement "…federated reporting lines…"` — Lattice supersedes, never
   overwrites: the successor chain tip changes, predecessors are retained (UPS-2).
3. `assertion show` the design — you get the current statement. `trace` it — you see the chain.
4. Create `ls2-policy-escalation`, then `assertion retire` it. Enumerate: ACTIVE / RETIRED / TOMBSTONE
   rows appear.
5. `lattice lookup ls2-` again — the retired policy no longer lists (active tips only), with the honest
   note that retired chains are located by resolution, not listed.
6. `assertion show` the retired policy — located, RETIRED, **content withheld**. Recorded gap.
7. Run `lattice discover -id ls2-discovery-post-retirement` — this **fails closed** ("estate
   inconsistency"): a retired candidate is designated but cannot deliver content. Recorded gap: do not
   run discovery after retiring in the same estate; this is disclosed behaviour, not an operator error.

## R-3 — Product Strategy Conflict (LS-3)

1. Create the three conflicting objective assertions (product/engineering/security), cross-contradicted
   via typed `Contradictions`.
2. Discover (baseline digest); create three perspectives + one strategy lens; discover again — digests
   equal (recorded gap G-1).
3. Query each objective address — all three deliver; truth was not overwritten.

## R-4 — Family Memory (LS-4)

1. Create the two competing memories (1998, Experiential, confidence 0.55; 2001, Declared, 0.80), each
   with per-person confidence profiles and cross-referencing contradictions.
2. `lattice lookup ls4-` — both listed. `assertion show` each — both deliver with their confidence and
   profiles visible in the document.
3. Create grandad's and aunty's perspectives (with confidence).
4. Discover — both memories remain discoverable; ordering is confidence-invariant (recorded gap G-5:
   there is no "highest-confidence retrieval" operator yet).

## R-5 — Knowledge Evolution (LS-5)

1. Create `ls5-hypothesis` V1; `assertion update` twice to V3 — watch confidence rise with the evidence.
2. `assertion show` — the tip; `trace` — the chain; `explain` — why resolution delivered this content.
3. Create an incident-review perspective, then attempt `perspective update` — Lattice refuses with
   UPS-9 (perspectives are immutable at Register Revision 14). Recorded gap G-6.
4. Form `ls5-engram-outage` over the evolved chain; `inspect` it — located but content withheld (G-7).

## R-6 — Chorais Understanding Formation (LS-6)

1. Try `lattice lookup -class SIGNAL` — refused: no Signal class exists (IR-1). Signals enter as
   operator-captured assertions; capture the two support signals as assertions.
2. Run a Chorais-shaped discovery request (`discover -id ls6-chorais-request`).
3. Create the correlating perspective and support-health lens.
4. Run the understanding realisation demonstrator:
   `go run ./cmd/understanding -root <fresh-dir> -evidence-out <fresh-dir>` → UNDERSTANDING: PASS.
   This is the in-tree demonstrator; production understanding machinery is a recorded gap (G-2).
5. Form the engram; `trace`, `verify`, `inspect` it — the inspect outcome is the honest negative
   VISIBILITY-DENIED.
6. `lattice capabilities` — the operator-visible capability inventory.

## R-7 — The Meaning of "Customer" (LS-7)

1. Create the four definitions (Finance/Sales/Support/Legal) with per-role confidence profiles.
2. Discover baseline; `lattice lookup ls7-` — all four listed.
3. Create the four role perspectives; discover again — digest unchanged (G-1), all four definitions
   still discoverable.
4. Query each definition — four different answers coexist. Lattice understands that definitions are
   contextual; it cannot yet retrieve "the highest-confidence definition" (G-5).
5. Form and verify the finance engram; `explain` the finance definition.

---

**Honest-failure convention for operators:** whenever a step in these runbooks produces a typed refusal
(IR-1, UPS-9, B-7 VISIBILITY-DENIED, content-free discovery denial, or the LS-2 fail-closed chain), the
refusal is the system telling the truth. The full classification is visible in `lattice explain`'s
legend and in the corroborating gates log. No step requires reading source code.
# F14-DS-D4 — Documentation Examples

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

Reusable documentation examples drawn from the canonical corpus (LS-1..LS-7). Every example below is
verbatim from the executed Mode B transcript — these are not invented snippets.

## 1. Storing competing understanding (LS-1/LS-3/LS-4)

```yaml
# Admitted through: lattice registry create -provider filesystem -location <estate> -payload '<doc>'
revision: 14
type: FA-ASSERTION
object:
  Id: ls1-eng-cause
  Statement: The delivery delay was caused by an under-specified integration contract between the registry and addressing subsystems.
  Fact Status: Supposed
  Canonical Confidence: "0.72"
  Perspective Confidence Profiles:
    engineering: "0.85"
  Evidence:
    - target_class: FA-ASSERTION
      identifier: ls1-eng-cause-evidence-000
  Provenance: Inferred
  Authority: { authority_ref: ECOS-F, regime: organisational }
  Behaviour: { profile: default }
  Perspective Interpretations: []
  Derived From: []
  Supersedes: []
  Contradictions:
    - target_class: FA-ASSERTION
      identifier: ls1-sales-cause   # typed contradiction — ADR-0118 D-6
  Metadata: {}
  Visibility Classification: Standard
```

The counterpart sales assertion declares `ls1-eng-cause` back. Both are admitted; neither overwrites the
other (SP-1/SP-4).

## 2. Evolving understanding without destroying history (LS-2/LS-5)

```console
$ lattice assertion create ls5-hypothesis -statement "Root-cause hypothesis V1: registry cache misconfiguration." -confidence 0.60
ASSERTION: CREATED FA-ASSERTION/ls5-hypothesis address assertion://ls5-hypothesis
$ lattice assertion update ls5-hypothesis -statement "Root-cause hypothesis V2: admission-policy rollback replaying stale records." -confidence 0.72
ASSERTION: SUPERSEDED FA-ASSERTION/ls5-hypothesis-2 (successor of the chain tip; predecessor history retained, UPS-2)
```

Retirement keeps history honest:

```console
$ lattice assertion retire ls2-policy-escalation
ASSERTION: RETIRED ls2-policy-escalation (tombstone FA-ASSERTION/ls2-policy-escalation-tomb; retirement binds the chain identity, DEL-4; terminal, DEL-3)
$ lattice registry enumerate ... -class FA-ASSERTION
ACTIVE    FA-ASSERTION/ls2-org-design-2
RETIRED   FA-ASSERTION/ls2-policy-escalation (by FA-ASSERTION/ls2-policy-escalation-tomb)
TOMBSTONE FA-ASSERTION/ls2-policy-escalation-tomb (for FA-ASSERTION/ls2-policy-escalation)
```

Documented limitation (operator-facing): a retired record's content is withheld through the CLI plane,
and discovery executed after a retirement in the same estate fails closed. Run discovery before any
retirement step in a scenario sequence.

## 3. Discovery with a deterministic ordering digest (all scenarios)

```console
$ lattice discover -id ls7-discovery-baseline
DISCOVERY CHAIN — request ls7-discovery-baseline
  scope: FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP
  STAGE GOVERNANCE-FILTER — in 5, out 5 — …
  STAGE COLLECTION-FILTER — … (DM-8 accelerator)
  STAGE DISCOVERY — … (real B-8 executor; discovery record persisted)
  STAGE RANKED-CANDIDATES — … (Result References + ordering digest)
  STAGE DESIGNATION-HANDOFF — assertion://… rendered from candidate provenance
  STAGE REFERENCE-RESOLUTION — resolved through (authority, lookup, revalidation, B-7)
  NARROWING: enumerated 5 > governed 5 > collected 5 > discovered 5 > designated 5 > resolved 5 (monotonic true)
  ORDERING DIGEST: 4c12e5f7908888bf07eff578de056bc5b21830c6eeeb67fb49592160e4d1047b
DISCOVER: DONE (DM-1 chain executed and its discovery record persisted)
```

The ordering digest is the stability contract for cross-run and cross-provider equivalence. Documented
limitation: the digest does not change when perspectives are created — discovery is perspective-invariant
at Register Revision 14 (recorded gap G-1).

## 4. Honest refusals (explanation-first documentation)

```console
$ lattice lookup -class SIGNAL
LOOKUP: FAIL: addressing: UNRESOLVED (IR-1): class "SIGNAL" is not a declared register class
$ lattice perspective update ls5-persp-incident -purpose "Attempted evolution."
PERSPECTIVE: FAIL (update): operator: class FA-PERSPECTIVE does not declare a Supersedes binding (UPS-9)
$ lattice inspect engram://ls6-engram-support-health
INSPECT: OUTCOME VISIBILITY-DENIED (honest negative; content withheld, nothing synthesised)
$ lattice discover -class FA-PERSPECTIVE
    DISCOVERY DENIAL (content-free): request scope contains classes outside the ratified discovery scope set
```

## 5. Confidence layering as recorded data (LS-4/LS-7)

```yaml
Canonical Confidence: "0.80"
Perspective Confidence Profiles:
  aunty: "0.85"
  grandad: "0.30"
```

Confidence is a recorded, verified document field (ADR-0115 F1-D5 posture; confidence never alters Fact
Status). Documented limitation: no retrieval operator selects by confidence (recorded gap G-5).

## 6. Understanding formation demonstration (LS-6)

```console
$ go run ./cmd/understanding -root /tmp/ws14ds/understanding-ls6 -evidence-out /tmp/ws14ds/understanding-ls6-evidence
INSPECT:  ecos/understanding/ecos-demonstration@1.0.0 carried digest e38956dac9b81ce1…
UNDERSTANDING: PASS
$ lattice engram create ls6-engram-support-health -perspective ls6-persp-support -knowledge ls6-signal-support-volume -confidence 0.77
ENGRAM: CREATED FA-ENGRAM/ls6-engram-support-health address engram://ls6-engram-support-health
```

Documented limitation: engram production is operator craft over the understanding-event placeholder; the
understanding demonstrator is an echo demonstrator (recorded gap G-2).
# F14-DS-D5 — CLI Demonstration Scripts

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## Deliverable form

The Mode B demonstration corpus is the executable driver script:

- **Script:** `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.sh`
- **Transcript:** `…/ECOS-F-14-DS-scenarios.log` (97 commands; every command logged with `[exit N]`)

## Script properties

1. **One fresh estate per scenario** (`/tmp/ws14ds/ls1` … `/tmp/ws14ds/ls7`), each with its own
   `.lattice/config.yaml` declaring `provider: filesystem`. Fresh estates are required: admission
   refuses duplicate identities (ET-1, fail-closed), so the corpus is re-runnable end-to-end by design.
2. **Every command logged with exit status.** 94 commands exit 0; the 3 non-zero exits are the intended
   honest refusals (LS-2 post-retirement discovery fail-closed; LS-5 UPS-9; LS-6 IR-1), each preceded in
   the log by a `--- NOTE: … ---` banner declaring the expected outcome before it happens.
3. **No production behaviour invoked beyond the certified CLI surface.** The single non-lattice command
   is the understanding realisation demonstrator (`go run ./cmd/understanding …`), which persists through
   the certified admission pipeline only.
4. **Gaps demonstrated, never masked.** SP-7 digest invariance, SP-5 content withholding, UPS-9 and IR-1
   refusals are executed deliberately with explanatory notes.

## Re-running the corpus

```console
$ cd <lattice repo>
$ go build -o /tmp/ws14ds/lattice ./cmd/lattice
$ sh tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-scenarios.sh
```

The driver rewrites its transcript deterministically except for timestamp-derived discovery request
identities (the CLI defaults those when `-id` is not supplied; all corpus discoveries supply explicit
`-id` values, so the digest evidence is stable).

## Per-scenario command inventory (Mode B)

| Scenario | Commands | Key evidence lines in transcript |
|---|---|---|
| LS-1 | 19 | digests `9d8dd600…` ×2 (invariant); FA-PERSPECTIVE content-free denial; engram verify PASS |
| LS-2 | 15 | SUPERSEDED successor; RETIRED/TOMBSTONE enumerate rows; lookup 4→3; fail-closed chain error |
| LS-3 | 11 | digests `e929d81a…` ×2; three cross-contradicted assertions deliver |
| LS-4 | 9 | Canonical Confidence 0.55/0.80 in documents; two coexisting memories |
| LS-5 | 10 | V1→V2→V3 chain (`-2`, `-2-2`); UPS-9 refusal; engram inspect VISIBILITY-DENIED |
| LS-6 | 14 | IR-1 Signal refusal; UNDERSTANDING: PASS; engram verify PASS; capabilities census |
| LS-7 | 19 | four definitions discovered before/after perspectives (digest `4c12e5f7…` ×2) |

Total: 97 commands.
# F14-DS-D6 — Automated Validation Suite

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## Deliverable form

- **Suite:** `lattice/tests/scenarios_test.go` (package `tests`) — seven scenario tests,
  `TestLS1DelayedProject` … `TestLS7MeaningOfCustomer`.
- **Evidence log:** `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-modeA-tests.log`
- **Corroborating gates:** `…/ECOS-F-14-DS-corroborating-gates.log`

## Suite architecture

The suite drives the **real certified machinery in-process**, matching the Mode B CLI behaviour:

- Estate/session: `operator.Open` over `t.TempDir()` filesystem roots — one fresh estate per test,
  mirroring the per-scenario estates of the Mode B driver.
- Discovery: `addressing.RunChain` — the same DM-1 chain execution the CLI discover operator drives,
  including designation handoff, reference resolution and monotonic-narrowing checks.
- Lifecycle: `operator.Session` Create/Update/Retire/Status/Verify and `CreateDocument` for
  full-fidelity assertions (typed Contradictions, Perspective Confidence Profiles, confidence,
  provenance) — the same envelope shape the Mode B `registry create` transcripts admit.
- Lookup: `Session.Resolver` address enumeration for registration/discoverability assertions.

## Assertion philosophy (Commission §10 — optimise for truth)

Each test asserts the working behaviour **and** the honest gap, so a future implementation that changes
either side fails loudly and the corpus forces a deliberate corpus update rather than silent drift:

| Test | Working-behaviour assertions | Honest-gap assertions |
|---|---|---|
| TestLS1DelayedProject | 2 ACTIVE contradictory assertions; 2 resolved discovery results; engram ACTIVE + verified | Ordering digest identical before/after perspectives (G-1) |
| TestLS2CorporateReorganisation | UPS-2 successor ACTIVE; tombstone exists; retired status RETIRED; pre-retirement chain resolves | Post-retirement RunChain error contains "estate inconsistency" (G-3) |
| TestLS3ProductStrategyConflict | 3 cross-contradicted assertions ACTIVE; 3 resolved results | Digest invariant (G-1) |
| TestLS4FamilyMemory | 2 coexisting memories; Canonical Confidence + PCP strings present in stored documents | (G-5 documented: no confidence-selective retrieval operator exists to assert against) |
| TestLS5KnowledgeEvolution | 3-version chain, predecessor records retained, tip ACTIVE | Perspective update error contains "UPS-9" (G-6) |
| TestLS6UnderstandingFormation | 2 signal-capturing assertions ACTIVE; chain resolves; engram ACTIVE + verified | (G-2/G-4 documented: no Signal class; engram production is operator craft) |
| TestLS7MeaningOfCustomer | 4 definitions ACTIVE; 4 resolved results before and after perspectives | Digest invariant across perspectives (G-1) |

## Gate results

```text
$ go test ./tests/ -run TestLS -v
--- PASS: TestLS1DelayedProject        (0.07s)
--- PASS: TestLS2CorporateReorganisation (0.05s)
--- PASS: TestLS3ProductStrategyConflict (0.05s)
--- PASS: TestLS4FamilyMemory           (0.03s)
--- PASS: TestLS5KnowledgeEvolution     (0.02s)
--- PASS: TestLS6UnderstandingFormation (0.03s)
--- PASS: TestLS7MeaningOfCustomer      (0.06s)
ok  github.com/chorais/lattice/tests
```

Full repository suite: `go test ./...` → 36 packages ok, 0 failures. `go vet ./...` and `go build ./...`
clean. `gofmt -l .` reports only the two pre-existing drift files, untouched. The suite adds
`tests/scenarios_test.go` only — no production behaviour added or changed.
# F14-DS-D7 — Understanding Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack consolidates everything the canonical corpus demonstrates about **understanding** — its
formation, storage, addressability, and its limits at Register Revision 14.

## 1. What understanding formation looks like today (LS-6)

The commissioned chain Signal → Assertion → Perspective → Lens → Understanding → Engram executes as
follows on the realised estate:

```text
Signal                 — no record class (IR-1 refusal); enters as operator-captured assertions
Assertion              — full lifecycle: create / show / query / update / retire / verify / export / import
Perspective            — created as record (address perspective://…); content withheld (B-7)
Lens                   — created as record (address lens://…); content withheld (B-7)
Understanding          — in-tree realisation is the echo demonstrator: UNDERSTANDING: PASS
Engram                 — created as record (address engram://…); verified ACTIVE; content withheld
```

Executable evidence (LS-6 transcript section of `ECOS-F-14-DS-scenarios.log`):
`lattice lookup -class SIGNAL` → IR-1 refusal; two signal-capturing assertions created; DM-1 request
`ls6-chorais-request` resolves; `perspective create ls6-persp-support`; `lens create
ls6-lens-support-health`; `go run ./cmd/understanding` → `UNDERSTANDING: PASS`; `engram create
ls6-engram-support-health`; `trace`/`verify` PASS; `inspect` → honest VISIBILITY-DENIED.

## 2. Understanding demonstrator evidence

The demonstrator ran over a fresh root and wrote its reproducible behavioural evidence package:

- Evidence package preserved at:
  `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-understanding-evidence/evidence-package.yaml`
- Demonstrator posture (from `cmd/understanding`): full Understanding Artefact lifecycle on live
  artefacts — create, persist/admit, inspect, resolve, trust-consume, replay, use — through the
  certified admission pipeline only.

## 3. Recorded gaps (Commission §9 — truth-optimised)

| Gap | Programme intent | Current reality | Where recorded |
|---|---|---|---|
| G-2 Understanding→engram production | Understanding machinery composes engrams | Engram creation is operator craft; the understanding-event reference is the placeholder `fa-understanding-event-000` (`internal/operator/craft.go`); no re-evaluation loop (`re_evaluation_executed: false`, `internal/evolution/doc.go`) | D1 §4; F:14:4 d2 matrix |
| G-4 Signal record class | Signals are first-class objects | No SIGNAL class at Register Revision 14; IR-1 typed refusal | D1 §4; F:14:4 d1 matrix |
| G-7 Content plane of understanding objects | Operator-inspectable perspectives/lenses/engrams | Stored, addressed, verified — content withheld on all CLI surfaces (B-7 fail-closed plane) | D1 §4 |
| Re-evaluation / maturity machinery | FF-family maturity on stimuli | FF-* classes declared, machinery dormant | F:14:4 d2 matrix (carried forward) |

## 4. What IS demonstrated (do not undersell)

- The full chain exists as **addressable, registry-governed records**: every object in the LS-6 chain is
  created, admitted through governed registries, assigned a canonical address, resolvable end-to-end and
  machine-verifiable.
- Understanding evolution is demonstrated at the assertion plane with full lineage (LS-5: V1→V2→V3 with
  retained predecessors and rising confidence).
- The understanding demonstrator passes reproducibly over the certified substrate (admission-only
  persistence; replay never mints).
- Every honest refusal is typed, content-free, and explained through `lattice explain`'s legend.

**Aha-moment status (SP-8):** "Understanding becomes a first-class object" is **partially** true —
first-class as records, not yet as machine-produced understanding.
# F14-DS-D8 — Knowledge Evolution Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack consolidates what the corpus demonstrates about **knowledge evolution**: version succession,
retained history, temporal truth, and retirement.

## 1. Succession without destruction (LS-2, LS-5)

```text
LS-2  ls2-org-design  v1 (centralised reporting)
        └─ SUPERSEDED → ls2-org-design-2 (federated reporting)      [UPS-2; predecessor retained]
LS-5  ls5-hypothesis  V1 (registry cache misconfiguration, conf 0.60)
        └─ SUPERSEDED → ls5-hypothesis-2   (admission-policy rollback, conf 0.72)
              └─ SUPERSEDED → ls5-hypothesis-2-2 (rollback + absent staleness detection, conf 0.84)
```

Demonstrated properties (Mode A asserted in `TestLS2CorporateReorganisation` /
`TestLS5KnowledgeEvolution`):

- Successors are **new records in a chain**; predecessors persist in the store (SP-2, SP-5 lineage
  plane).
- Only the chain tip is current (UPS-8 tip-only advance); retirement is terminal (DEL-3).
- Confidence evolves **with** the understanding (0.60 → 0.72 → 0.84) and is recorded, never inferred.
- Resolution explains itself: `lattice trace assertion://ls5-hypothesis` and
  `lattice explain assertion://ls5-hypothesis` render the identity-first procedure and the delivered
  terminal outcome.

## 2. Temporal truth and retirement (LS-2)

```text
$ lattice registry enumerate … -class FA-ASSERTION
ACTIVE    FA-ASSERTION/ls2-org-design-2
RETIRED   FA-ASSERTION/ls2-policy-escalation (by FA-ASSERTION/ls2-policy-escalation-tomb)
TOMBSTONE FA-ASSERTION/ls2-policy-escalation-tomb (for FA-ASSERTION/ls2-policy-escalation)
```

- Lookup lists **active tips only** with the honest note that retired chains are located by resolution,
  not listed (LS-2: `MATCHED 4 of 4` before retirement → `MATCHED 3 of 3` after).
- Retirement binds the chain identity via a tombstone record (DEL-4) — the fact that something was
  retired is itself first-class history.

## 3. Recorded gaps (Commission §9)

| Gap | Programme intent | Current reality | Evidence |
|---|---|---|---|
| G-3 retired content plane | Historical understanding retrievable | Retired record content withheld through the CLI plane (registry query discipline); discovery executed after retirement in the same estate fails closed ("estate inconsistency") | LS-2 transcript; `TestLS2CorporateReorganisation` |
| G-6 evolution beyond assertions | Perspectives/lenses/engrams evolve | UPS-9 typed refusal: FA-PERSPECTIVE declares no Supersedes binding | LS-5 transcript; Mode A |
| G-10 successor naming | Stable chain naming | Derive-from-tip yields `ls5-hypothesis-2-2`; pre-existing behaviour, disclosed, uncorrected | LS-5 transcript |
| Re-evaluation loop | Discovery triggers re-evaluation | `re_evaluation_executed: false`; FD-RE-EVALUATION-* classes declared, machinery dormant | F:14:4 d2 (carried forward) |

**Aha-moment status (LS-2):** "Lattice remembers what was true" holds at the lineage/state plane; the
historical content plane is not yet operator-retrievable.

**Aha-moment status (LS-5):** "Lattice explains why we changed our minds" holds for assertion chains
through successor lineage plus the explain/trace legends.
# F14-DS-D9 — Perspective & Lens Demonstration Pack

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

This pack is the corpus's most important honest document: it consolidates exactly what perspectives and
lenses do — and do not — do at Register Revision 14. Commission §10 requires truth over favourable
findings; the SP-7 evidence below is the corpus's headline negative result.

## 1. What perspectives and lenses ARE today

Created through the certified lifecycle, admitted through governed registries, assigned canonical
addresses, resolvable and machine-verifiable:

```text
PERSPECTIVE: CREATED FA-PERSPECTIVE/ls7-persp-finance address perspective://ls7-persp-finance
LENS:        CREATED FA-LENS/ls1-lens-risk        address lens://ls1-lens-risk
```

- Ten perspectives and two lenses were created across the corpus (LS-1: 2+1; LS-3: 3+1; LS-4: 2;
  LS-5: 1; LS-6: 1+1; LS-7: 4).
- Each carries a purpose and a confidence value (`-confidence`), accepted at admission.
- Each is registry-discoverable as an object and addressable (`perspective://…`, `lens://…`).
- Each is immutable: update attempts are typed-refused (UPS-9).

## 2. What they DO NOT do — the SP-7 negative result

**Discovery is perspective-invariant.** The DM-1 chain ordering digest is identical before and after
perspective/lens creation in every scenario that ran the pair:

| Scenario | Digest before | Digest after | Verdict |
|---|---|---|---|
| LS-1 | `9d8dd600d84583f1fd94336d6be389471087b2fa0f04bb971b689044d50412e0` | identical | invariant |
| LS-3 | `e929d81a75180478659e591254c54084b08fb3934ad626ec92660d7fa4bbd73b` | identical | invariant |
| LS-7 | `4c12e5f7908888bf07eff578de056bc5b21830c6eeeb67fb49592160e4d1047b` | identical | invariant |

Mechanism (recovered, not invented): FA-PERSPECTIVE and FA-LENS sit **outside the ratified discovery
scope set** (content-free ECOS-F:6 Scoped Read-Path Enumeration denial — a persisted, terminal,
doctrine-shaped outcome, ADR-0126 posture) **and** are B-7 visibility-denied (content-free, counted,
never content-identified). There is no `-lens` input on `discover`. Discovery scopes are a closed set
derived from register authority; enabling perspective-scoped discovery would require an Authority
disposition — it is outside F:14 conformance scope and is **routed, not implemented**.

**Content plane:** `show`/`query`/`trace`/`inspect` on perspectives, lenses and engrams return
located-but-`VISIBILITY-DENIED` (B-7 fail-closed plane). The records exist; their content is not
readable through any CLI surface. This is the fail-closed posture doing its job — nothing is
synthesised — but it means an operator cannot yet read a perspective.

## 3. What the confidence layer DOES demonstrate (LS-4, LS-7)

Confidence is recorded and verified on documents — Canonical Confidence and per-perspective Perspective
Confidence Profiles — and perspectives carry authored confidence:

```yaml
Canonical Confidence: "0.80"
Perspective Confidence Profiles:
  aunty: "0.85"
  grandad: "0.30"
```

Recorded gap G-5: no retrieval operator selects by confidence ("get the customer definition using the
highest-confidence perspective" is not executable); discovery ordering is confidence-invariant.

## 4. Definitions-are-contextual demonstration (LS-7)

Four definitions of "customer" coexist, each discoverable and queryable:

```text
ls7-customer-finance  "A customer is any organisation that has generated revenue."
ls7-customer-sales    "A customer is any organisation with an active commercial relationship."
ls7-customer-support  "A customer is any user consuming support services."
ls7-customer-legal    "A customer is any organisation covered by contractual obligations."
```

The contextual-storage aha is demonstrated (SP-1/SP-3/SP-4). The contextual-retrieval aha (the same
question returning different answers by perspective) is not yet executable — G-1 and G-5.

## 5. Routing recommendations

- G-1 (perspective-invariant discovery): route to future Authority disposition on discovery-scope
  extension; no F:14 implementation action.
- G-7 (withheld content plane): route with the F:14:4 visibility findings; fail-closed posture is
  correct until visibility governance extends to these classes.
- G-5 (confidence-selective retrieval): route as a future capability candidate; confidence data
  foundation already exists.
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
