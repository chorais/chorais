# ECOS-F:9:1 — D-3: Scope Aggregation Review

> Deliverable of ECOS-F:9:1 (commission §4 D-3; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission question served: Q7
> (AC-9-1-4).
>
> **Status: REVIEW RECORD.** Attractor dispositions below are grounded in
> binding prior doctrine; they do not themselves create scope. The
> tranche boundary candidates remain CANDIDATE until Authority
> ratification.

## 1. Method

The commission names six aggregation attractors ("accidental expansion
into Agent behaviour, Runtime governance, Provider governance,
Distributed execution, Autonomous planning, Execution orchestration and
related domains"). Each is analysed per-attractor against the accepted
corpus, the candidate boundary set (EX-9-1..EX-9-9, SR-1..SR-7 — :9:0
D-4 lineage) and the governing M-7 definition
(AUTHORITY-M-7-DEFINITION-01, M7-1..M7-10). "Related domains" named by
:9:0 D-4 §3 and the BRIEF watch item are added: platform surfaces,
repository operations, Understanding construction/governance, trust
caching, paused capabilities. Each disposition answers one question:
**is this attractor inside the F:9 perimeter, and what rule holds the
line?**

## 2. Named attractors

### 2.1 Agent behaviour — OUT

No accepted corpus source assigns agent-behaviour ownership to ECOS-F:9
(D-1 concept inventory: "Agent" appears in the corpus only as a
consumer-side context, never as an F:9 surface). SR-1 (re-evaluation
never grants) and SR-2 (lifecycle surfaces traverse the certified path)
together prevent lifecycle machinery from acquiring behavioural
autonomy: RE-EVALUATE assembles inputs and proposes; it does not act as
an agent with independent goals or unsupervised actuation. M7-1..M7-10
require no agent behaviour (M7-9 explicitly disclaims distributed
execution; M7-8 requires governed, auditable progression — the opposite
of autonomous behaviour). **Holding rules:** SR-1, SR-2; commission §6
EX-9-1 (:9:1 non-objective, no RE-EVALUATE implementation this unit).

### 2.2 Runtime governance — OUT (except governance-routing machinery)

"Runtime governance" — the power to *make* governance determinations at
runtime — is prohibited: the certified "Assessment Never Grants"
doctrine (Tranche-7 closure record L115–117) has no runtime grant path,
and SR-1 extends that to re-evaluation (zero grant paths through any
lifecycle surface). What IS inside the perimeter is the machinery that
**routes to** governance: re-evaluation proposals, lifecycle triggers
and routing of outcomes through the certified determination path (S-1;
SR-2). The line is exactly the Assessment-Never-Grants line: produce
and route, never determine. **Holding rules:** SR-1, SR-2; EX-9-5
(doctrine modification prohibited).

### 2.3 Provider governance — OUT

Provider onboarding is routed to ECOS-G (BC-5 lineage; EX-9-4). F:9's
only provider contact is *consuming* the certified provider-independence
estate (M6-9, :8:9 RF-7) — re-evaluation consumes provider-independent
Understanding artefacts; it does not onboard, elevate or govern
providers. The FCQR-8-03 provider-variance question is a routed forward
question, not scope (EX-9-9). **Holding rules:** EX-9-4, EX-9-9.

### 2.4 Distributed execution — OUT

SI-1 remains binding without modification (AUTHORITY-RC-9-0-1-DISPOSITION-01
AD-RC-1). EX-9-1 (clarified per that disposition, RF-RC-3 / AD-RC-2 /
AD-RC-3) excludes distributed **execution machinery** while permitting
governed **consumption of distributedly-originating artefacts** — the
exact distinction the Authority fixed: distributed execution and
distributed discovery are separate concepts and must not be conflated.
M7-9 states the same in milestone form. No F:9 surface may assume,
create or require distribution. **Holding rules:** EX-9-1 (clarified),
SR-6, M7-9; historic corpus wording implying distributed execution reads
as "governed re-evaluation across distributedly-originating artefacts"
(AD-RC-3).

### 2.5 Autonomous planning — OUT

No authority determination in the accepted record permits unsupervised
planning or self-directed scheduling of work. Lifecycle scheduling in
F:9 (S-2) is *deterministic evaluation of schedule/trigger conditions
over certified state* (M7-3: outcomes deterministic for equivalent
inputs) — not an autonomous planner choosing its own objectives.
Anything resembling planning output is a proposal routed to governance
(SR-1); governance decides. Proposals are inputs to Authority and
governance acts, never self-executing. **Holding rules:** SR-1, SR-2;
M7-3, M7-8.

### 2.6 Execution orchestration — SPLIT

This attractor straddles the perimeter and is dispositioned as a split:

- **IN — lifecycle-internal orchestration on the certified seam.** The
  orchestration of the governed lifecycle path itself — stimulus →
  schedule/trigger evaluation → re-evaluation → routing to governance —
  is precisely S-1/S-2 territory (reformulation §3.2 revised scope;
  "machinery consuming the demonstrated governed execution path"). This
  orchestration owns no persistence, admission or determination
  machinery of its own (SR-2) and grants nothing (SR-1).
- **OUT — general orchestration beyond the governed path.** Orchestrating
  *arbitrary* execution — agent workflows, external systems, distributed
  pipelines, operational run-books — is not owned by F:9. The BRIEF
  Track 2 record names "Operational Execution" among inherited routing
  ownership, but the reformulation §3.2 *revised* scope governs
  (F-9-1-D1-3): EX-2 routed Runtime & Lifecycle Services in their
  revised form, not an unlimited runtime grant. General orchestration
  beyond the governed path has no accepted owner in F:9 and routes to
  the Authority for disposition if it arises (SR-7).

**Holding rules:** S-1/S-2 perimeter; SR-2 (certified path only); SR-7
(contact discipline for boundary-approaching orchestration proposals).

## 3. "Related domains" attractors

| Attractor | Disposition | Holding rule |
|---|---|---|
| Platform surfaces (auth/secrets/operational exposure) | OUT → F:10 | EX-9-2; EX-3; BRIEF F:10 watch item |
| Advanced repository operations | OUT → F:11 | EX-9-3; EX-4; SR-2 (consume the Store seam, don't extend it) |
| Understanding construction / Engram governance | OUT — F:8 doctrine | EX-9-8; SR-5; B-1..B-5 canonical (RC-8-6-1 disposition CD-2); re-evaluation consumes artefacts (M7-2), never constructs or elevates them |
| Trust caching / scheduler-driven trust decisions | OUT — prohibited | EX-9-7; SR-3; M7-5 (use-time only, never persisted, never propagated) |
| Paused capabilities | OUT — A1-gated | EX-9-6; thirteen pauses UNLIFTED; pause-gated corpus elements remain UNCHANGED (P-6), not abandoned |
| Registry/ADR/D-CON modification | OUT — Authority-only | EX-9-5; frozen corpus |
| Distributed runtime machinery | OUT — Future Distributed Runtime Programme | EX-9-1 (clarified); SR-6; DA-FC-03/04 |

## 4. R-AGG carry-forward

The four aggregation risks recorded at :9:0 D-4 §3 carry forward
unchanged and are adopted as the standing risk register for the
boundary set:

- **R-AGG-1** — the BRIEF watch item verbatim (L218–224): runtime
  concerns naturally attract adjacent responsibilities; acceptance
  boundaries must be explicit. Mitigated by the whole candidate set.
- **R-AGG-2** — platform/operations drift toward F:10/F:11.
  Mitigated by EX-9-2/EX-9-3 and FM-M2 work-unit-by-work-unit
  commissioning.
- **R-AGG-3** — Understanding gravity (lifecycle machinery drifting
  into Engram construction/governance). Mitigated by EX-9-8, SR-5,
  B-1..B-5.
- **R-AGG-4** — distribution gravity (scheduling/stimulus designs
  suggesting distribution). Mitigated by EX-9-1 (clarified), SR-6.

## 5. Finding

**F-9-1-D3-1.** All six named attractors and all related domains are
either outside the perimeter or, in the single split case (execution
orchestration), split by an explicit certified-path line. No attractor
requires a *new* exclusion to hold: the candidate boundary set
(EX-9-1..EX-9-9, SR-1..SR-7) plus the S-1..S-4 scope perimeter is
sufficient in every case. The remaining aggregation risk is procedural,
not definitional — held by SR-7 contact discipline and FM-M2
work-unit-by-work-unit commissioning. AC-9-1-4 is served.

*End of D-3.*
