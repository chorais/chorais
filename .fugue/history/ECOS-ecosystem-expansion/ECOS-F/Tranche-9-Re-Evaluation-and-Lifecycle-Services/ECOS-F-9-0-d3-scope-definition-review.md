# ECOS-F:9:0 — D-3: Scope Definition Review (Authoritative Scope Candidate)

> Deliverable of ECOS-F:9:0 (commission §5 D-3; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission objective served: Q1, Q5
> (AC-9-0-2, AC-9-0-6).
>
> **Status: CANDIDATE.** This is the authoritative scope *candidate* for
> ECOS-F:9 produced by the commissioned review. It binds nothing: work-unit
> commissioning (FM-M2) and any scope ratification remain Authority acts
> (expected through AUTHORITY-ECOS-F-9-0-REVIEW-01 consideration —
> PROPOSED, NOT OPENED).

## 1. Sources consumed

Commission §2/§4 (Q1, Q5); TRANCHE-REFORMULATION-01 §3.2 (L74–92); R-4
(POST-7-RESTART closure review §3, L160–170); :7:3 deferral (Tranche-7
closure record L81, L114–115); BRIEF Track 2 (L195–224); PART-II §3 F:9
(L65–76); P-01 D-6 M-7 definition (L68, L137); F:8 EX-1/EX-2 routing;
FCQR-8-03. All consumed verbatim; nothing reinterpreted (C-2 posture).

## 2. Answer to Q1 — the exact architectural responsibility of ECOS-F:9

**ECOS-F:9 owns how the system changes its mind over time.** Precisely:

- **RE-EVALUATE** — the execution machinery that revisits prior
  determinations and evolution candidates when new Understanding,
  assessment or lifecycle inputs arrive, assembling re-evaluation inputs
  and provenance and routing any resulting change through the certified
  governance path (R-4; :7:3 foundations; commission §4 Q2).
- **Lifecycle machinery** — the stimulus, scheduling and projection
  surfaces that drive *when* and *from what* re-evaluation and execution
  occur, consuming the demonstrated governed execution path rather than
  rebuilding one (reformulation §3.2).
- **Understanding-in-re-evaluation integration** — the consumption model
  by which accepted Understanding artefacts (ECOS-F:8, M-6) participate in
  re-evaluation, reconsideration and future execution decisions without
  violating the F:5..F:8 separations (commission §2).

F:9 does **not** own: Understanding construction or governance (F:8
doctrine; B-1..B-5), admission models (ECOS-CON-ADM-01 lineage, consumed),
registry architecture (frozen), platform surfaces (F:10), repository
operations (F:11), provider onboarding (ECOS-G), or distributed runtime
(SI-1).

## 3. Scope candidate (S-1..S-4)

**S-1 — RE-EVALUATE engine realisation.** Implement the RE-EVALUATE
engine atop the certified :7:3 foundations (re-evaluation input assembly,
provenance, linkage, evolution-candidate consumption): triggered input
gathering, re-evaluation proposal production, provenance carriage (CR-5
monotonicity), and routing of outcomes through the certified
determination/governance path. No outcome bypasses governance;
"Assessment Never Grants" extends: **re-evaluation never grants** — it
proposes; governance decides (boundary requirement, see D-4).

**S-2 — Lifecycle machinery realisation.** Stimulus, scheduling and
projection services consuming the certified Store seam, determination
runtime and discovery estate: stimulus sources, schedule/trigger
evaluation, projection surfaces over certified state. Operational on the
certified seam; single-node posture (SI-1).

**S-3 — Understanding lifecycle integration.** The consumption contracts
by which Understanding artefacts enter re-evaluation (inputs, provenance
continuity, boundary-preserving interactions per B-1..B-5 / IP / IX / BV)
and how re-evaluation outcomes reference Understanding state.

**S-4 — Acceptance-boundary record.** The explicit acceptance boundaries
demanded by the BRIEF watch item, recorded as a tranche deliverable
before realisation (proposed as an early work-unit obligation — see
D-6).

**Cross-cutting obligations:** trust is use-time only in every lifecycle
design (no caching, no propagation, no scheduler-driven trust decisions);
all produced artefacts traverse the certified admission pathway
(ECOS-CON-ADM-01 lineage); deterministic replay and certification
extension per the CP-4 lineage pattern (no new certification family).

## 4. Answer to Q5 — what belongs to F:9 vs later

| Element | Belongs to | Basis |
|---|---|---|
| RE-EVALUATE engine | **ECOS-F:9** | R-4; :7:3 deferral; commission Q2 |
| Stimulus / scheduling / projections (single-node) | **ECOS-F:9** | Reformulation §3.2; BRIEF Track 2; M-7 definition |
| Understanding-in-re-evaluation consumption model | **ECOS-F:9** | Commission §2 purpose; F:8→F:9 mandatory dependency |
| Platform surfaces (auth/secrets/operational exposure) | **ECOS-F:10** | EX-3 routing; BRIEF Track 2 F:10 watch item |
| Advanced repository operations | **ECOS-F:11** | EX-4 routing |
| Distributed runtime / distributed discovery execution / mesh | **Future Distributed Runtime Programme** | SI-1; DA-FC-03/04; reformulation §3.2 non-objectives |
| Provider onboarding | **ECOS-G** | BC-5 lineage |
| FCQR-8-03 provider-variance evidence question | ECOS-F:9 as **forward question** only | FCQR-8-ECOS-F-8-FORWARDING.md L46–52; Opportunity, not scope |
| F:12 conditional tranche | Pause-gated successor | Closure posture; not F:9 scope |

## 5. Finding

**F-9-0-D3-1.** The scope candidate is exactly the reformulation §3.2
scope with the implement-or-re-route question resolved by the commission:
**F:9 implements RE-EVALUATE** (ownership fixed; Q1/Q2 answered). Nothing
in the candidate enters prohibited scope (commission §6; thirteen pauses
UNLIFTED; no runtime capability is implemented by :9:0 itself — this
document is a review deliverable, not realisation).

*End of D-3.*
