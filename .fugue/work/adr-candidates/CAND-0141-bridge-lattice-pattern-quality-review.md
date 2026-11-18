# CAND-0141 — Bridge Lattice Pattern — ADR Quality Review

**Review Type:** ADR Quality Review (ECOS-F Method)
**Candidate Reviewed:** CAND-0141 — Bridge Lattice Pattern
**Review Stage:** Post-Authoring / Pre-Readiness
**Target Ratification Identifier:** ADR-0135
**Review Date:** 2026-11-12
**Commissioned By:** ECOS-F Architecture Authority (Quality Review Commission, Wave 10)

---

## Inputs Consumed

```text
Candidate       .fugue/work/adr-candidates/CAND-0141-bridge-lattice-pattern.md
                (1,413 lines; 68 fences — even; all 11 canonical sections;
                Determinations 1–12; CM-5 provenance block)

Commission      ECOS-F Wave 10 Commission — CAND-0141 Bridge Lattice Pattern
                (review objectives RQ-01…RQ-12; boundaries AB-01…AB-05;
                routed input F11-OQ6)

Ratified corpus docs/adr/ADR-0115 … ADR-0134 (twenty records, consumed
                by reference)

Register        ECOS-F-01 … ECOS-F-05; Register Reconciliation Act 2026-01

Source          F:7 Governance; F:10 Distributed Fabric; F:11 Knowledge
                Exchange — unratified corpus, consumed by reference only
```

The commission's review objectives (RQ-01…RQ-12) and the Wave 10
Commission's authority boundaries served as the structured analysis
basis for this review. Every architectural claim in the candidate was
checked against the ratified corpus text and the F:11 source findings
at line level before scoring.

---

## Anchor Verification (line-level)

```text
F:11 Bridge Lattice Pattern    F:11.21 (L1295), F:11.22 (L1303),
                               F:11.23 (L1309) — pattern purpose,
                               preferred-pattern status and
                               alignment-not-topology all verified
                               verbatim against the source

F:11 characteristics           shared governance posture, explicit
                               exchange policies, controlled
                               visibility, independent primary
                               lattices — verified (L1257–1267)

F:11 principle                 primary lattices autonomous; knowledge
                               intended for exchange published into
                               the Bridge Lattice — verified (L1271–1275)

F:11.16 agreement types        Bridge Lattice Agreement is the fourth
                               agreement type — verified (L1667–1675)

F:11.19 exchange modes         five modes — verified (L1093ff)

F:11.17 imported knowledge     remains subject to local governance —
                               verified (L822ff)

F:11.27–F:11.28 provenance     preserved, extended, minimised —
                               verified (L1586–1592)

F:11.30–F:11.32 termination    breach, revocation, termination;
                               termination never invalidates imported
                               knowledge — verified (L1751–1763)

F11-OQ6                        ownership model unresolved; four
                               example postures; status Open —
                               verified (L1905–1925)

F11-FC2/FC7/FC8                bridge automation, knowledge treaties,
                               exchange analytics incl. bridge
                               reporting — all Deferred — verified

ADR-0134 Not Transitive        body anchor D-2 (L459 "not transitive
                               trust does not compose across holders"),
                               D-4 named failure (L590–592), D-12
                               consumption (L1207) — verified

ADR-0134 D-9 bridge            "bridge cooperation — the Bridge Lattice
cooperation routing            pattern (F:11.21–23) is consumed as a
                               pattern; its ownership model (F11-OQ6)
                               routes to CAND-0141 — no bridge
                               semantics are authored herein" —
                               verified (L925–928)

ADR-0130 D-6 unavailability     unavailability recorded distinctly from
discipline                      denial — verified (L788–791, L900,
                               L1214)

ADR-0130 register              F11-OQ6 deliberately absent from the
                               open-question register (OQ1, OQ2, OQ3,
                               OQ4, OQ5, OQ7, OQ8 recorded with owners;
                               no OQ6 entry) — verified (L1068–1079);
                               the candidate's Context claim is
                               accurate

ADR-0133 class sets /          seven negations; no bridge class; Mesh
composition doctrine           class inactive — verified via ratified
                               text
```

No anchor drift, no determination-number drift, no source-text
misquotation was found.

---

## Review Objectives — Findings

### RQ-01 Bridge Identity — SATISFIED

Determination 1 gives the Bridge Lattice a complete, operational and
non-circular identity: an autonomous governance estate established by
agreement for the purpose of knowledge exchange — explicitly an
*instance of the one ratified fabric concept*, not a parallel fabric
model (AB-04 respected; fabric identity remains DF-A's). Determination
2's eight negations are structural, and each subsequent determination
is traceable to at least one of them. The publish-into-bridge
principle is correctly positioned as a ratified preference (F:11.22),
never a mandate — direct federation under ADR-0130 remains untouched.

### RQ-02 F11-OQ6 Resolution (Primary Review Focus) — SATISFIED

Determination 3 resolves F11-OQ6 with a defensible architectural
answer: the corpus ratifies the ownership *model* — the four source
postures as a closed ownership class set — and fixes the meaning of
ownership (stewardship of an exchange estate) while leaving *who*
stewards to the agreement. The four critical separations hold:

```text
Does ownership imply authority?      NO — stewardship of the bridge
                                     estate only; never authority over
                                     a participant (D-3, D-2 negations)

Does stewardship imply authority?    NO — stewardship is administration,
                                     custody and operation within the
                                     estate; governance acts exercise
                                     the ADR-0124 classes the estate
                                     already has

Can joint management become          NO — co-ordinated stewardship
merged governance?                   through the agreement; each
                                     participant's authority remains
                                     inside its own estate (D-3, D-4);
                                     silent agreements fail closed
```

The closed-class-set discipline (fifth posture or hybrid requires
explicit amendment) is recorded. The class set is genuinely complete:
the four source postures are exhaustive of *who stewards* (a
participant, the mirror, a shared arrangement, an independent estate).

### RQ-03 Bridge Governance — SATISFIED

Determination 4 consumes ADR-0124 verbatim: six authority classes and
four instruments exercised *within the bridge estate only*; no new
class, instrument or authority act (AB-05). Challenge reaches bridge
governance (reviewable, never immune); bridge governance remains
local; joint management ≠ shared authority is stated twice and
structurally enforced by D-2's negations. Participant publishing acts
and bridge admission acts are correctly distinguished as two governed
acts of two estates.

### RQ-04 Trust And Alignment Consumption (Highest-Risk Review Area) — SATISFIED

Determination 5 is the candidate's strongest work. The minimum
four-leg posture graph is explicit, and the four independence
properties are stated as a unit: independent legs, independent
evaluation, independent records, independent capability gates. The
transitive-trust foreclosure is grounded in ADR-0134's ratified text
(Not Transitive, verified at D-2 L459 and the D-4 named failure
L590–592) rather than asserted — and correctly identifies the bridge
as *a holder*, which is precisely the case ADR-0134's property
forecloses. The alignment-shortcut foreclosure is equally explicit:
Level 1 equivalence with the bridge never propagates between
participants, because alignment is not transfer and the bridge is not
a merger. No governance-equivalence shortcut exists anywhere in the
text. The reviewer actively attempted to construct a transitive path
(through response detail, import weighting, agreement declarations and
bridge-side governance outcomes) and found every path closed by D-5,
D-6 or D-8.

### RQ-05 Federation Behaviour — SATISFIED

Determination 7 positions the bridge as pattern, participation
structure and exchange estate — never as a new exchange mode,
discovery mode or capability class. The five exchange modes stand
closed; no goal type, no ranking surface, no provenance class; the
CAND-0135-NQ1 amendment path is recorded as untouched. The "what the
bridge does NOT introduce / what the bridge DOES add" structure makes
the pattern-over-doctrine positioning auditable.

### RQ-06 Cross-Boundary Semantics — SATISFIED

Determination 6's two-event doctrine is explicit, internally
consistent and ratified-behaviour preserving: publish-into-bridge and
consume-from-bridge each apply XB-1 (source-enforced), XB-2
(intersection admission, per boundary), XB-3 (fail-closed denial),
XB-4 (monotonic narrowing), XB-5 (ranking boundary) and XB-6
(authority boundary). The special review question — *is a bridge
crossing actually two exchange events rather than one?* — is answered
architecturally, not rhetorically: each boundary is an exchange
boundary in the ADR-0130 sense, each applies the full boundary
discipline, and the two-boundary shape introduces no third composition
regime (ADR-0133 D-4 untouched). A one-crossing doctrine would have
required a single evaluation point to enforce both estates' governance,
which XB-1 forbids; the two-event reading is the only reading
consistent with the ratified boundary rules.

### RQ-07 Visibility Interaction — SATISFIED

Determination 9 consumes ADR-0133 unchanged: requester-relative
evaluation, current-state evaluation, never cached past the event,
fail-closed — all preserved and cited to the ratified determinations.
The reviewer actively tested bridge-scoped visibility semantics,
bridge visibility classes, Mesh-class activation and visibility
widening: none exist. The controlled-visibility source characteristic
is correctly expressed entirely through ratified doctrine. The
no-exemptions triad (observational, operational, governance) is
recorded with the correct consumption (ADR-0131 V-A…V-D, CAND-0144
degrade-or-suspend, governed-artefact records).

### RQ-08 Lifecycle And Failure Behaviour — SATISFIED

Determinations 10 and 11 form a coherent lifecycle: establishment
(agreement struck, ownership recorded), activation (legs established
with Established events), maintenance (event-disciplined continuity),
retirement (termination rules, terminal events). Suspension is
correctly a capability-state event under the ADR-0134 taxonomy;
withdrawal follows agreement termination rules with Terminated
terminal; replacement establishes a new governed relationship with
**no trust inheritance and no posture rescue** and prior history
retained for provenance only — evaluation under current record state.
Imported knowledge survives termination (F:11.32) with local
re-evaluation obligations continuing. One residual gap is recorded as
finding F-2 below (visibility inheritance at replacement is not named
with the same explicitness as trust inheritance).

### RQ-09 Open Questions And Future Concern Discipline — SATISFIED

```text
F11-OQ2          Open, jointly owned (ADR-0133/ADR-0134) — the
                 candidate correctly consumes the agreement as a
                 governing record, resolves no boundary rules, and
                 flags the bridge agreement as a third agreement-venue
                 surface compounding ADR-0133 O-4 and ADR-0134 O-1
                 (Follow-On F-5) — flagged, not resolved

F11-FC2          Deferred — stands unchanged (F-6)

F11-FC7          Deferred — stands unchanged (F-6)

F11-FC8          Deferred — stands unchanged; bridge reporting noted
                 as a candidate metric source for CAND-0145 with no
                 feedback (DA-FC1) (F-6, F-4)

CAND-0141-NQ1    Recorded, Deferred, UNOWNED — bridge chaining and
                 bridge-to-bridge composition semantics, deferred per
                 the F9-FC5 precedent, with the correct guard: nothing
                 authorises or forbids chains, each leg in any chain
                 remains governed, and no transitive inference is
                 permitted in any configuration (F-6, risk R-7)
```

No silent resolution, no hidden ownership change, no implied closure
was found anywhere in the candidate.

### RQ-10 Successor Sufficiency — SATISFIED

Determination 12's successor contracts are explicit and
non-overlapping: CAND-0143 (persistence of the agreement and record
classes at contract grade, recovery-restores-recorded-state), CAND-0144
(durability of crossing and lifecycle mechanics, bridge failure as an
operational contract, breach-response realisation, no semantic depends
on operational state), CAND-0145 (metrics with no feedback, DA-FC1),
DF-A (fabric identity read-only, lineage inheritance), DF-B (membership
read-only, changes as Reassessed-event evidence), DF-C (placement
neutrality — visibility-, trust- and bridge-neutral). Each successor
can author without ambiguity; each contract executes the corresponding
ADR-0134 Determination 12 obligation for the bridge's record classes.

### RQ-11 Boundary Preservation — SATISFIED

The Boundary Preservation Record covers ten ratified ADRs (0124,
0126–0134) with per-record consumption statements. The four most
critical were line-checked:

```text
ADR-0124   no new authority class or instrument; challenge reaches
           bridge governance; AB-05 held — no authority leakage found

ADR-0130   XB-1…XB-6 consumed verbatim at every boundary; D-5
           provenance floor, D-6 trust boundary, D-8 topology
           neutrality; five modes closed — no exchange redefinition
           found

ADR-0133   seven negations, evaluation discipline, composition
           doctrine consumed verbatim; no bridge class; no widening —
           no visibility leakage found

ADR-0134   trust identity, Not Transitive, evaluation discipline,
           Trust ≠ Authority, alignment records, event taxonomy and
           co-occurrence discipline, D-9/D-10 composition — consumed
           verbatim; the Determination 12 successor contract is
           executed — no trust leakage found
```

Terminology drift was tested across all twelve determinations
("stewardship", "leg", "crossing", "estate", "posture graph") and none
was found; the candidate's vocabulary is introduced before use and
used consistently.

### RQ-12 Exchange Family Closure Suitability — SATISFIED

The candidate closes the bridge-pattern concern deferred by ADR-0130
(whose register deliberately carries no bridge-ownership entry) and by
ADR-0134 D-9/D-12, resolves F11-OQ6, and ratifies the pattern —
stabilising the Knowledge Exchange family. The remaining
exchange-family openness is correctly bounded: F11-OQ2 (jointly owned,
flagged), F11-OQ3/OQ4/OQ5/OQ7 (owned CAND-0139, standing), F11-FC2/7/8
(deferred), CAND-0141-NQ1 (deferred unowned). No new unresolved
architectural gap was created. The exchange family's open-item
inventory after this candidate is fully owned or deliberately deferred
— a closure state the corpus can carry into the Operations track.

---

## Criterion Scores

| # | Criterion | Score | Justification |
|---|---|---|---|
| Q-01 | Problem Clarity | 5 | Precise, bounded, demonstrably important: an unmodelled pattern consumed by two ratified records, a routed open concern, and a live transitive-trust misreading path. The load-bearing argument is made explicitly, not implied |
| Q-02 | Context Sufficiency | 5 | The Context section records the ratified baseline, the exact bridge consumption points (ADR-0134 D-9/D-12 quoted), the ADR-0130 register omission (verified accurate), and the source pattern shape. A maintainer in five years needs no oral knowledge |
| Q-03 | Alternatives Assessment | 4 | Five genuine options spanning the structural axis (what the bridge IS: estate, relay, hub, nothing) and the ownership sub-decision. One credible alternative was not assessed — see F-3 (a collection-scoped exchange construct under ADR-0125) |
| Q-04 | Decision Justification | 5 | The reasoning chain from DD-1…DD-8 through each determination is complete and evidence-backed; nothing rests on preference or authority |
| Q-05 | Consequence Awareness | 5 | Benefits, costs (two-boundary overhead, linear record estate, agreement burden), trade-offs (flexibility vs certainty, preference vs mandate) and seven risks with mitigations — comprehensive |
| Q-06 | Architectural Soundness | 5 | Pattern-over-doctrine is the correct resolution shape: it ratifies an existing practice without amending any ratified record, and the two-boundary discipline is the only reading consistent with XB-1. The transitive-trust foreclosure is structural, not cautionary |
| Q-07 | Evidence Quality | 5 | Every F: citation verified at line level; every ratified anchor (ADR-0134 L459/L590/L925/L1207; ADR-0130 D-5/D-6/D-8 and register; ADR-0133) verified verbatim; no speculation presented as fact |
| Q-08 | Future Maintainability | 4 | Vocabulary is introduced and consistent; determinations are self-contained. Two documentation gaps reduce full marks: the leg-agreement anchoring question (F-1) and the unnamed visibility-inheritance negation at replacement (F-2) would require a maintainer to re-derive intent |
| Q-09 | Traceability | 5 | Every determination cites its CQs, the governing ABs, the source findings and the ratified determinations it consumes; the provenance block is complete and by-reference |
| Q-10 | Governance Independence | 5 | The argument stands entirely on architecture and the source/ratified corpus; Fugue references are provenance metadata only; removing the provenance block would leave the decision fully intact |

**Total Score: 48 / 50 — PASS (Strong ADR)**

---

## DR-01 Decision Reproducibility Test

**Result: PASS.** A competent architect, using only the candidate and
its cited evidence, could reconstruct the same decision: the source
findings fix the pattern's shape and preference; the ratified corpus
fixes every boundary discipline the pattern must obey; the problem
statement plus DD-1…DD-8 fix the requirements; and the options
assessment eliminates the alternatives for recorded reasons. The
ownership resolution (agreement-determined stewardship across a closed
four-posture set) follows necessarily from DD-8 plus the corpus's
absence of any basis to fix an owner. No supplementary context is
required.

---

## Strength Assessment

- The **pattern-over-doctrine** resolution is the review's central
  architectural endorsement: the candidate ratifies a shape without
  amending a single ratified record, which is exactly what a
  cross-cutting federation pattern owes the corpus.
- **Determination 5** is exemplary: the four-leg posture graph makes
  the transitive-trust failure mode structurally impossible rather
  than discouraged, and grounds the foreclosure in ADR-0134's own
  named evaluation failure.
- **Determination 3** resolves the corpus's largest remaining
  exchange-family open concern with an answer that is neither
  over-constraining (corpus-fixed owner) nor vacuous (ownership means
  stewardship, recorded, with fail-closed silence).
- The **two-boundary crossing discipline** (D-6) is the only reading
  consistent with XB-1/XB-2 and is argued as such, not asserted.
- Open-question and future-concern discipline is exemplary throughout:
  F11-OQ2 flagged with its compounding surface named, three source
  future concerns left standing, one new concern deferred unowned with
  a correct guard.

## Evidence Assessment

- Evidence classification is comprehensive: source findings cited by
  F-number and verified at line level; ratified doctrine cited by
  record and determination and verified verbatim; no speculation
  presented as fact; the one inherited-benefit claim (regulatory
  alignment, F:11 benefits) is correctly attributed to the source.
- The candidate's Context claim that ADR-0130's register deliberately
  omits F11-OQ6 was independently verified and is accurate — a
  non-obvious provenance fact recorded correctly.
- No unsupported claims were found.

## Risk Assessment

- R-3 (transitive-trust misreading) is the risk the whole record
  exists to close, and its mitigation is structural — appropriate
  weight.
- R-4 (termination with outstanding dependencies) is correctly bounded
  with F:11.32, and the residual freshness concern is correctly left
  with F11-OQ7's standing owner rather than absorbed here.
- R-6 (agreement-artefact boundary debt) is honestly recorded as a
  compounding surface rather than silently absorbed — the correct
  discipline.
- R-7 (bridge chaining) is recorded with a correct guard and deferred
  unowned; the guard ("no transitive inference in any configuration")
  prevents the deferral from becoming a loophole.
- No risk is under-weighted; no mitigation is asserted without a
  mechanism.

## Missing Alternatives Assessment

One credible alternative was not assessed (recorded as finding F-3):

```text
MA-1  A collection-scoped exchange construct (ADR-0125) — a
      purpose-scoped Collection standing in for the bridge estate,
      avoiding a full governance estate. Plausibly lighter, and the
      corpus's Collection model is the nearest ratified neighbour of
      the pattern. The candidate distinguishes bridge from collection
      in its ADR-0125 provenance descriptor but never assesses the
      collection option as an alternative. Assessment would likely
      reject it (a collection cannot hold the shared governance
      posture, agreement administration or two-sided admission the
      pattern requires), but the rejection should be on the record.
```

No other missing option was identified: the structural axis (nothing /
estate / relay / hub) and the ownership axis (fixed vs
agreement-determined) are both covered.

## Anti-Pattern Register

| # | Anti-Pattern | Finding |
|---|---|---|
| AP-01 | Solution Looking For Problem | Not found — problem bounded and routed (F11-OQ6; ADR-0130/0134 consumption points) |
| AP-02 | Single Option ADR | Not found — five genuine options, none strawman |
| AP-03 | No Trade-Off Analysis | Not found — options carry gains and surrenders; consequences carry trade-offs |
| AP-04 | Benefits Only | Not found — costs, trade-offs and seven risks present |
| AP-05 | Appeal To Authority | Not found — authority references are consumption and provenance, never justification |
| AP-06 | Architectural Vagueness | Not found as an instance; one borderline note recorded as finding F-1 (leg-agreement anchoring is the single under-specified operational point) |
| AP-07 | No Consequence Analysis | Not found |
| AP-08 | Missing Evidence | Not found — all claims carry classification and verified sources |
| AP-09 | No Revisit Guidance | Not found — amendment paths (ownership class set, NQ1 claim), deferred concerns and risks state revisit conditions |
| AP-10 | Governance As Justification | Not found — the decision stands on architecture alone |

**No anti-pattern instances AP-01…AP-10.**

---

## Findings Register

```text
F-1  (Minor) Leg-agreement anchoring ambiguity
     Location:   Determination 5 (bridge posture graph: "its own
                 agreement anchor") vs Determinations 3 and 11 (one
                 Bridge Lattice Agreement struck at establishment)
     Reason:     Whether the four legs anchor to the single Bridge
                 Lattice Agreement or to per-leg agreements is not
                 fixed. ADR-0134 requires agreement-anchored posture
                 records, and CAND-0143 persists "the Bridge Lattice
                 Agreement and the per-leg records" — a maintainer
                 cannot determine the record topology without
                 re-deriving intent.
     Improvement path: one clarifying determination sentence fixing
                 the anchor topology (recommended: the Bridge Lattice
                 Agreement is the agreement anchor for the bridge's
                 legs, with per-leg agreements permitted where the
                 pattern-level agreement records them), plus a
                 one-line persistence note for CAND-0143's contract.

F-2  (Minor) Replacement non-inheritance incomplete
     Location:   Determination 10 (replacement / recommissioning
                 block)
     Reason:     The review doctrine requires Replacement ≠ Trust
                 Inheritance, ≠ Capability Rescue AND ≠ Visibility
                 Inheritance. The candidate names posture inheritance
                 ("no inheritance of prior posture, no trust rescue,
                 no continuation semantics") but does not name
                 visibility inheritance — a reader could ask whether a
                 replacement estate inherits the retired estate's
                 visibility classifications. The ratified answer is
                 clearly no (classification is governance metadata of
                 the estate that recorded it), but it should be stated.
     Improvement path: extend the replacement block with one sentence:
                 a replacement estate inherits no visibility
                 classifications — published artefacts of the new
                 estate are classified by the new estate's own
                 governance under the new agreement.

F-3  (Minor) Missing alternative not assessed
     Location:   Options Considered
     Reason:     The collection-scoped exchange construct (ADR-0125)
                 is a credible lighter-weight alternative and is the
                 nearest ratified neighbour of the pattern; it is
                 distinguished from the bridge in the provenance
                 descriptors but never assessed as an option. The
                 decision is not weakened (the option fails on the
                 shared-governance-posture and two-sided-admission
                 requirements), but the assessment should be on the
                 record for DR-01 completeness.
     Improvement path: add an option (or an Alternatives Rejected
                 entry) recording the collection-scoped construct and
                 its rejection grounds.
```

No Critical findings. No Major findings. Three Minor findings, none
architecture-changing; all three are documentation-precision
remediations that can be applied without altering any determination's
scope, numbering or doctrine.

---

## Improvement Recommendations

1. Apply F-1, F-2 and F-3 as a single remediation pass under authority
   direction, confined to Determination 5 (one sentence),
   Determination 10 (one sentence), and Options Considered /
   Alternatives Rejected (one entry). No determination renumbering, no
   new doctrine, no boundary movement.
2. On readiness, verify the F-1 anchor topology against CAND-0143's
   persistence contract so the record topology is unambiguous before
   persistence doctrine is authored.
3. Carry the F-5 compounding flag (F11-OQ2 × bridge-agreement venue)
   into the readiness determination as a monitoring observation, so
   the exchange-family open-item inventory stays visible to authority.

---

## Determination

```text
Total Score:      48 / 50
Band:             PASS — Strong ADR
DR-01:            PASS
Anti-Patterns:    none (AP-01…AP-10 checked; none found)
Critical:         none
Major:            none
Minor:            F-1, F-2, F-3 — documentation-precision remediations

Recommendation:   Advance to Readiness Determination following
                  remediation of F-1, F-2 and F-3. The candidate is
                  architecturally sound, corpus-aligned and boundary-
                  preserving; the findings do not touch architectural
                  scope, doctrine or successor contracts.
```

---

## Review Independence Statement

This assessment evaluates the architectural decision, not process
compliance. Scores, findings and the determination stand on the
candidate text, the ratified corpus and the source findings alone.
Fugue artefacts are referenced for evidence continuity only; the
verdict survives their absence.
