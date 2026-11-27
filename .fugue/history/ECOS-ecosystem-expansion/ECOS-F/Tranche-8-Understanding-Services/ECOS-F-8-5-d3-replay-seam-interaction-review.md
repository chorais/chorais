# ECOS-F:8:5 — D-3 Replay–Seam Interaction Review

> Work unit: **ECOS-F:8:5** — Deterministic Replay (closure-critical).
> Commission: **AUTHORITY-ECOS-F-8-5-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-5-commission-authority-act.md`). Date: 2026-11-27.
>
> **CLOSURE-CRITICAL CERTIFICATION RECORD — SPECIFICATION ONLY.** This
> deliverable answers commission Q3 (replay × Registry Seam resolution)
> by consuming **DP-5-1** and producing authoritative replay guidance. It
> constructs no runtime replay machinery, no implementation, and no seam
> capability; it amends no Registry Seam doctrine, no ADR-0152/ADR-0157
> semantics, no replay obligation, and no B-1..B-5 rule; it persists no
> trust verdict and introduces no trust state or propagation (commission
> §7). DP-5-1 is consumed exactly as adopted (AUTHORITY-ECOS-F-8-7-REVIEW-01
> AD-7) — cited, never reinterpreted. Semantic-only specification: no
> serialisation format is adopted (ADR-0157 D-11; routed concern RC-3,
> :8:1 D-8).

---

## 1. Commission question answered

**Q3** — "How does replay interact with Registry Seam resolution?
Consume DP-5-1 and produce authoritative guidance" (commission §5 Q3,
L139–146). Acceptance criteria served: **AC-8-5-3** (replay uses Registry
Seam requirements unchanged), **C-2** (DP consumed without
reinterpretation), **C-4** (Revision 14 baseline preserved).

## 2. Governing law consumed unchanged

| Authority | Consumed position | Locator |
|---|---|---|
| RP-4 | Replay shall reuse Registry Seam resolution requirements | Commission §4 L106–107 |
| DP-5-1 (a/b/c) | Replay inputs requiring seam resolution: every deterministic, deterministic-in-intent reference (a); resolution outcomes re-derived, never restated (b); the register source itself at Revision 14 (c) | `ECOS-F-8-7-d6-successor-dependency-matrix.md` §2 DP-5-1 |
| :8:7 D-1 (accepted) | Resolution path (three-mode arbitration, RG-1), FF-4-only-reachable failure classes, structural ambiguity elimination, no persisted locator, exactness guarantees | `ECOS-F-8-7-d1-seam-consumption-specification.md` §4–§8 |
| `seam.go` (verified this session) | `RegisterRevision = 14` (L54–57); closed three-mode partition (L73–84); "no ambiguity kind" (L89–91); failure kinds invalid-target/no-authority/unresolved (L93–105); FF-4 the only reachable resolution class, FF-3 unreachable (L108–113); outcomes "conditions, never records … persists nothing, emits nothing and grants nothing" (L139–143); Outcome fields Mode/Class/Scheme/Regime/Revision/Designation (L144–159); seam immutable after construction (L161–163); construction refusal on non-pinned revision (L190–193) | `lattice/internal/registryseam/seam.go` @ certified commit 68f3ae6 |
| `register.yaml` (verified this session) | `revision: 14` (L29); registry_seam declaration (L386–478): outputs conditions-never-records (L404–411), RG-1 exactness (L412–419), designation rule (L420–425), failure_classes `[FF-4]` (L441–451), bounds — local-only (L453–456), authority scope never widens (L457–460), register pinning (L461–464), no silent fallback (L465–468) | `lattice/contracts/register.yaml` @ certified commit 68f3ae6 |
| INV-8-19/8-20 | No discovery expression persisted; no persisted reference is a locator | :8:1 D-6 I-D |

## 3. Re-resolution, never restatement (DP-5-1-b)

The load-bearing determination: **a persisted reference is a name, not a
resolution**. The original production's resolution outcomes were
conditions consumed at its use points and discarded — the seam "persists
nothing, emits nothing and grants nothing" (`seam.go` L139–143), so no
outcome exists to restate. Replay therefore **re-derives** every
resolution at its replay-time use points: each deterministic-in-intent
reference carried by the replayed artefact (DP-5-1-a) re-enters the seam
under the same three-mode arbitration, the same RG-1 exactness, and the
same pinned revision the original consultation used (RP-4). Replay
introduces no second resolution pathway, no resolution memo, no
cached-resolution state, and no shortcut around the seam.

## 4. The pinned revision during replay (DP-5-1-c)

Replay consults **Revision 14 and nothing else**. The seam is built
against one pinned revision — `const RegisterRevision = 14`
(`seam.go` L54–57) — and "refuses construction against a register source
at any other revision (register-pinning bound)" (L54–57 comment; realised
at L190–193). Two replay consequences, both consumed:

1. A replay whose resolution-bearing paths would consult a non-14
   register source is a **construction refusal** — hence a **replay
   refusal** (D-6 FM-1), never a resolution verdict, never FF-3 at
   runtime (DP-5-1-c; `register.yaml` L441–451 note).
2. No revision policy is created, selected or negotiated by replay.
   RC-1 is CLOSED via AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01;
   Revision 14 is the governing consumed baseline (C-4 preserved).

Because resolution is exact under RG-1 — "resolution to the identity's
declared version under the pinned register revision; no expansion; no
selection freedom" (`register.yaml` L412–419) — resolution itself is
deterministic, which is precisely what makes replay of resolution-bearing
paths well-defined.

## 5. No persisted locator, no cached resolution (DP-5-1-a; AC-8-7-2 continuity)

Replay inherits the class posture unchanged: no persisted reference is a
locator (INV-8-20); no discovery expression is persisted (INV-8-19); the
artefact's external linkage is typed L2 references only (INV-8-18).
Replay adds nothing on either side of the seam: no persisted locator in
replay evidence, no resolution cache, no seam-side record (the seam
itself persists nothing, `seam.go` L139–143). Resolution during replay
is performed **at the point of use** against the pinned revision, from
the replayed artefact's deterministic designations — identical machinery,
identical rules, identical bounds (`register.yaml` L452–478).

## 6. Failure behaviour at replay-time resolution

The consumed seam failure taxonomy applies verbatim at replay-time use
points; replay never relaxes resolution (DP-5-4-b):

| Surface at a replay use point | Class | Replay behaviour |
|---|---|---|
| Designation the grammar does not admit | **E-classified** grammar refusal (kept unchanged) | Typed refusal, never a resolution attempt (`seam.go` L93–96; `register.yaml` L449–451) |
| Reserved mode with no locally realised authority (`plugins://`) | **FF-4** (`FailureNoAuthority`) | Typed, loud; Layer B never reached (`seam.go` L97–100; `register.yaml` L434–440) |
| Well-formed designation not exactly resolving at the pinned revision | **FF-4** (`FailureUnresolved`) | Typed, loud; no silent substitution of a different version's identity (`seam.go` L101–105) |
| Register source at a revision other than 14 | **Construction refusal** — a replay refusal (FM-1), not a resolution failure | Fail closed before any resolution executes (`seam.go` L190–193) |
| Ambiguity | **Not a runtime kind** — structurally eliminated at construction | Cannot arise (`seam.go` L89–91; `register.yaml` L473–478) |

**Distinction maintained for D-6:** a resolution failure *during* replay
(FF-4, E-classified grammar refusal, construction refusal) is a
**replay refusal** (FM-1) — the replay cannot proceed past that use
point. It is distinct from **replay mismatch** (FM-2), which is a
byte-identity divergence between replay output and the original record
(D-2 §7). A replay that resolves everything but produces divergent bytes
mismatches; a replay that cannot resolve refuses. Both fail closed.

## 7. Interaction determinations (authoritative guidance)

1. **Replay reuses, never re-implements, seam resolution requirements**
   (RP-4; AC-8-5-3). No replay-specific resolution rule exists.
2. **Resolution conditions are comparison-irrelevant except through
   their effect on production.** The seam outcome (Mode/Class/Scheme/
   Regime/Revision/Designation, `seam.go` L144–159) is consumed at the
   replay use point to complete production; it is not recorded as replay
   state, not carried as provenance, and not part of the byte-identity
   surface (D-2 §4). Determinism of resolution (RG-1 exactness) means
   the same designation at the same pinned revision resolves identically
   in both runs — so identical references yield identical resolution
   behaviour, and divergence in resolution behaviour can only manifest
   as refusal (FM-1), never as silent variation.
3. **Replay evidence may record that a resolution-bearing path was
   exercised at Revision 14** (DP-5-5-b trace-corpus obligation) without
   persisting the resolution outcome — evidence-of-exercise, not
   resolution-as-record.
4. **Stale references behave identically in production and replay.** A
   reference valid at original production but absent at Revision 14 at
   replay time yields FF-4 at the replay use point (:8:7 D-4 §4 W-1
   pattern) — typed, loud, owned at the resolution layer, exactly once.

## 8. Worked replay scenarios

| # | Scenario | Determination |
|---|---|---|
| RS-1 | Replay re-resolves a `chorais://` designation that resolved at original production, against Revision 14 | Identical FF-4-free resolution under RG-1; condition consumed and discarded at the replay use point; artefact production proceeds |
| RS-2 | The designation no longer resolves at Revision 14 | **FF-4** at the replay use point → replay refusal (FM-1); fail closed; nothing mutated (DP-5-4-e); Layer B never reached |
| RS-3 | Replay harness presents a register source at Revision 13 | **Construction refusal** (`seam.go` L190–193) → replay refusal (FM-1); no resolution attempt occurs |
| RS-4 | Replay encounters a designation with a wildcard form | Grammar refusal, E-classified, kept unchanged (`register.yaml` L449–451) — but note such a form cannot be *carried* in the first place (INV-8-19), so this surfaces only as malformed input, failing closed |

## 9. Acceptance-criteria coverage

| Criterion | Disposition | Evidence |
|---|---|---|
| AC-8-5-3 Replay uses Registry Seam requirements unchanged | **PASS** | §3–§7 — identical machinery, rules, bounds; no replay-specific resolution rule exists |
| AC-8-5-7 (refusal classes typed) | **PASS** (with D-6) | §6 table; D-6 §3 FM-1 |
| C-2 DP-5-1 consumed without reinterpretation | **PASS** | §2–§4 — DP-5-1-a/b/c cited and applied verbatim |
| C-4 Revision 14 baseline preserved | **PASS** | §4 — `seam.go` L54–57, L190–193; `register.yaml` L29, L461–464 |
| C-5 Fail-closed posture maintained | **PASS** | §6 — every failure typed, loud, no fallback (`register.yaml` L465–468) |

*End of D-3.*
