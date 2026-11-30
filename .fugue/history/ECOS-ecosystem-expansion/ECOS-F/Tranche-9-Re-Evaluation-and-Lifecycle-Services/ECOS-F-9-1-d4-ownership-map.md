# ECOS-F:9:1 — D-4: Ownership Map

> Deliverable of ECOS-F:9:1 (commission §4 D-4; review only). Executor:
> Fugue agent · Date: 2026-11-27. Commission question served: Q5
> (AC-9-1-3).
>
> **Status: REVIEW RECORD.** The map consolidates ownership positions
> already fixed by accepted corpus sources; it assigns nothing new. Any
> element whose owner is genuinely undetermined is flagged for Authority
> routing (none were found).

## 1. Lifecycle-capability ownership map

| Lifecycle capability | Owner | Basis |
|---|---|---|
| RE-EVALUATE engine (input assembly, proposal production, outcome routing) | **ECOS-F:9** (S-1) | R-4 (POST-7-RESTART closure review §3 L160–170); :7:3 closure deferral (Tranche-7 closure record L81, L114–117); F:9:0 review AD-2/AD-3 |
| Stimulus handling (single-node) | **ECOS-F:9** (S-2) | EX-2 routing; reformulation §3.2 revised scope; M7-2 |
| Scheduling / trigger evaluation (single-node) | **ECOS-F:9** (S-2) | Reformulation §3.2; BRIEF Track 2; M7-2 |
| Projections over certified state (single-node) | **ECOS-F:9** (S-2) | Reformulation §3.2; SR-2 |
| Understanding-in-re-evaluation consumption contracts | **ECOS-F:9** (S-3) | F:9:0 review AD-3 ("Consume Understanding, determine future execution consequences"); M7-2; F:8→F:9 mandatory dependency |
| Acceptance-boundary record (ratified perimeter as tranche deliverable) | **ECOS-F:9** (S-4 → this work unit) | BRIEF watch item L218–224; :9:0 D-3 S-4; :9:0 review AD-4 planning baseline |
| Distributed runtime machinery / distributed discovery execution / mesh propagation | **Future Distributed Runtime Programme** | SI-1 (reformulation §3.2 L79–81, L91–92); DA-FC-03/04; EX-9-1 (clarified) |
| Platform surfaces (auth, secrets, operational exposure) | **ECOS-F:10** | EX-9-2; EX-3 (F:8 opening determination L210–246); BRIEF F:10 watch item |
| Advanced repository operations | **ECOS-F:11** | EX-9-3; EX-4 |
| F:12 successor tranche | **Pause-gated** — not F:9 scope | Thirteen pauses UNLIFTED; EX-9-6 |
| Provider onboarding / provider governance | **ECOS-G** | EX-9-4; BC-5 lineage |
| Registry Architecture / ADR / D-CON modification | **Authority only — prohibited to any executor** | EX-9-5; frozen corpus (ADR-0151..0159, D-CON-1/2/3) |
| Paused-capability opening | **Authority only (A1)** — prohibited | EX-9-6 |

## 2. FCQR ownership positions (validation observations from ECOS-F:8)

Recorded under AUTHORITY-ECOS-F-8-TRANCHE-CLOSURE-REVIEW-01 §5; live in
`chorais/.fugue/future/fcqr/`:

| FCQR | Subject | Destination (recorded) | F:9 posture |
|---|---|---|---|
| FCQR-8-01 | Replay nil-resolver assurance | POST-1.0 Replay Assurance Programme | Not F:9 scope; design guidance available (below) |
| FCQR-8-02 | Digest verification depth | POST-1.0 Certification Assurance Programme | Not F:9 scope |
| FCQR-8-03 | Provider variance evidence beyond M6-9 | **ECOS-F:9** — Future Provider Evolution | **Forward question only** (EX-9-9). Recommended disposition timing: :9:2 certification mapping. F:9 may answer *what evidence is required*; it does not absorb onboarding scope |
| FCQR-8-04 | External replay baselines | DX Developer Experience Programme | Not F:9 scope |
| FCQR-8-05 | Refusal-path exercise | RC Runtime Certification Programme | Not F:9 scope |
| FCQR-8-06 | Tautological evidence detection | GOV Evidence Governance Programme | Not F:9 scope |
| FCQR-8-07 | Value-content scanning | POST-1.0 Security Assurance Programme | Not F:9 scope |
| FCQR-8-08 | Conditional evidence-builder execution | RC Certification Tooling Programme | Not F:9 scope |

**Design-guidance note.** FCQR-8-04 (external comparison baselines),
FCQR-8-06 (non-tautological evidence) and FCQR-8-08 (conditional builder
execution) encode evidence-quality lessons from the F:8 validation.
F:9's evidence-producing work units (:9:4/:9:5 realisation, :9:6
certification assembly) may *consume* these as design guidance when
producing re-evaluation behavioural evidence. Consumption is not
ownership transfer: the questions remain routed to their recorded
destinations.

## 3. Ownership-map finding

**F-9-1-D4-1.** Every lifecycle capability in the accepted corpus has an
explicit owner: the five in-scope capabilities map to the S-1..S-4 scope
candidate; every adjacent capability maps to a recorded destination
(Future Distributed Runtime Programme, ECOS-F:10, ECOS-F:11, ECOS-G,
POST-1.0 programmes, DX, RC, GOV, pause-gated F:12). No capability was
found whose owner is undetermined, and no ownership assignment in this
map creates new scope — all rows cite binding prior doctrine. The map
directly satisfies the commission Q5 question set and AC-9-1-3.

*End of D-4.*
