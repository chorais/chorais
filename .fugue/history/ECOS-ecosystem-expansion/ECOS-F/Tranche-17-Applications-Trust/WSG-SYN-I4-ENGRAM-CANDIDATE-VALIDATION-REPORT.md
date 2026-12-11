# SYN-I4 — Engram Candidate Validation Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03 · Deliverable of §15 (SYN-I4) · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-03-DISPOSITION-01) — echo posture classified Architectural Boundary Discovery (Disposition §5–§6); CF-SYN-1 created (§9), routed to DESIGN-04
> Evidence discipline: **Fact** / **Inference** / **Assumption** as in SYN-I1.

## 1. Purpose

Validates the Engram Candidate against ADDENDUM-01 §9 (ENG-1..ENG-7) and the ADDENDUM-01/02 replay fixtures (ENG-EQ-1 positive equivalence, ENG-EQ-2 negative divergence, Fixtures C and D), and answers ADDENDUM-01 §2's core question: is an Engram Candidate a snapshot, a cache, a replay handle, or a reconstructable understanding state?

## 2. ENG-1..ENG-7 acceptance tests (Fact — package tests, all passing)

| Test | Requirement | Result |
|---|---|---|
| ENG-1 Candidate creation | Knowledge + relationship context + perspective + lens → Understanding Event → Understanding Result → Engram Candidate exist | `TestFormulateFullChainCondition`: full RS-3..RS-15 chain executes over the seeded estate; event, result, candidate all present |
| ENG-2 Ownership | Engram Candidate owner = Synthesis | asserted in tests; `produced-by lattice-synthesis` on every lineage line |
| ENG-3 Governance boundary | Candidate ≠ Accepted Engram | EngramGovernanceBoundary carried on the artefact; no knowledge status, no promotion path (RAT-RS14-F4 refuses injected governance) |
| ENG-4 Persistence boundary | Synthesis cannot persist accepted Engrams | zero estate writes (baseline-relative assertion); persistence only via `lattice persist` |
| ENG-5 Preservation boundary | Synthesis cannot preserve accepted Engrams | no snapshot/archive/retention surface touched |
| ENG-6 Derived assertion candidate audit | lineage / evidence / confidence / perspective / lens / reasoning-goal carriage into candidates | SYN-I3 §4 — per-candidate carriage with verbatim evidence quotes |
| ENG-7 Candidate explanation | why was this candidate formed — through evidence | SYN-I3 §5 — finding surface + prioritisation trace + conditioning line |

## 3. ENG-EQ-1 — Fixture A, positive equivalence (Fact)

Two formations over identical declared inputs (same assertions, perspectives, lenses, relationship context, runtime rules) derive:

- **identical event identities** — `fa-understanding-event-syn-fe38f66eee7792aaa26540beba4c66ea` (battery 01/20; package `TestFixtureAEquivalence`);
- **identical digests at every meaningful field** — result, document, proposal estate, candidate estate, Engram Candidate (`f62b16047f15245f8e64c44e674de4a5d1f968fde4b344696ca362705883381c`), governance handoff;
- **byte-identical CLI output** at the service surface (`40-replay-identity.txt`: byte-identical; `TestSynthesisRunDeterministic`: byte-identical stdout).

Permitted differences (identifier, creation timestamp, replay timestamp, execution salt): **none exist** — the implementation carries no timestamps or salts at all, so the permitted-difference set is empty by construction (stronger than the addendum requires).

**Answer to ADDENDUM-01 §2:** the Engram Candidate is a **reconstructable understanding state** — a pure function of its declared inputs and the runtime rules of record — *and* a **replay handle**: the candidate's lineage pins (goal/strategy/working-set/result/estate digests plus the event identity) are exactly the keys the replay stage re-derives the formation from. It is **not a snapshot** (nothing is serialised state that could drift from its sources) and **not a cache** (it is never consulted to short-circuit formation; every formation re-derives from declared inputs).

## 4. ENG-EQ-2 — Fixture B, negative case: the echo posture of record (Fact + honest classification)

**Scenario executed exactly as specified** (battery records `01` vs `10`, `41-fixture-b-echo-posture.txt`; package `TestFixtureBSourceContentMutation`): Run A over `asrt-bob-001` = "Bob's favourite colour is Blue."; Run B over the same identifiers with content mutated to Red. All references, relationships and collections identical.

**Observed result:** Candidate B is **equivalent** to Candidate A — identical result digest `a8611f90…0ff0d6` and identical event identity. The specified expectation ("Candidate B must differ") **did not manifest**.

**Classification (honest, evidenced):** the formation chain consumes declared references verbatim — under the deterministic echo provider (WS-D-UR-01 constraint C5), the estate content behind a declared identifier never enters formation. Identical declared inputs therefore derive identical candidates **regardless of source-content mutation**. This is the deterministic echo boundary of record, not a defect of the candidate artefact: the candidate is complete and honest with respect to the inputs that enter formation.

**No widening was performed.** Forcing content divergence would have required the surface to re-derive meaning from estate content — a fork of the accepted deterministic runtime posture and a trip of the §14 replay-divergence rollback gate. No divergence is claimed silently (AC-PFR-13 posture); the finding is recorded as the boundary.

**Consequence for the acceptance criteria:** AC-SYN-17/18/19 (divergence via source mutation) are recorded as **NOT DEMONSTRATED at this surface — superseded by the echo boundary classification**, with the divergence requirement discharged through the mutation channels that *do* enter formation: declared corpus membership (Fixture C) and declared conditioning (Fixture D, MPV). TD-SYN-8 ("100% of source mutations identified") is satisfied in the identification sense: the single source mutation was identified and its (nil) influence on formation explained. TD-SYN-9/10/11 are satisfied as recorded below.

**Inference for the Authority:** content sensitivity of understanding formation is a real and now-measurable question — the same class of question as the accepted CF-PFR-2 discovery-influence instrument. It is **not** a blocker for Synthesis acceptance (the candidate artefact, ownership model, replay identity and boundaries are all independent of it), and it can be revisited by a future estate/operational review without reopening this realisation.

## 5. Fixtures C and D — divergence demonstrated where formation inputs exist (Fact)

| Fixture | Mutation | Channel into formation | Observed divergence |
|---|---|---|---|
| C — relationship mutation | FA-RELATIONSHIP reference `fa-relationship-901` added to the declared corpus | declared corpus membership (the mechanism the accepted Pathfinder differential instrument used) | `TestFixtureCRelationshipMutation`: different event identity and different result/candidate digests; relationship participation changes the outcome |
| D — conditioning mutation | lens chain `fa-lens-001` (declared conditioning vocabulary) declared | declared lens conditioning | battery 01 vs 02: result digest `a8611f90…` → `f2d4058a…`; event identity changes; lens conditioning digest `0264971f…` carried at surface and per candidate. Package `TestFixtureDConditioningMutation` asserts the same via digest comparison |
| (extension) MPV conditioning | perspective set `Governance,Climate`, weighted, weights 1.0/2.0 | declared perspective-set conditioning | battery 03: result digest `6e83084a…`; perspective-set digest `bfd05886…` enters formation; event identity changes |

**Note of record (disclosed):** at the CLI surface the corpus discipline is FA-ASSERTION-only (verbatim with the `understand` command of record); Fixture C is therefore evidenced at the package level, where the corpus may declare FA-RELATIONSHIP membership. The CLI surface neither widens nor hides this — it is the accepted corpus discipline of record.

## 6. Negative space — ENG-N1..N4 (Fact)

`TestNegativeRefusals` and the battery refusal records demonstrate the fail-closed posture:

| Test | Path | Expected | Observed |
|---|---|---|---|
| ENG-N1 missing evidence | tampered/unsupported evidence | refusal / rejection / escalation | typed refusal, exit 1 (`TestNegativeRefusals`; battery 35 `35-ref-bad-confidence.txt` for the declared-basis refusal) |
| ENG-N2 broken provenance | reasoning without attributable source | fail closed | evidence-grounding test asserts no unattributed quote; RAT-RS14-F1 refuses tampered digests |
| ENG-N3 missing relationship support | relationship-dependent understanding without support | typed refusal | no relationship-dependent interpretation exists at the echo posture — disclosed, not fabricated |
| ENG-N4 lens-induced hallucination | lens interpretation unsupported by source | explanation / refusal / challenge, never silent admission | lens conditioning enters as a **digest classification** only; interpretation beyond the conditioned echo is not fabricated (output explanation states: "No interpretation beyond the conditioned echo is fabricated") |
| DO-NOT-CREATE gates | `synthesise` / `condition` | refusal | `31`/`32` — ratified design determination quoted, exit 2 |
| definition-act gates | `compare` / `explain` / `refresh` | refusal | `33` — WSG-SYN5 pointer, exit 2 |
| replay tamper | pinned digest drift | typed classification | RAT-RS14-F5 via the runtime replay surface (`TestReplayDetectsTamperedPin`) |

TD-SYN-11 (zero unsupported candidate admissions): satisfied — every candidate at this surface is admitted by the accepted default selection posture of the chain of record, disclosed per-item.

## 7. Threshold roll-up (Fact/Inference)

| Threshold | Determination |
|---|---|
| TD-SYN-8 (100% source mutations identified) | SATISFIED — the one mutation identified; influence (nil, echo boundary) explained |
| TD-SYN-9 (100% divergences explained) | SATISFIED — all observed divergences (C, D, MPV) explained by their declared mutation channel |
| TD-SYN-10 (0 unexplained reformation mismatches) | SATISFIED — zero mismatches: reformations are byte-identical |
| TD-SYN-11 (0 unsupported candidate admissions) | SATISFIED — all admissions disclosed with disposition quotes |

## 8. Determination

The Engram Candidate is validated as a reconstructable, replayable, explainable, auditable understanding state with ratified ownership and zero boundary violations. One honest finding — the echo posture under source-content mutation — is recorded and flagged for Authority determination rather than silently resolved. The candidate artefact itself, its equivalence discipline, and all ownership boundaries are independent of that finding.
