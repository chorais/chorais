# RAT-D4 — Methodology Register Reconciliation

**Status:** COMPLETE — additive reconciliation; no register rewritten.
**Authority basis:** ratification disposition §13 ("Reconcile the authoritative methodology index or equivalent register").

## 1. Register-of-record determination

Fugue has **no single dedicated FM-marker index file**. Investigation at reconciliation time established:

| Candidate register | Examined | Determination |
|---|---|---|
| `.fugue/history/governance/INDEX.md` | Does not exist | Not a register |
| `.fugue/history/INDEX.md` | Conversation-history index (session-log series); contains no FM entries | Not the methodology register |
| `.fugue/programmes/INDEX.md` (programme registry) | Tracks **programmes** (FM-M5, FM-M6 appear as CLOSED programme rows). FM-M1/M2/M3/M7 have no registry rows — directives are not programmes | Not applicable to FM-M8: a methodology directive is not a programme; no state domain, no registry row (consistent with the FM-M7 precedent) |
| `.fugue/history/governance/` directory itself | Holds the FM series as persistent governance records (`FM-M1_M2_RATIFICATION_DIRECTIVE.md`, `FM-M3_*`, `FM-M4/`, `FM-M5/`, `FM-M6/`, `FM-M7_*`, `FM-M8/`) | **This is the equivalent register**: the authoritative methodology-record corpus, discoverable by directory convention |

## 2. Reconciliation actions executed (all additive)

1. **Ratified directive recorded** at `.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md` (status RATIFIED; amended O-1 incorporated; draft FM-D10 preserved unmodified).
2. **Disposition and addendum recorded verbatim** in the same directory (RAT-D1).
3. **Package index updated additively** — `FM-M8-INDEX.md` gains a Ratification Status section recording the marker register state below; the original DRAFT-FOR-AUTHORITY content is preserved.
4. **FM-M6-CANDIDATE disposition recorded** (RAT-D3 + additive ADDENDUM 02 on the concern).

## 3. FM marker register state (consolidated, as at 2026-12-15)

| Marker | Title | State | Authoritative record |
|---|---|---|---|
| FM-M1 | Executive Summary Layer | RATIFIED (with FM-M2) | `.fugue/history/governance/FM-M1_M2_RATIFICATION_DIRECTIVE.md` + `AD-FM-M12-R1_FM-M1_M2_RATIFICATION_DISPOSITION.md` |
| FM-M2 | Canonical Work Item Identifiers | RATIFIED (with FM-M1) | same |
| FM-M3 | Authority Context Capture | RATIFIED | `AD-FM-M3-R1_FM-M3_RATIFICATION_DISPOSITION.md`; `FM-M3_AUTHORITY_CONTEXT_CAPTURE.md` |
| FM-M4 | (programme) | CLOSED — marker consumed | `.fugue/history/governance/FM-M4/FM-M4-CLOSURE-01.md` |
| FM-M5 | (programme; registry/ Dormancy-Restart capability) | CLOSED · COMPLETE — capability ADOPTED · APPLIED · VALIDATED BY CONSUMPTION | `.fugue/history/governance/FM-M5/`; registry row `.fugue/programmes/INDEX.md` L185 |
| FM-M6 | DECOR Model Conformance (single-tranche programme FM-M6-T1) | CLOSED · SUCCESSFUL — marker consumed (M6-R4) | `.fugue/history/governance/FM-M6/FM-M6-T1/DECOR.md` L23; registry row L187 |
| FM-M7 | Fugue-Fast Operational Model | ADOPTED — ACTIVE | `.fugue/history/governance/FM-M7_FUGUE_FAST_OPERATIONAL_MODEL.md` |
| **FM-M8** | **Work-State and Tranche Lifecycle Model** | **RATIFIED (with O-1 amendment) — forward-only; operationalisation pending** | **`.fugue/history/governance/FM-M8/` (this package)** |
| FM-M6-CANDIDATE | Future concern (not a marker) | CONSUMED-BY-FM-M8 for work-state/tranche-lifecycle scope; residual themes scope preserved | `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md` (ADDENDUM 02); `RAT-D3` |
| FM-M9 / FM-M10 | — | UNALLOCATED (verified free: FM-D1 §5) | — |

## 4. Explicit non-actions

- No registry-row added for FM-M8 (directives are not programmes; FM-M7 precedent).
- No renumbering of existing methodology records (R-5).
- No historical FM-M6 record modified (R-2; M6-R4 intact).
- No new register file invented — the governance-directory corpus convention is confirmed as the register.
