# FM-M9 Promotion Evidence — FM9-P-D01..D06

**Instrument:** AUTHORITY-FUGUE-FM-M9-OFFICIAL-GOVERNANCE-AND-AGENT-SKILL-PROMOTION-ADDENDUM-01
**Parent:** AUTHORITY-FUGUE-FM-M9-ROLE-APPROPRIATE-PRODUCTION-CONFORMANCE-METHODOLOGY-ADOPTION-01
**Authority:** figurativelycthulhu · **Executor:** Zed · **Date:** 2026-12-21
**Result:** FM-M9 PROMOTED — FM9-P01..P12 12/12 PASS. Additive integration only; STOPPED before unrelated methodology or product changes.

## FM9-P-D01 — Official Governance and Skill Destination Assessment

Official Fugue governance and agent-instruction surfaces inspected (chorais `.agents/skills/` and fugue `agents/`, byte-identical pairs):

- **`fugue-governance/SKILL.md`** — the shared governance core; read at session start by `fugue-initialise`, `fugue-startup` and `fugue-tranche-open` (explicit path references verified: `fugue-startup/SKILL.md` L53, `fugue-tranche-open/SKILL.md` L121, L201). Its §8 methodology subsections are the authoritative agent-facing methodology surface → **selected** for the standing principle and adopted controls (FM9-P01, P04).
- **`fugue-tranche-closure/SKILL.md`** — the tranche-completion workflow skill; Phase 7 Capability Reconstruction is where accepted capabilities are dispositioned at closure → **selected** for production-conformance reconciliation guidance (FM9-P02, P05).
- **`fugue-reconcile/SKILL.md`** — the reconciliation skill; its capability-disposition phase consults declared work against recorded outputs → **selected** for production-conformance gate consultation (FM9-P02).
- **Not selected (deliberately, minimum integration points):** `fugue-tranche-open`, `fugue-governance/work-model.md`, all other skills — no duplication (FM9-P11), no other methodology contract touched (FM9-P12).

## FM9-P-D02 — Methodology Integration and Changed-Surface Register

| # | Surface (both repos, byte-identical) | Edit | Version |
|---|---|---|---|
| 1 | `fugue-governance/SKILL.md` | New §8 subsection "Production-Surface Conformance (FM-M9)"; appended changelog v1.9 (oldest→newest order preserved) | 1.8 → 1.9 |
| 2 | `fugue-tranche-closure/SKILL.md` | New Phase 7 subsection "Production-Surface Conformance Reconciliation (FM-M9)"; newest-first changelog v1.2 | 1.1 → 1.2 |
| 3 | `fugue-reconcile/SKILL.md` | New gate subsection "Production-Surface Conformance Gates (FM-M9)"; newest-first changelog v1.5 | 1.4 → 1.5 |

Governance-corpus surfaces (chorais only):

- `.fugue/history/governance/FM-M9/AUTHORITY-FUGUE-FM-M9-OFFICIAL-GOVERNANCE-AND-AGENT-SKILL-PROMOTION-ADDENDUM-01.md` — addendum recorded verbatim (one marked transcription completion of §2's interface table, truncated in transmission, completed from the ratified instrument §3).
- `.fugue/history/governance/FM-M9/FM-M9-PROMOTION-RECORD-01.md` — new promotion record.
- `.fugue/history/governance/FM-M9/FM-M9-INDEX.md` — additive entries (rows 3–4 and a Promotion determination line); no existing line rewritten.

Equivalence: `cmp` verified all three amended chorais copies byte-identical to their fugue `agents/` counterparts (FM-M8 dual-repository precedent preserved). All three baselines were verified byte-identical pre-edit, so equivalence is exact.

## FM9-P-D03 — Agent Discoverability Evidence

- **Entry-point discovery:** any Fugue session beginning via `fugue-initialise`, `fugue-startup` or `fugue-tranche-open` loads `fugue-governance/SKILL.md`, whose §8 now contains "Production-Surface Conformance (FM-M9)" (11 FM-M9 references in the file). FM-M9 is therefore discoverable from the official methodology entry point without knowing the FM-M9 corpus path.
- **Corpus discovery:** `FM-M9-INDEX.md` rows 3–4 reference the promotion addendum and promotion record; the governance subsection cites both instrument names and the corpus path `.fugue/history/governance/FM-M9/`.

## FM9-P-D04 — Tranche-Completion Workflow Integration

- `fugue-tranche-closure/SKILL.md` Phase 7 — Capability Reconstruction now carries "Production-Surface Conformance Reconciliation (FM-M9)": closure consults PC-1..PC-6 when dispositioning accepted capabilities; PC-1 is the default required classification for capabilities promised as delivered; PC-2/PC-3/PC-4/PC-6 are never silently treated as completed delivery; PC-5 requires an explicit Authority record with successor ownership; closure never recommends exposing restricted, test-only or security-governed functionality.
- `fugue-reconcile/SKILL.md` — the reconciliation gate consults the same classifications when dispositioning capabilities, reporting gaps with evidence, ownership and required Authority disposition.
- Application remains tranche-completion-scoped per the adopted FM-M9 controls (not automatically at every milestone).

## FM9-P-D05 — FM9-P01..P12 Acceptance Matrix

12/12 PASS — full matrix with per-gate evidence recorded in `.fugue/history/governance/FM-M9/FM-M9-PROMOTION-RECORD-01.md` §3. Summary: destinations identified (P01/P02); authoritative source preserved (P03); discoverable (P04); tranche-completion guidance available (P05); role-appropriate interface model preserved (P06); no-automatic-exposure preserved in all three surfaces (P07); security/governance/platform exceptions preserved (P08); downstream-dependency contract preserved (P09); golden/dark/mock classifications preserved (P10); no competing or duplicated authority (P11); FM-M7 and other methodology contracts unchanged (P12).

## FM9-P-D06 — Final Methodology Promotion Recommendation

**COMPLETE — FM-M9 PROMOTION ACCEPTED FOR AUTHORITY RECORD.** FM-M9 is now operationally available to Fugue agents at tranche planning (fugue-governance via session-start load), execution/reconciliation (fugue-reconcile gates) and closure (fugue-tranche-closure Phase 7), while the ratified FM-M9 instrument remains the single authoritative methodology source. No product-source change, no new functionality, no exposure, no standing-pause change, no FCQR mutation, no XM8 re-freeze, no historical rewrite, no remote push.

## Addendum §6 verification demonstrations

Documentation/instruction-resolution based; no live provider invocation performed or required.

1. **Discoverable from the official methodology entry point** — PASS: `fugue-governance/SKILL.md` (loaded at session start by initialise/startup/tranche-open) contains §8 "Production-Surface Conformance (FM-M9)".
2. **Tranche-completion workflow references FM-M9** — PASS: `fugue-tranche-closure/SKILL.md` Phase 7 subsection cites FM-M9 and the PC classifications.
3. **Guidance distinguishes production reachability from test acceptance** — PASS: governance subsection states a tranche SHALL NOT claim full delivery "solely because … test suites pass"; reconcile skill states "passing … tests does not independently establish production reachability".
4. **A security-sensitive capability is not automatically exposed** — PASS: the hard no-automatic-exposure prohibition appears in all three amended surfaces ("No Executor may automatically expose functionality merely to satisfy production-conformance acceptance"; closure "never recommends exposing restricted, test-only, negative-path or security-governed functionality").
5. **An authorised downstream dependency is correctly classified** — PASS: PC-5 classification with required explicit Authority record, identified missing prerequisite, successor owner and successor acceptance obligation in all three surfaces.
6. **An internal-only capability is not incorrectly treated as a production gap** — PASS: the role-appropriate surface model includes "an internal subsystem [is served by] accepted internal production consumers", so an internal-only capability can be PC-1 against its intended consumer rather than a CLI gap; FM-M9 "does not require every capability to have a CLI".
7. **A genuinely unavailable user-facing capability is reported rather than accepted silently** — PASS: reconcile and closure guidance require PC-2/PC-3/PC-4/PC-6 findings to be "reported as production-conformance gaps with their evidence, ownership and required Authority disposition — never silently treated as completed production delivery".

## Posture

- All thirteen standing pauses remain binding (Pause #6 not triggered — no provider-facing product path modified).
- FCQR unchanged: R-17 OPEN, R-27 OPEN, R-28 CLOSED, R-29 OPEN, R-30 OPEN.
- XM8 SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` · 405 members · X.M.8 · LOCKED — untouched; no re-freeze, no re-pin.
- Additive records only; no historical rewriting.
- Local commits only; **NO remote push** (addendum §7).
