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
