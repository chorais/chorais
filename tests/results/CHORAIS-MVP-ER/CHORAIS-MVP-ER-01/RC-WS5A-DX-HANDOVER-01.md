# RC-WS5A-DX-HANDOVER-01

**Instrument:** AUTHORITY-CHORAIS-DX-DEFAULTS-MINOR-CHORD-CANONICAL-LOWERING-ARCHITECTURAL-RESERVATION-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-21
**Classification:** Architectural reservation and successor handover — handover records, NOT implementation deliverables.
**Companion:** `RC-WS5A-OPTION-C-IMPLEMENTATION-REPORT-01.md` (Option C implementation), `RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-REPORT-01.md` (analysis).

Canonical principle recorded: **one Chord execution pipeline, one authoritative lowering architecture.**

---

## DX-D01 — Canonical Bootstrap and Sutarti Execution Topology

Accepted canonical chain (verified this session):

```
Chord source → AST → FileIR → EffectiveIR → ScenaAST → canonical Scena → governed runtime
                     └──────────── chord/bootstrap/run_chord.py ────────────┘
```

Production bootstrap entry: `chord/bootstrap/run_chord.py` (`run_chord_file` / `run_chord`).

**Authoritative consumers (all share the same boundary):**
- Plain Chord CLI (`python -m chorais.cli.main run …`) — verified.
- `chorais` CLI — verified.
- Runtime executor — verified.
- Chord test runner and fixtures — verified (x142 harness, milestone runners).
- **Sutarti web execution delegation:** `sutarti/web/api.py` → `sutarti/runtime/core.py` → `_execute_via_chorais` → `chord.bootstrap.run_chord.run_chord_file` — verified by import inspection + in-process delegated execution (status `terminated` / `normal_no_transitions`).

No independent web or Minor-Chord runtime exists or is authorised. Option C was applied once at the shared bootstrap seam and is therefore effective for every consumer, including web delegation.

## DX-D02 — Dormant Defaults/Expansion Estate Register

The following are recorded as **outside the present execution mainline** (dual expansion engines: `chord/expansion` vs `chorais/scena/expansion`, per `dispositions.py`; `chord/defaults.py` is off the bootstrap pipeline and covers scaffolds/governance/memory only — no provider/model defaults):

| Surface | Status |
|---|---|
| `chord/defaults.py` | DORMANT — not wired into bootstrap; no provider/model defaults |
| `chord/expander.py` | DORMANT — legacy expansion path |
| `chord/expansion/engine.py` | DORMANT — legacy expansion engine |

Constraints recorded: they SHALL NOT be wired into bootstrap merely to make defaults work; no retirement authorised now. The future DX programme SHALL determine whether to reuse their data structures, uplift default materialisation into canonical lowering, retire redundant machinery, or preserve test-only compatibility.

## DX-D03 — Minor Chord → EffectiveIR Default-Materialisation Design Direction

Preferred future direction:

```
Minor Chord → canonical expansion / default materialisation → explicit EffectiveIR → governed runtime
```

Design targets (assessment basis: `RC-WS5A-DEFAULT-RESOLUTION-AND-GOV-FORWARD-COMPATIBILITY-ASSESSMENT-REPORT-01.md` MC-IR findings):
- Minor and explicit Chord lower into **equivalent governed EffectiveIR** — semantic equivalence, not byte-identical source provenance.
- Defaulted provider/model values are **materialised before execution** as concrete, attributable identities — a defaulted value SHALL NOT remain an ambiguous symbolic reference at the execution boundary.
- Authored-versus-defaulted provenance remains distinguishable in EffectiveIR provenance carriage (H-4 resolution-source provenance: MINIMAL-NEAR-TERM; H-2 resolved identity / H-3 governance handoff / H-5 replay: ALREADY-PRESENT; H-6 profile/posture integration: DEFER-TO-GOV).
- Replay determinism: recorded executions retain the effective identity without consulting changed current defaults (binding principles P-1..P-6, preserved and verified by Option C: N06/N08/F16/N10).
- Capability-aware default selection only where justified; general capability-selection framework remains out of MVP scope.

Binding principles carried forward: defaults do not grant authority (P-1); explicit selections never silently become defaults (P-2); refusal never triggers fallback (P-3); missing default fails explicitly (P-4); mismatches stay attributable (P-5); replay never re-resolves (P-6).

## DX-D04 — Authored/Defaulted Provenance Requirements

Any future default-materialisation contract SHALL carry, per defaulted value: original authored expression or explicit omission; default source; configuration scope; precedence; resolved value; effective provider/model identity; applicable governance boundary; provenance reference; configuration version/digest where available; replay behaviour. The Option C join deliberately records no resolution-source provenance (H-4 left optional-bounded); DX should close this gap when default materialisation is implemented.

## DX-D05 — Future GOV Integration Boundary

GOV retains authority over: profile activation and inheritance; posture enforcement and policy evaluation; provider/model eligibility policy; organisation-level defaults; override restrictions; governance-controlled configuration precedence; policy-driven fallback; posture-controlled substitution. DX supplies authoring and materialisation machinery; **GOV supplies policy authority**. A supplied default is never an implicit permission grant: defaults supply candidates, governance controls admission (verified separation in Option C: allowlist widening only by authored EBC-1B-accepted declarations; admission, capability and refusal semantics untouched — F09/F10/N01..N04). Profile/posture declarations remain INERT end-to-end in the current implementation (posture key emitted vs profile key popped → orphaned; `capability_primary` zero consumers) — current semantics preserved, no enforcement implemented or authorised.

## DX-D06 — Deferred Implementation and Retirement Questions

1. Reuse vs retire `chord/defaults.py` data structures and the dual expansion engines.
2. Where default materialisation belongs: EffectiveIR/lowering boundary (preferred hypothesis) vs runtime seam — Option C demonstrates the runtime seam is viable for identity joins, but the preferred DX home remains canonical lowering.
3. Whole-EffectiveIR digest machinery (currently absent; member digests only) — prerequisite for Minor-vs-explicit digest-verifiable equivalence.
4. Minor Chord recognition/desugaring golden coverage (dual/split engines currently not golden-tested).
5. H-4 resolution-source provenance carriage.
6. Capability-aware default selection scope.
7. Synthetic `"default"` on unauthored tool stages: remain fail-closed until the DX defaults contract defines genuine default-provider selection (N05/N06 semantics preserved).
8. Profile/posture activation semantics (GOV-owned; DX provides integration hooks only).

**Posture:** Neither DX nor GOV is opened by this reservation. XM8 LOCKED untouched; standing pauses binding; FCQR unchanged; W7-M7 NOT released; no remote push.
