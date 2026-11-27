# ECOS-F:8:7 — D-6 Successor Dependency Matrix

> Work unit: **ECOS-F:8:7** — Registry Seam Resolution & Trust Consumption.
> Commission: **AUTHORITY-ECOS-F-8-7-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-7-commission-authority-act.md`). Date: 2026-11-27.
>
> **INTEGRATION RECORD — SPECIFICATION ONLY.** This deliverable produces
> the formal dependency bridge from the integrated substrate into the
> tranche's closure-critical sequence (:8:5 Deterministic Replay; :8:6
> Engram Boundaries), per commission §8 (L314–368). It implements no
> code, creates no discovery, execution, Engram or replay runtime or
> capability, persists no trust state, amends no doctrine, and alters no
> replay obligation or Engram Boundary rule (commission §6). Every
> dependency stated here is a **consumption obligation on the successor**,
> mapped from consumed doctrine — not new doctrine. Semantic-only
> specification: no serialisation format is adopted (ADR-0157 D-11; routed
> concern RC-3, :8:1 D-8).

---

## 1. Commission question answered

Commission §8 (L314–368): dependency mappings **DP-5-1..DP-5-5** (into
ECOS-F:8:5 Deterministic Replay) and **DP-6-1..DP-6-5** (into ECOS-F:8:6
Engram Boundaries). Serves S-5 and S-6 (commission §9, L390–396) and the
successor direction (§10, L406–420: successor commissions "shall consume
the dependency mappings established under D-6").

## 2. Dependencies into ECOS-F:8:5 — Deterministic Replay

### DP-5-1 — Replay inputs requiring Registry Seam resolution

| ID | Replay input | Why seam resolution is required | Consumed trace |
|---|---|---|---|
| DP-5-1-a | Every deterministic, deterministic-in-intent reference carried by the replayed artefact (INV-8-20 references) | A persisted reference is a name, not a resolution; at replay's use points it must resolve through the seam under **the same pinned revision** the original consultation used | `register.yaml` L420–425, L461–464; `seam.go` L57; INV-8-20 |
| DP-5-1-b | Resolution outcomes consumed during the original production (Class/Regime/Revision conditions) | Replay must re-derive, never restate, resolution: the outcome is a condition, not a record — so replay re-resolves and compares conditions | `seam.go` L139–143 ("persists nothing"); INV-8-21 (inputs are provenance/digest, never outcomes) |
| DP-5-1-c | The register source itself at **Revision 14** | Replay of any resolution-bearing path consults the pinned revision; a non-14 source is a construction refusal, hence a replay refusal | `seam.go` L54–57, L190–193; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 |

Obligation on :8:5: replay demonstrations must exercise resolution-bearing
paths against the pinned revision and must not introduce any persisted
locator or cached resolution state (AC-8-7-2 continuity).

### DP-5-2 — Replay inputs requiring provenance carriage

| ID | Replay input | Carriage requirement | Consumed trace |
|---|---|---|---|
| DP-5-2-a | PR-3 (inputs) and PR-4 (environment) as carried by the artefact | Fully pinned: "every replay-required input is carried as provenance (PR-3/PR-4) or canonical digest; no unpinned ambient input exists" — INV-8-21 | :8:1 D-6 I-E; :8:4 D-2 |
| DP-5-2-b | PR-2 (construction lineage) | Establishes what deterministic production is being re-executed; required for byte-identity comparison semantics | INV-8-22; :8:4 D-2 |
| DP-5-2-c | PR-1..PR-6 completeness generally | Replay of the trust-bearing path requires the chain to be answerable at replay-time use points (evaluability, not trust) | ADR-0157 D-5 floor L319–343; D-2 §4 (pre-use phase) |
| DP-5-2-d | CR-5 append-only lineage | Replay must not rewrite provenance to make re-execution succeed | CR-5; :8:4 D-3 |

Obligation on :8:5: replay inputs are exactly the pinned carriage set;
any unpinable input fails closed (DP-5-4).

### DP-5-3 — Replay interaction with trust-at-use

| Determination | Content | Consumed trace |
|---|---|---|
| **Re-evaluation, never verdict replay** | Replay re-runs Layer B at each **replay-time use point**, from the D-3 inputs reconstructed in the replay context. Cached verdicts from the original run are not replay inputs and cannot exist as inputs (they were discarded) | D-2 §4 (post-use discard); INV-8-27; INV-8-21 |
| **No governance effect** | "Replay produces no governance effect and never converts a replayed artefact into an Engram; replay is an Understanding concern only" — INV-8-25 | :8:1 D-6 I-E; :8:0 D-7 §4 |
| **Trust-state-free replay** | Replay creates, carries and persists no trust state, exactly as production does; the replayed run's verdicts are conditions discarded at each replay use point | INV-8-26/8-28; commission §6 (no trust-state persistence, no propagation) |
| **Determinism boundary** | Replay determinism (INV-8-22 byte-identity) covers the artefact, its provenance chain structure and identity semantics. Layer-B *verdicts* are not artefact content and are not part of the byte-identity surface; Layer-B *evaluability* (complete answerable provenance) is | INV-8-22; ADR-0157 D-5 (evaluability vs trust) |

Obligation on :8:5: replay demonstrations must show evaluation occurring
at replay-time use points with verdicts discarded — never a replayed
verdict, never a trust record (DP-5-4 alignment).

### DP-5-4 — Replay failure obligations

| ID | Obligation | Consumed trace |
|---|---|---|
| DP-5-4-a | A replay that cannot pin a required input **fails closed, typed** — "it never approximates or substitutes inputs" (INV-8-23, FF-9 class) | :8:1 D-6 I-E |
| DP-5-4-b | Resolution failure during replay is **FF-4** at the replay use point — typed, loud, no fallback, no synthesis; replay never relaxes resolution | `seam.go` L108–113; `register.yaml` L465–468; D-1 §5 |
| DP-5-4-c | Trust evaluation during replay that returns refusal is **FF-10**; unanswerable provenance is **FF-9**; both are conditions-not-records, discarded with the replay use point | ADR-0157 D-8 L438–445; D-2 §7 |
| DP-5-4-d | Ownership precedence applies unchanged in replay: Discovery → Resolution → Trust → Compatibility; earliest applicable layer; classified exactly once | ADR-0157 D-8 L446–451; D-4 §2 |
| DP-5-4-e | A replay refusal never mutates the replayed artefact, its chain, or the register baseline (no "repair-by-replay") | CR-5; INV-8-23; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 |

### DP-5-5 — Evidence required for M6-10

M6-10 is demonstrated in :8:5 (with :8:8), per :8:1 D-7 §1. The evidence
:8:5 must produce, mapped from the integrated substrate:

| ID | M6-10 evidence obligation | Integrated substrate consumed | Trace |
|---|---|---|---|
| DP-5-5-a | Deterministic replay demonstration: re-execution with pinned inputs produces byte-identical artefact (INV-8-22) | Pinned carriage (DP-5-2); deterministic references (INV-8-20) | INV-8-22; M6-2; M6-10 |
| DP-5-5-b | Trace corpus evidence: replay paths cover resolution-bearing references resolved at the pinned revision (M6-7 continuity) | D-1 §4 pathways; DP-5-1 | M6-7 (:8:1 D-7 §1); `seam.go` L57 |
| DP-5-5-c | Trace corpus evidence: trust evaluated at replay-time use points, verdicts discarded, zero trust state across the replay run (M6-8 continuity) | DP-5-3; D-2 §4 | INV-8-25/8-26/8-27 |
| DP-5-5-d | Failure-path evidence: unpinable input → typed fail-closed (INV-8-23); resolution miss → FF-4; refusal → FF-10; all conditions-not-records | DP-5-4 | INV-8-23; D-4 §4 |
| DP-5-5-e | Provider-independence evidence (INV-8-24; M6-9 continuity) | No provider semantics added by integration | INV-8-24; ECOS-CON-ADM-01 §2A |

**S-5 satisfied**: the :8:5 dependency mapping is complete (DP-5-1..DP-5-5).

## 3. Dependencies into ECOS-F:8:6 — Engram Boundaries

### DP-6-1 — Understanding Artefact boundary conditions

| ID | Boundary condition | Consumed trace |
|---|---|---|
| DP-6-1-a | The artefact contains no Engram Construction, Candidate or construction-staging field or machinery (INV-8-15) | :8:1 D-6 I-D; B-1; AD-3 |
| DP-6-1-b | The artefact exercises no authority: "no field, output or method of the record satisfies, replaces or alters a governance decision" (INV-8-16) | :8:1 D-6 I-D; Understanding Boundary Clause (SP-7); M6-3 |
| DP-6-1-c | All external linkage is typed L2 references; no embedded copies (INV-8-18); no persisted locator (INV-8-20) | :8:1 D-6 I-D |
| DP-6-1-d | Replay never converts a replayed artefact into an Engram (INV-8-25) — the artefact/replay posture the boundary demonstration must not breach | :8:1 D-6 I-E; :8:0 D-7 §4 |

### DP-6-2 — Trust-consumption boundary conditions

| ID | Boundary condition | Consumed trace |
|---|---|---|
| DP-6-2-a | Layer-B-only: no Layer-A surface exists on the artefact (INV-8-29); the boundary demonstration must confirm Layer-A absence | :8:1 D-6 I-F; ECOS-CON-TRUST-01 §3 |
| DP-6-2-b | Zero trust storage on the record **or any cache of it** (INV-8-26) — a boundary cross must not deposit trust state | :8:1 D-6 I-F |
| DP-6-2-c | Evaluation only at use, including at any boundary-crossing use point; federation never evaluates, carries or harmonises Use Trust (ADR-0157 D-3 L279–282) | ADR-0157 D-3; INV-8-27 |
| DP-6-2-d | Zero propagation across boundaries (INV-8-28): a boundary crossing carries provenance and references only — never verdicts, grants, interpretations, acceptance decisions (ADR-0157 D-5 L339–343) | ADR-0157 D-5/D-7; GC-8; BC-4 |
| DP-6-2-e | Boundary failures classify through FR-CAN-1 with no new classes; malformed constructs are FF-8 with boundary precedence; refusal is FF-10 | ADR-0157 D-8 L432–445; D-4 §3 |

### DP-6-3 — Provenance-consumption boundary conditions

| ID | Boundary condition | Consumed trace |
|---|---|---|
| DP-6-3-a | Provenance crosses boundaries as carriage only — read-only consumption; favourable provenance never writes a trust outcome (ADR-0157 D-6) | ADR-0157 D-6 L367–393 |
| DP-6-3-b | Chains extend only (CR-5); a boundary crossing never rewrites or truncates the chain | CR-5; :8:4 D-3 |
| DP-6-3-c | Unanswerable elements at a boundary-side evaluation are FF-9 — the boundary demonstration must show the fail-closed path, never silent acceptance | ADR-0157 D-8 L438–440; :8:4 D-4 |
| DP-6-3-d | Carriage floor evaluable at every receiving domain (D-5 floor); carried ≠ trusted at every boundary | ADR-0157 D-5 L345–353; D-3 §3 of this work unit |

### DP-6-4 — Registry-reference requirements

| ID | Requirement | Consumed trace |
|---|---|---|
| DP-6-4-a | Every registry reference in any boundary-crossing construct is a deterministic-in-intent designation resolved **at use through the Registry Seam** under Revision 14 — never a persisted locator, never a cached resolution | INV-8-19/8-20; `seam.go` L57, L139–143; D-1 §4, §7 |
| DP-6-4-b | Designation ≠ grant at every boundary: a reference "references authority and never confers it" (`register.yaml` L420–425, L457–460) | `register.yaml`; ADR-0152 |
| DP-6-4-c | FF-4 is the only resolution class reachable at boundary-side use points; grammar refusals stay E-classified (`register.yaml` L441–451) | D-1 §5; D-4 §3 |
| DP-6-4-d | No boundary machinery may introduce remote consultation, federation runtime or cross-domain resolution — outside the seam's declared bounds (`register.yaml` L453–456) | `register.yaml` bounds |

### DP-6-5 — Certification evidence required for B-1..B-5

Consumed from AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01 (B-1..B-5) and the
:8:1 D-7 §3 mapping (E-5: "Replay + boundary certification ... :8:5, :8:6"):

| Boundary claim | Certification evidence :8:6 must produce | Integrated substrate consumed |
|---|---|---|
| **B-1** — artefact/Engram boundary integrity | Demonstration that the Understanding Artefact cannot become, stage or construct an Engram (INV-8-15; DP-6-1-a, DP-6-1-d) | :8:1 D-1/D-6; INV-8-25 |
| **B-2** — no governance effect at the boundary | Demonstration that no boundary crossing satisfies, replaces or alters a governance decision (INV-8-16; DP-6-1-b) | :8:1 D-6 I-D; M6-3 |
| **B-3** — replay/boundary separation | Demonstration that replay produces no governance effect and no Engram conversion (INV-8-25; DP-5-3) | :8:0 D-7 §4; :8:1 D-6 I-E |
| **B-4** — trust boundary integrity | Demonstration of zero trust propagation across boundaries (INV-8-28; DP-6-2-d) with Layer-A absence (INV-8-29; DP-6-2-a) | D-2 §6; D-3 §7 |
| **B-5** — provenance boundary integrity | Demonstration of read-only, extend-only provenance across boundaries with FF-9 fail-closed on unanswerable elements (DP-6-3) | :8:4 D-3/D-4; ADR-0157 D-6 |

**S-6 satisfied**: the :8:6 dependency mapping is complete
(DP-6-1..DP-6-5).

## 4. Standing restrictions carried into the successors

The successor commissions inherit, unchanged, the restrictions that bind
this work unit (commission §6): no doctrine alteration; no ADR-0157/0152
semantics alteration; no trust-state persistence; no trust-outcome
propagation; no discovery/execution runtime; no Engram or replay
capability creation; nothing may proceed against routed concerns
RC-2..RC-6; AN-2 bar (AC-08-2/ADR-C11 territory) applies throughout.

*End of D-6.*
