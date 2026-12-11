# WSG-PFR201 - CF-PFR-2 Discovery Influence Investigation - All Deliverables (Aggregate)

Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01
Byte-faithful concatenation of PFR2-D1..PFR2-D8. Verification hash recorded in session-log, not here.

---

# PFR2-D1 — Discovery Influence Hypothesis

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Question of record

CF-PFR-2 holds, as binding programme record:

```text
Discovery Influence: NOT ESTABLISHED
```

with the binding null hypothesis:

```text
Pathfinder influences nothing.
```

This deliverable states the hypothesis structure under which the commission's evidence programme (PFR2-E1..E5) was executed, and the standard against which the null hypothesis may be overturned.

## 2. Definition of Discovery Influence (positive form)

Discovery Influence is defined, for this commission only, as: **the property that altering Pathfinder's discovery output — while knowledge, relationships, tension, the understanding request and perspective are held constant — produces a change in the discovered candidate set (EI-1) and/or a divergence in formed understanding (EI-2), which cannot be attributed to any other service or channel (EI-3).**

All three legs are jointly required for elevation to OPERATIONALLY PROVEN. Positive evidence only; the null hypothesis is retained unless every required differential is observed and isolated.

## 3. Hypothesis structure

| ID | Hypothesis | Evidence standard |
|---|---|---|
| H0 | Pathfinder influences nothing. Discovery output variation produces no candidate-set differential (EI-1 fails) and no understanding divergence attributable to discovery (EI-2 fails). | Retained by default. |
| H1a | Discovery alters candidate sets (selection/filtering/expansion/exclusion), without demonstrated understanding divergence. | EI-1 pass + EI-3 isolation. Supports at most PARTIALLY ESTABLISHED. |
| H1b | Discovery alters candidate sets **and** causes understanding divergence, isolated from all other services. | EI-1 pass + EI-2 pass + EI-3 isolation + E4 replay + E5 tension independence. Supports OPERATIONALLY PROVEN. |

## 4. Explicit non-evidence (commission NE-1..NE-4)

The following are excluded as proof, and the executed battery relies on none of them:

| ID | Non-evidence class | Reason |
|---|---|---|
| NE-1 | Different search result ordering | Retrieval variation, not influence. The candidate digest is computed over canonical Class/ID lines in canonical sorted order (PF-TR-1 discipline); ordering variation would be visible as a digest change and is reported, never counted as influence. |
| NE-2 | Different discovery metadata | Retrieval behaviour ≠ understanding influence. Metadata deltas (stage counts, versions) are disclosed verbatim but do not enter the determination. |
| NE-3 | More results | Quantity is not causality. |
| NE-4 | Discovery consumes tension | Integration ≠ influence. Tension consumption by discovery would establish integration, not influence; the battery separately demonstrates tension is structurally absent from the discovery chain (PFR2-D3, leg 11). |

## 5. Prior programme findings that constrain the hypothesis

| Finding | Source | Constraint on H1 |
|---|---|---|
| Relationship Influence OPERATIONALLY PROVEN | IMPLEMENTATION-04 / IMPLEMENTATION-05 | Any understanding divergence must be tested against the proven relationship channel (DP-2 dereference-by-effect) before attribution to discovery. |
| Tension primitive REALISED, advisory-only | TENSION-IMPLEMENTATION-01-DISPOSITION-01 (TIT-15..TIT-23) | Tension may be disclosed in prompt materialisation but must not alter formation behaviour; discovery tension consumption would be non-evidence (NE-4). |
| Pathfinder REALISED, AC-PFR-9/13 classification rendered honest | SERVICE-REALISATION-02-DISPOSITION-01 | The differential harness (PF-DI1/PF-DI2, PF-RI1/PF-RI2) is the sanctioned instrument for this commission. |

## 6. Determination posture entering the evidence programme

The determination deliverable (PFR2-D8) issues one of the three authorised outcomes:

```text
Outcome A — Discovery Influence NOT ESTABLISHED (retain existing programme record)
Outcome B — Discovery Influence PARTIALLY ESTABLISHED (with explicit scope limits)
Outcome C — Discovery Influence OPERATIONALLY PROVEN (with reproduced evidence)
```

The executed evidence (PFR2-D4, PFR2-D5, PFR2-D6, PFR2-D7) determines the outcome.

# PFR2-D2 — Experimental Design

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Design principle

Evidence-led, positive-only. The null hypothesis (Pathfinder influences nothing) is retained unless an executed differential meets a commission pass condition. Every claim in PFR2-D4..D8 traces to an executed leg captured verbatim. No production code was modified; the battery is script-only (`scripts-pfr2/build-estate.sh`, `scripts-pfr2/exercise.sh`) over the realised Pathfinder binary of record.

## 2. Fixture substitution justification (mandatory disclosure)

The commission mandates reuse of EX-CONF, EX-EXCH, EX-LENS-101, EX-SUN and FX-A..FX-F where possible, and requires justification for substitutes. The design reuses the **EX-SUN heritage fixtures** as the sole content basis: every estate record is built from the certified positive-conformance fixture set through the certified `lattice persist` mechanism (the estate-creation mechanism of record; no `seed` command exists in the runtime). No fixture was regenerated, recreated or substituted in content. The estates themselves are fresh `/tmp`-volatile copies rebuilt per run from those fixtures — a build-time operation, not a fixture substitution — because the differential harness requires pristine estate copies per leg (declared discovery-record identity collisions fail closed, PF-E109 discipline). EX-CONF, EX-EXCH, EX-LENS-101 and FX-A..FX-F exercise surfaces (registry, exchange, lens, mutation, conditioning) outside the discovery-understanding chain under test; they are not executable substitutes for a discovery estate and were not invoked.

## 3. Estate conditions (built by `scripts-pfr2/build-estate.sh`)

| Estate | Composition (post-build count) | Variable vs base |
|---|---|---|
| `/tmp/pfr2-estate` (base) | FA-ASSERTION 4 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 (Accepted Supports heat↔orbit) | — (control) |
| `/tmp/pfr2-estate-reduced` | FA-ASSERTION 3 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 | minus asrt-flow-001 (corpus membership) |
| `/tmp/pfr2-estate-tension` | FA-ASSERTION 4 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 7 · FB-GOVERNANCE-RECORDS 1 | Synaptic-derived artefacts only: trusted Causes 0.90 (AutoAccept), trusted Does-Not-Cause (EscalationRequired), 1 logical contradiction entity; **zero FA-ASSERTION change** |
| `/tmp/pfr2-estate-denial` | FA-ASSERTION 5 · FA-LENS 1 · FA-PERSPECTIVE 1 · FA-RELATIONSHIP 1 | plus asrt-mesh-001, `Visibility Classification: Mesh` ⇒ fail-closed B-7 denial at access (ADR-0136 D-5) |

## 4. Arms and instrument

The sanctioned Pathfinder differential harness is the instrument of record (AC-PFR-9/13 provenance):

| Arm | Kind | Posture |
|---|---|---|
| PF-DI1 | discovery (blind) | scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; discovery behaviour never consulted |
| PF-DI2 | discovery (enabled) | governed DM-1 chain (governance filter → visibility gate → collection → discovery → designation → resolution) over FA-ASSERTION; discovery record persisted |
| PF-RI1 | relationship (blind) | same enumeration, relationship behaviour never consulted |
| PF-RI2 | relationship (aware) | blind set widened by exactly one hop over admissible FA-RELATIONSHIP records, every expansion/rejection disclosed |

Candidate digest discipline: SHA-256 over canonical Class/ID candidate lines in canonical sorted order. Declared discovery identities (`pfr2-di-001`, `pfr2-ri-001`) — never defaulted — for replay byte-identity.

## 5. Leg plan (all legs captured verbatim into `/tmp/pfr2-ev/`)

| Leg | Purpose | Commission evidence leg |
|---|---|---|
| 01 | Discovery differential, base estate (PF-DI1 vs PF-DI2), understanding formed per arm | E1 |
| 02 | Relationship differential, base estate (PF-RI1 vs PF-RI2), expansion-additions disclosed | E1 (mechanism probe, PFR2-I5) |
| 03 | Same discovery differential over the tension estate (identical declared inputs) | E5 (dynamic), E1 |
| 04, 05 | Replay executions over pristine copies, byte-identical declared inputs | E4 |
| 06 | Understand, base, 4-id evidence (sensitivity anchor) | E2 control |
| 06b | Understand, base, 3-id evidence (corpus-isolation anchor) | E2 control |
| 07 | Understand, reduced estate, identical 3-id evidence | E2 control |
| 08, 09 | Synthesis over tension estate, default vs `-tension` disclosure | E5 (disclosure invariance) |
| 10 | Estate-write accounting around the differential and understand executions | AC-CFPFR2-1 support |
| 11 | Static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder` for the tension token, with positive and negative pattern self-tests | E5 (structural) |
| 12 | Discovery differential over the denial estate (Mesh-reserved assertion; fail-closed B-7) | E1 boundary condition |
| 13 | Attribution probe: materialised request render, base vs tension estate, identical declared evidence | E3 |

## 6. Validity discipline

- **Within-run comparisons only.** Estate builds are not byte-deterministic across builds (`persist` embeds timestamps; relationship content digests differ between build runs). All differential, replay and attribution comparisons in this commission are within-run. Cross-run digest comparison is invalid and was not relied upon.
- **Capture headers stripped before content diffing.** The `=== name ===` first line always differs between legs; all harness verdicts strip it before diffing.
- **Fresh estate copies per leg.** Discovery-record identity collisions fail closed; no leg re-runs an enabled arm against an estate already holding that record identity.
- **Grep pattern self-tested.** The tension-token pattern `(^|[^a-zA-Z])tension([^a-zA-Z]|$)` carries a positive control (fires on standalone `tension`/`TENSION`) and a negative control (does not fire on `extension`, `tensionful`, `tensionless`, `detensioned`).
- **No `/tmp` persistence claims.** Evidence is embedded verbatim into the deliverable set of record; `/tmp` is volatile.

## 7. Instrument verification

`go build ./...` green over the realised runtime of record; the binary executed is `/tmp/pfr2-lattice`, built from the unmodified working tree containing the realised Synaptic, Tension and Synthesis packages (I05/TI-era state). The commission authorises no production-code changes; none were made.

# PFR2-D3 — Isolation Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Variable isolation per leg

For each executed leg: what was held constant, what was altered, and which service could in principle have caused any observed delta.

| Leg | Held constant | Altered | Possible delta-causing service | Observed candidate delta | Observed understanding delta |
|---|---|---|---|---|---|
| 01 | declared inputs, perspective, lenses, question, confidence, estate | arm posture only (PF-DI1 blind vs PF-DI2 governed chain) | Discovery (the only declared variable) | NONE — byte-identical `9f3ae5b3…` | NONE — identical result/document/materialised digests |
| 02 | declared inputs, estate | arm posture (PF-RI1 blind vs PF-RI2 one-hop expansion) | Relationship interpretation / expansion | NONE — `9f3ae5b3…`; expansion additions: 0 | (not the EI-2 surface; mechanism probe) |
| 03 | declared inputs identical to leg 01 | estate only (base → tension estate) | Synaptic artefacts (accepted rung, contradiction entity), tension disclosure, DP-2 dereference | NONE — byte-matches leg 01 | PRESENT — result digests `3747dfa7…` → `578830f3…` (fully attributed, leg 13) |
| 04/05 | everything vs leg 01 | nothing (replay over pristine copies) | none | NONE — byte-identical to leg 01 (headers stripped) | NONE |
| 06 vs 07 | perspective, lenses, question, 3-id evidence shared | evidence-set membership (4-id vs 3-id) | formation inputs only | n/a | PRESENT — instrument sensitivity control holds |
| 06b vs 07 | declared evidence (identical 3-id), question, perspective | estate corpus membership (asrt-flow-001 present/absent) | corpus dereference | n/a | NONE — content-identical (headers stripped) |
| 08 vs 09 | estate, request, everything else | `-tension` disclosure flag | tension disclosure (advisory) | n/a | NONE after TENSION CONTEXT strip — byte-identical |
| 12 | declared inputs, denial estate | arm posture | governance visibility (B-7 fail-closed) | NONE — parity, `9f3ae5b3…` both arms | NONE — criterion-identical |
| 13 | declared evidence (identical 4-id) | estate (base vs tension) | dereference-by-effect projection | n/a | PRESENT — attributed to DP-2 relationship projection |

## 2. Attribution matrix for the single observed cross-estate understanding divergence

The only understanding divergence observed anywhere in the battery that was not a designed input change is leg 01 (base) vs leg 03 (tension estate). Its attribution:

| Candidate cause | Evidence | Verdict |
|---|---|---|
| Discovery selection/filtering/expansion/exclusion | Leg 03 candidate digests byte-match leg 01 (`9f3ae5b3…`); leg 02 expansion additions 0; leg 12 denial parity | **EXCLUDED** — discovery formed identical candidate sets under both estates |
| Tension in the discovery chain | Leg 11 static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder`: no matches (positive + negative controls hold) | **EXCLUDED** — structurally absent |
| Tension altering formation behaviour | Leg 08 vs 09 byte-identical after TENSION CONTEXT strip; TI battery TIT-15..TIT-23 already proven | **EXCLUDED** — advisory disclosure only |
| Governance / visibility behaviour | Leg 12: B-7 denial parity, criterion-identical arms; leg 01/03 governance filter admitted 4 of 4 both arms | **EXCLUDED** |
| RegistryHub / meaning | Estate assertions identical (FA-ASSERTION unchanged in tension estate, verified in build counts) | **EXCLUDED** |
| DP-2 dereference-by-effect projection (Synaptic relationship channel, IMPLEMENTATION-04 Relationship Influence) | Leg 13: manifest base `4 assertion blocks, 1 relationship blocks` vs tension `4 assertion blocks, 7 relationship blocks`, declared corpus identical (4 declared corpus references); DP-2 disclosure lines name each projected FA-RELATIONSHIP | **ATTRIBUTED — sole cause** |

## 3. Structural isolation findings (code of record, `internal/pathfinder/arms.go`)

| Finding | Code basis | Consequence for EI-1 |
|---|---|---|
| PF-DI1 and PF-DI2 selection semantics are criterion-identical by construction | `DiscoveryBlindArm` = `blindCandidates` (enumerate FA-ASSERTION + B-7 at access); `DiscoveryEnabledArm` = governed DM-1 chain over the same class whose results are re-evaluated through the same B-7 at access | The candidate differential is unreachable except through fail-closed events (denials). Leg 12 executed exactly that boundary condition: parity held. |
| PF-RI2 one-hop expansion is structurally incapable of adding candidates | Expansion destinations must exist, be admissible FA-RELATIONSHIP records, and be visible at access (B-7); the blind arm already enumerates **all** visible FA-ASSERTION, so every visible expansion destination is already a blind candidate | Executed confirmation, leg 02: `one-hop expansion additions: 0`. |

## 4. Service isolation summary (PFR2-I3)

| Service | Could it explain the observed deltas? | Disposition |
|---|---|---|
| RegistryHub | No — meaning records identical across compared estates | Exonerated |
| Synaptic | Only via the pre-existing, proven Relationship Influence channel (DP-2 projection of FA-RELATIONSHIP records into declared evidence) — leg 13 | Attributed (not discovery) |
| Synthesis | No — formation behaviour byte-invariant under tension disclosure (legs 08/09); sensitive only to declared formation inputs (legs 06/07) | Exonerated |
| Tension | No — structurally absent from the discovery chain (leg 11); advisory-only at formation (legs 08/09) | Exonerated |
| Governance | No — filter and B-7 behaviour criterion-identical across arms and estates (legs 01, 03, 12) | Exonerated |
| **Discovery (Pathfinder)** | The declared variable in every EI-1 leg; produced **no** candidate differential under any tested condition | **Null retained** |

# PFR2-D4 — Discovery Differential Evidence (EI-1)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

EI-1 (Discovery Differential): hold knowledge, relationships, tension, the understanding request and perspective constant; alter only the Discovery Output. Pass condition: a different discovered candidate set. Failure condition: identical candidate set. The null hypothesis is retained on failure.

## 2. Leg 01 — discovery differential over the base estate (the primary EI-1 execution)

Declared inputs identical across arms; the arm posture (blind vs governed discovery chain) is the only declared variable.

```text
=== 01-differential-discovery-base (verbatim excerpt) ===
declared differential identity: pfr2-di-001 (never defaulted — replay byte-identity)
declared inputs (identical across arms; the candidate set is the only variable): perspective fa-perspective-001 · lenses fa-lens-001 · question "What does the estate assert about heat?" · confidence basis 0.90

— ARM PF-DI1 (discovery blind)
arm posture: arm posture: scoped enumeration + visibility evaluation (B-7) over FA-ASSERTION; discovery behaviour never consulted
  enumerated: 4
candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a

— ARM PF-DI2 (discovery enabled)
arm posture: arm posture: governed DM-1 chain (governance filter, visibility gate, collection, discovery, designation, resolution) over FA-ASSERTION — the discovery-enabled arm of record
  STAGE GOVERNANCE-FILTER — in 4, out 4
    governance filter admitted 4 of 4 enumerated candidates; 0 visibility denials counted content-free
  STAGE COLLECTION-FILTER — in 4, out 4
    collection filter retained 4 candidates
  STAGE DISCOVERY — in 4, out 4
    discovery record FD-DISCOVERY-RESULT-RECORDS/pfr2-di-001 (enumerated 4, evaluated 4, results 4, visibility denials 0)
  STAGE RANKED-CANDIDATES — in 4, out 4
    candidate FA-ASSERTION/asrt-flow-001
    candidate FA-ASSERTION/asrt-heat-001
    candidate FA-ASSERTION/asrt-orbit-001
    candidate FA-ASSERTION/asrt-sun-001
  NARROWING: enumerated 4 > governed 4 > collected 4 > discovered 4 > designated 4 > resolved 4 (monotonic true)
candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

The governed chain executed its full DM-1 pipeline end-to-end — governance filter, visibility gate, collection, discovery, designation, resolution — and admitted the identical candidate set. The narrowing trace is monotonic-true with zero losses at every stage.

## 3. Leg 02 — relationship differential (expansion mechanism probe, PFR2-I5)

```text
=== 02-differential-relationship-base (verbatim excerpt) ===
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
  relationships loaded: 1
  blind candidates: 4; one-hop expansion additions: 0; relationship-aware candidates: 4
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-RI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-RI2 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

PF-RI2 loaded the estate's FA-RELATIONSHIP record, executed the one-hop expansion over it, and disclosed **zero additions**. This is the executed confirmation of the structural finding: expansion destinations must be visible at access, and every visible destination is already a blind candidate (PFR2-D3 §3).

## 4. Leg 03 — the same differential over the tension estate (E1 × E5)

The tension estate differs from base only in Synaptic-derived artefacts (an accepted Causes rung, an escalated Does-Not-Cause assertion, one logical contradiction entity — **zero FA-ASSERTION change**, verified in build counts).

```text
=== 03-differential-discovery-tension (verbatim excerpt) ===
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
```

The candidate digests **byte-match leg 01**: discovery formed the identical candidate set over an estate enriched with accepted relationships, an escalated assertion and a contradiction entity. Discovery behaviour is invariant to the Synaptic artefact delta.

## 5. Leg 12 — denial-parity boundary condition (fail-closed B-7)

The only code path by which the EI-1 legs can diverge, per the criterion-identity construction (PFR2-D3 §3), is a fail-closed visibility event. Leg 12 executes exactly that condition — a Mesh-reserved assertion denied at access — over both arms:

```text
=== 12-differential-discovery-denial (verbatim excerpt) ===
  denied at access (B-7; counted content-free): FA-ASSERTION/asrt-mesh-001
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
    governance filter admitted 4 of 5 enumerated candidates; 1 visibility denials counted content-free
    discovery record FD-DISCOVERY-RESULT-RECORDS/pfr2-di-012 (enumerated 5, evaluated 4, results 4, visibility denials 1)
candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI1 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
PF-DI2 candidate digest: 9f3ae5b319567d08e0dd5fb821aebc42cf763cf7b9098a93bd56dd486550b75a
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
```

Both arms denied the same record through the same fail-closed discipline and formed the identical 4-candidate set. Under denial conditions the arms remain criterion-identical.

## 6. Harness classification lines (self-computed from executed arms)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== DISCOVERY DIFFERENTIAL (E1): leg01 evidence classes ===
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
=== DENIAL PARITY: leg12 (Mesh-reserved assertion, fail-closed B-7) ===
classification: NO DIFFERENTIAL OBSERVED — the arms formed identical candidate sets (evidence-backed: computed from the executed arms only)
DISCOVERY influence: NOT ESTABLISHED — no differential observed in either evidence class; influence is neither asserted nor assumed (AC-PFR-13)
```

## 7. EI-1 verdict

**EI-1 failure condition observed** in every tested estate condition — base, tension-enriched, and denial boundary — with the expansion mechanism separately probed (zero additions). No candidate differential exists in the realised Pathfinder behaviour of record. Per the commission standard, this alone retains the null hypothesis; EI-2 is assessed in PFR2-D5 for completeness.

## 8. Non-evidence discipline audit

No claim in this deliverable rests on NE-1 (ordering — digests are canonical-sorted and identical), NE-2 (metadata — stage counts disclosed verbatim, never counted), NE-3 (quantity — counts identical anyway), or NE-4 (tension consumption — structurally excluded, PFR2-D3).

# PFR2-D5 — Understanding Differential Evidence (EI-2)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

EI-2 (Understanding Differential): hold knowledge, relationships, tension and prompt materialisation constant; alter only the Discovery Output. Pass condition: understanding divergence caused by discovery. Failure condition: understanding unchanged.

## 2. Leg 01 — understanding per arm (primary EI-2 execution)

```text
=== 01-differential-discovery-base (verbatim excerpt) ===
— UNDERSTANDING (arm PF-DI1)
working set digest: 12131334d17ec22f41b5af1d90f1ba687def4508124213c6082efff5a1ac6528
result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
document digest: 063e7044cc8558186b9bcd5777fb10941a04e1162d7f1d2a3a5761872d46f467
materialised request digest: cf2cbeb9de60aa5c35c749042f368479524552ef535a9d905ac990ebb507833b

— UNDERSTANDING (arm PF-DI2)
working set digest: 12131334d17ec22f41b5af1d90f1ba687def4508124213c6082efff5a1ac6528
result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
document digest: 063e7044cc8558186b9bcd5777fb10941a04e1162d7f1d2a3a5761872d46f467
materialised request digest: cf2cbeb9de60aa5c35c749042f368479524552ef535a9d905ac990ebb507833b
```

Both arms — blind enumeration and the full governed discovery chain — produced byte-identical understanding results. With the EI-1 candidate differential already absent (PFR2-D4), the EI-2 pass condition is unreachable in this configuration: identical candidates feeding identical formation produce identical understanding.

## 3. EI-2 is nonetheless tested to exhaustion — the only cross-estate divergence, attributed

The battery did not stop at the unreachable pass condition. The only understanding divergence observed anywhere that was not a designed formation-input change is leg 01 (base estate) vs leg 03 (tension estate):

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== TENSION INDEPENDENCE (E5 dynamic): leg01 vs leg03 (capture headers stripped) ===
DIFFERENTIAL PRESENT — every delta line below is attributed in leg 13 (DP-2 dereference-by-effect over FA-RELATIONSHIP records; discovery candidates identical)
< result digest: 3747dfa7941a416f72c3263455f3d6da82faa2fa08edb07f7a9f569aebdbc938
> result digest: 578830f398913994cf494111d8764261cb861992d002f43072d325969451c1f9
```

Critically, the candidate digests byte-match (`9f3ae5b3…` both estates — PFR2-D4 §4), so **discovery is already exonerated before attribution begins**: the divergence cannot have flowed through the discovery output. Leg 13 identifies the actual mechanism.

## 4. Leg 13 — attribution probe: materialised request, base vs tension estate, identical declared evidence

```text
=== 13a-materialised-base-render.txt / 13b-materialised-tension-render.txt (verbatim excerpts) ===
base:    Manifest digest: 0508842a959675ef159c75f982ca3d3067d159022da0d42e25d0f2df38fba654 (4 assertion blocks, 1 relationship blocks, 0 exclusions, over 4 declared corpus references)
base:    result-digest: e41224df3026db70209362b438c3bfa8c4f86ec215ea760ccc8d57a3c3d816a2
tension: Manifest digest: 34dca94db9799fb3714dcaebdb16a1e481985fd1ad29706da194331f2033dc22 (4 assertion blocks, 7 relationship blocks, 0 exclusions, over 4 declared corpus references)
tension: result-digest: 446874e0c86c9cdf7657d345c0901c5100767c7e1afe6469a46131d773f7787c
```

Both renders declare the identical corpus references (4 declared corpus references, 0 exclusions in both). The full divergence mechanism:

```text
=== 13-attribution.txt (verbatim excerpt) ===
87a88,141
>     FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd
>         Type: Causes
>         Direction: FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (derived from the declared participant order — first participant to second; the contract carries no direction field, disclosed per IMPLEMENTATION-04)
>         Acceptance state: Accepted
>         Confidence: 0.90
>     FA-RELATIONSHIP/rel-con-3ccff075240ffd0c
>         Type: Contradicts
>         Acceptance state: Proposed
>         Confidence: 0.80
>         Strength: surfaced
219a364,369
>     - 'DP-2 dereference-by-effect: relationship FA-RELATIONSHIP/rel-act-b8b6c381ac78e0bd projects because both declared participants resolve within the declared corpus — type "Causes", derived direction FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (the contract carries no direction field; the derivation is disclosed), acceptance state "Accepted", confidence "0.90", strength "strong"'
>     - 'DP-2 dereference-by-effect: relationship FA-RELATIONSHIP/rel-con-3ccff075240ffd0c projects because both declared participants resolve within the declared corpus — type "Contradicts", derived direction FA-ASSERTION/asrt-sun-001 -> FA-ASSERTION/asrt-heat-001 (the contract carries no direction field; the derivation is disclosed), acceptance state "Proposed", confidence "0.80", strength "surfaced"'
```

**Attribution complete:** the entire cross-estate divergence is the DP-2 dereference-by-effect projection of the tension estate's seven FA-RELATIONSHIP records (versus base's one) into the declared evidence — the pre-existing, separately proven IMPLEMENTATION-04 Relationship Influence channel operating through Synaptic. Discovery played no part: candidates were identical, and the divergence enters through evidence dereference, not discovery output. This simultaneously discharges EI-3 attribution for the only observed divergence.

## 5. Instrument sensitivity controls (the battery can detect differences)

A null result is only meaningful if the instrument demonstrably detects differences. Two controls:

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== INSTRUMENT SENSITIVITY: leg06b vs leg07 (identical evidence, differing corpus) ===
CONTENT-IDENTICAL (headers stripped) — understanding is insensitive to unreferenced corpus membership:
  the corpus delta (asrt-flow-001 present/absent) enters understanding only via declared-evidence dereference
  (DP-2), consistent with the leg-13 attribution mechanism. Not a control failure:
--- leg06 vs leg07 (evidence-set change):
DIFFERENT (headers stripped) — evidence-set membership changes understanding formation (primary instrument-sensitivity control holds)
```

- **Primary control holds:** changing evidence-set membership (4-id vs 3-id) changes the understanding result (leg 06 vs 07, 22 content delta lines). The instrument is sensitive.
- **Corpus-membership finding (informative, not a failure):** with identical declared evidence, base vs reduced estate produce content-identical understanding (leg 06b vs 07). Corpus membership outside the declared evidence does not enter formation — it enters only through dereference of declared evidence, which is precisely the leg-13 attribution mechanism. This strengthens the causal model: the dereference channel is the *only* route by which estate composition affects understanding.

## 6. Tension disclosure invariance (E5, formation surface of record)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== TENSION DISCLOSURE INVARIANCE: leg08 vs leg09 (TENSION CONTEXT stripped, capture headers stripped) ===
BYTE-IDENTICAL after TENSION CONTEXT strip — disclosure is the ONLY delta
```

The disclosed block (leg 09 verbatim):

```text
TENSION CONTEXT (advisory disclosure — informational only, never a decision input; ADR-0160 / TI-5A / TDI-PD-5)
scope: fa-assertion|asrt-heat-001->fa-assertion|asrt-sun-001
assessment: HIGH
driver: contradiction
driver: support-opposition-balance
advisory status: informational only
estate writes: none — the Synthesis Service wrote nothing to the estate (TD-SYN-5; ENG-4/ENG-5: persistence is Lattice's, preservation Iceberg's)
```

Tension disclosure appears in materialisation and alters nothing else — consistent with the ratified advisory doctrine and with the dispositive statement that tension consumption is integration, not influence (NE-4).

## 7. EI-2 verdict

**EI-2 pass condition not met for Discovery.** Identical discovery output produced identical understanding in every same-estate comparison; the sole cross-estate divergence is fully attributed to the DP-2 relationship-dereference channel, not to discovery. Understanding formation is sensitive to its declared inputs (control holds) and insensitive to unreferenced corpus membership and to tension disclosure.

## 8. Non-evidence discipline audit

No claim rests on NE-1..NE-4. The attribution rests on executed dereference evidence (leg 13), not on ordering, metadata, quantity, or tension-consumption observations.

# PFR2-D6 — Replay Assessment (E4)

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

PFR2-E4: equivalent discovery state must produce equivalent outcomes. The commission inherits the established replay doctrine of the runtime (R1 deterministic recompute; witnessed disclosure; acceptable variance = none for score/band/identity under equivalent inputs).

## 2. Execution

Legs 04 and 05 re-execute the leg-01 discovery differential over pristine estate copies with byte-identical declared inputs (declared identity `pfr2-di-001`, never defaulted; fresh estate copies because discovery-record identity collisions fail closed, PF-E109 discipline).

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== REPLAY DETERMINISM (E4): leg01 vs leg04 vs leg05 (capture headers stripped) ===
BYTE-IDENTICAL — replay reproducibility holds (R1 deterministic recompute)
```

Three independent executions over fresh copies of the same estate produced byte-identical capture output modulo the capture header: the full governed DM-1 chain trace, the candidate set, the candidate digest, and the per-arm understanding digests.

## 3. Validity boundaries disclosed

- **Within-run discipline.** Estate builds are not byte-deterministic across builds (`persist` embeds timestamps into record content, so relationship content digests differ between build runs). All comparisons in this commission — differential, replay, attribution — are within-run, comparing executions over copies of the *same* build. Cross-build digest comparison is invalid and was not performed or relied upon. Within a build, the replay evidence above is exact.
- **Declared identities.** The differential identity is declared verbatim (`pfr2-di-001`); re-execution against an estate already holding that discovery record fails closed rather than defaulting — the replay model is recompute-over-equivalent-state, not record-replay.

## 4. Interaction with the determination

E4 holds for the discovery surface exactly as it holds for the tension primitive (TIT-3 replay consistency) and synthesis materialisation. Replayability of the whole chain — discovery, dereference, formation — is preserved, which means any *future* discovery influence, if one were ever introduced, would itself be replay-verifiable under the same discipline. The null determination is therefore not an artefact of nondeterminism: equivalent states provably produce equivalent outcomes.

## 5. E4 verdict

**DISCHARGED.** Replay reproducibility holds with byte-identity over equivalent estate copies; the acceptable-variance posture (none) is preserved.

# PFR2-D7 — Alternative Explanations Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Requirement

CFPFR2-AC3: alternative causes for every observed behavioural change must be excluded before the determination is issued. This deliverable reviews every candidate alternative explanation for the two observable phenomena of the battery: (a) the absence of discovery differentials, and (b) the single cross-estate understanding divergence (leg 01 vs leg 03).

## 2. Alternative-explanation register

| # | Alternative explanation | Evidence brought to bear | Verdict |
|---|---|---|---|
| AE-1 | *The differential harness cannot detect differences* (insensitive instrument) | Leg 06 vs 07: evidence-set membership change produces a 22-content-line understanding difference; harness classifications are computed from executed arms, not asserted | **EXCLUDED** — instrument sensitivity demonstrated |
| AE-2 | *The observed cross-estate divergence was caused by discovery* | Leg 03 candidate digests byte-match leg 01 (`9f3ae5b3…`); divergence enters through materialised evidence, not candidates (leg 13: manifest 1→7 relationship blocks over identical declared corpus) | **EXCLUDED** — discovery exonerated before attribution |
| AE-3 | *Tension caused the divergence* (discovery or formation consumed tension) | Leg 11: static grep over `internal/discovery`, `internal/addressing`, `internal/pathfinder` — no matches, with positive control (fires on standalone `tension`/`TENSION`) and negative control (does not fire on `extension`, `tensionful`, `tensionless`, `detensioned`); legs 08/09: formation byte-identical after TENSION CONTEXT strip | **EXCLUDED** — structurally absent from the chain; advisory-only at formation |
| AE-4 | *Governance behaviour differed across estates* | Legs 01/03: governance filter admitted 4 of 4 in both estates; leg 12: B-7 denial parity under fail-closed conditions, criterion-identical arms | **EXCLUDED** |
| AE-5 | *Synaptic relationship records legitimately caused the divergence* (not an alternative to exclude but the actual cause) | Leg 13: DP-2 dereference-by-effect disclosure lines name each projected FA-RELATIONSHIP and its derivation; IMPLEMENTATION-04 Relationship Influence is the pre-existing, separately proven channel | **ATTRIBUTED** — sole cause, consistent with ratified doctrine |
| AE-6 | *Estate nondeterminism caused the divergence* (build timestamps) | Within-run discipline enforced throughout; replay legs 04/05 byte-identical over same-build copies; cross-build comparison never performed | **EXCLUDED** as an explanation of any within-run delta |
| AE-7 | *Ordering/metadata/quantity differences masked or mimicked influence* (NE-1..NE-3) | Candidate digests are canonical-sorted SHA-256 over Class/ID lines and are byte-identical wherever reported; stage counts disclosed verbatim and never counted as evidence | **EXCLUDED** — no claim rests on non-evidence classes |
| AE-8 | *Discovery consumed tension, so tension-independence is circular* (NE-4) | Leg 11 structural absence; TIT-15..TIT-23 advisory-integrity battery from TENSION-IMPLEMENTATION-01 | **EXCLUDED** — integration of tension into discovery does not exist at any level |
| AE-9 | *The tension-estate delta is an unfair comparison* (estates differ in more than tension) | Build counts: tension estate differs from base in FA-RELATIONSHIP count (1→7) and one FB-GOVERNANCE-RECORDS, with **FA-ASSERTION unchanged**; leg 13 attributes the delta specifically to the relationship records, not to the governance record | **EXCLUDED** — the delta is precisely accounted for, record-by-record |

## 3. Leg 11 verbatim (the structural tension-exclusion evidence)

```text
=== 11-grep-tension.txt (verbatim) ===
=== grep -rinE "(^|[^a-zA-Z])tension([^a-zA-Z]|$)" internal/discovery internal/addressing internal/pathfinder ===
(no matches — structurally clean; the boundary character class excludes substrings such as "extension")
exit=0
--- pattern self-test (positive control on a scratch file):
1:extension tension ex-tension TENSION tensionful
--- pattern self-test (negative control: no standalone tension token):
(no matches — negative control holds: substring/affixed forms excluded)
```

## 4. Estate-write accounting (no hidden state effects)

```text
=== 00-analysis.txt (verbatim excerpt) ===
=== estate-write accounting (differential, before) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
=== estate-write accounting (differential, after) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
  FD-DISCOVERY-RESULT-RECORDS: 1
=== estate-write accounting (understand, before) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
=== estate-write accounting (understand, after) ===
  FA-ASSERTION: 4
  FA-LENS: 1
  FA-PERSPECTIVE: 1
  FA-RELATIONSHIP: 1
```

The differential writes exactly one discovery-result record (its governed evidence of record); understanding writes nothing. No hidden estate mutation could have manufactured or masked a differential.

## 5. Residual scope limits

- The evidence covers the realised Pathfinder behaviour of record over the EX-SUN-heritage estate conditions (base, tension-enriched, denial boundary) and the sanctioned differential harness. It does not prove the non-existence of discovery influence under runtime conditions outside the tested estate space (e.g., future discovery semantics introduced by unissued commissions).
- The structural criterion-identity finding (PFR2-D3 §3) means the *current* code construction cannot produce a candidate differential except through fail-closed events; leg 12 demonstrates parity holds even there.

## 6. Verdict

All alternative explanations are excluded or attributed. The single behavioural divergence of the battery has a complete, evidence-backed causal account (DP-2 relationship projection); no observed or absent behaviour requires discovery influence to explain.

# PFR2-D8 — Operational Determination

> Commission: AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-INVESTIGATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-CF-PFR-2-DISPOSITION-01)

## 1. Determination

```text
Outcome A — DISCOVERY INFLUENCE: NOT ESTABLISHED (existing programme record retained)
```

The binding null hypothesis — **Pathfinder influences nothing** — is retained on executed evidence. No elevation to PARTIALLY ESTABLISHED or OPERATIONALLY PROVEN is warranted on the evidence of record.

## 2. Evidence standard discharge

| Standard | Result | Evidence |
|---|---|---|
| EI-1 Discovery Differential | **FAILURE CONDITION OBSERVED** — identical candidate sets in every tested estate condition (base, tension-enriched, denial boundary); expansion additions 0 | PFR2-D4 (legs 01, 02, 03, 12) |
| EI-2 Understanding Differential | **FAILURE CONDITION OBSERVED** for discovery — byte-identical understanding across arms; the sole cross-estate divergence fully attributed to the DP-2 relationship-dereference channel, not discovery | PFR2-D5 (legs 01, 03, 06, 06b, 07, 08, 09, 13) |
| EI-3 Attribution Isolation | **DISCHARGED** — every candidate alternative cause excluded or attributed; the single observed divergence has a complete causal account (Synaptic relationship projection via DP-2, the pre-existing IMPLEMENTATION-04 Relationship Influence channel) | PFR2-D3, PFR2-D7 |
| PFR2-E4 Replay Reproducibility | **DISCHARGED** — three executions over equivalent estate copies byte-identical (headers stripped); acceptable variance = none | PFR2-D6 (legs 04, 05) |
| PFR2-E5 Tension Independence | **DISCHARGED** — tension structurally absent from the discovery chain (static grep with positive and negative controls); formation byte-invariant under tension disclosure | PFR2-D7 (legs 08, 09, 11); consistent with TIT-15..TIT-23 |

## 3. Structural findings of record (stronger than the observational null)

The null is not merely unobserved — in the realised behaviour of record it is **structurally determined**:

1. **PF-DI1/PF-DI2 are criterion-identical by construction.** The blind arm enumerates FA-ASSERTION with B-7 evaluation at access; the enabled arm runs the governed DM-1 chain over the same class and re-evaluates its results through the same B-7 discipline. A candidate differential is reachable only through fail-closed events; under the executed denial condition (leg 12) the arms remain criterion-identical.
2. **PF-RI2 one-hop expansion cannot add candidates.** Expansion destinations must exist, be admissible, and be visible at access — and every visible destination is already a blind candidate. Executed confirmation: `one-hop expansion additions: 0` (leg 02).
3. **Understanding is reachable by estate composition only through declared-evidence dereference.** The corpus-membership control (leg 06b vs 07, content-identical) demonstrates that unreferenced corpus membership does not enter formation; the dereference channel (DP-2) is the sole route — which is the proven Relationship Influence channel, not Discovery Influence.

## 4. Non-evidence discipline

No acceptance of this determination rests on NE-1 (result ordering), NE-2 (discovery metadata), NE-3 (result quantity), or NE-4 (tension consumption). Where those observables appear in the evidence, they are disclosed verbatim and explicitly not relied upon.

## 5. Scope limits (recorded for future commissions)

- The determination covers the realised Pathfinder behaviour of record under the sanctioned differential harness over the EX-SUN-heritage estate conditions executed in this battery. It does not adjudicate hypothetical future discovery semantics.
- The commission consumed the realised Synaptic, Tension and Synthesis packages as authorised; no production code was modified and no doctrinal boundary was reopened (C-1..C-4 preserved; no governance, LRV, lens, MPV or conditioning changes).

## 6. Acceptance criteria (CFPFR2-AC1..AC5)

| AC | Criterion | Posture | Evidence |
|---|---|---|---|
| CFPFR2-AC1 | Discovery behaviour is isolated | **SATISFIED** | PFR2-D3 isolation matrix; arms differ only in declared posture; estate-write accounting (leg 10) |
| CFPFR2-AC2 | Understanding behaviour is measured | **SATISFIED** | Per-arm understanding digests (legs 01, 03); sensitivity controls (legs 06/06b/07); disclosure invariance (legs 08/09) |
| CFPFR2-AC3 | Alternative causes are excluded | **SATISFIED** | PFR2-D7 register AE-1..AE-9, each excluded or attributed with executed evidence |
| CFPFR2-AC4 | Replay evidence exists | **SATISFIED** | PFR2-D6: legs 01/04/05 byte-identical (headers stripped) |
| CFPFR2-AC5 | A determination is made | **SATISFIED** | This deliverable: Outcome A |

## 7. Programme record statement proposed for Authority ratification

```text
CF-PFR-2 DISCOVERY INFLUENCE: NOT ESTABLISHED — RETAINED ON EXECUTED EVIDENCE.

The realised Pathfinder behaviour of record forms criterion-identical candidate
sets under blind and governed postures across all tested estate conditions,
produces byte-identical understanding across arms, is replay-deterministic with
zero acceptable variance, and is structurally isolated from the tension
primitive. The only observed cross-estate understanding divergence is fully
attributed to the DP-2 dereference-by-effect projection of Synaptic relationship
records — the already-proven Relationship Influence channel — and not to
discovery. Discovery Influence is neither asserted nor assumed.
```

## 8. Carry-forward effect

With this determination, CF-PFR-2 remains the standing programme record:

```text
Discovery Influence: NOT ESTABLISHED
```

The commission recommends no programme action beyond retaining the record. Should a future commission alter discovery semantics (selection, filtering, expansion, exclusion), the differential harness, replay discipline and isolation methodology established here are directly reusable as the regression battery for re-assessment.
