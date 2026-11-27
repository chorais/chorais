base = '.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-8-Understanding-Services/'
sl = base + 'session-log.md'
s = open(sl).read()

footer = '*End of session log (§1–§20).*'
assert s.count(footer) == 1, s.count(footer)

sec21 = '''## §21 — Integration Bridge ACCEPTED: ECOS-F:8:7 (2026-11-27)

AUTHORITY-ECOS-F-8-7-REVIEW-01 issued (EFFECTUAL UPON ISSUE; no date
placeholder, none added) and filed verbatim at this directory as
`AUTHORITY-ECOS-F-8-7-REVIEW-01.md` — submission review and acceptance
determination for ECOS-F:8:7, reviewing D-1..D-7 + the execution record.

Findings RF-1..RF-9: scope compliance (integration commission; no replay,
Engram, runtime, discovery-runtime, trust-persistence/propagation, doctrine
or ADR activity); Registry Seam consumption accepted — resolution exclusive
via the seam, Revision 14 correctly consumed, ambiguity fail-closed, FF-4
preserved, persisted locators prohibited, and the **FF-3-structurally-
unreachable finding ratified** (revision divergence is a construction
concern, not a runtime resolution outcome); the stateless Layer-B lifecycle
(No Trust State → Resolution → Use-Time Evaluation → Trust Disposal)
accepted — trust evaluated independently at every use event, no trust state
survives evaluation; trust–provenance separation intact (ECOS-F:8:4 baseline
preserved); integrated failure model accepted with FF-4/FF-9 unweakened and
no new failure class; **AC-8-7-1..11 and C-1..C-7 satisfied**; DP-5/DP-6
dependency matrix accepted as the required Consumption Wave → closure-
critical-sequence bridge; ADR-0152/0157 and the Registry Architecture
unmodified; the integration-substrate scoping (behavioural replay/boundary
demonstration deferred) ratified.

Determinations AD-1..AD-9: **AD-1 ECOS-F:8:7 COMPLETE · ACCEPTED**; AD-2..AD-5
adopt the seam-consumption, trust-consumption, trust–provenance-separation
and integrated-failure baselines as governing for successor ECOS-F:8 work;
AD-6 accepts the Integration Evidence Package as authoritative preparatory
evidence for M6-4/M6-5/M6-6/M6-8; AD-7/AD-8 adopt **DP-5-1..DP-5-5** and
**DP-6-1..DP-6-5** as the governing dependency chains for :8:5/:8:6 — no
successor commission may redefine them without Authority approval; AD-9
records RC-1 closed and RC-2..RC-6 unchanged, no new routed concern.

Programme position: :8:0..:8:4 and :8:7 all COMPLETE · ACCEPTED. Tranche
remains OPEN · ACTIVE-TRANCHE; thirteen pauses UNLIFTED; :8:5..:8:8 +
:8:V-01 remain PROPOSED — NONE OPENED (no successor work package opened by
the determination). Successor direction: next eligible authority actions
are AUTHORITY-ECOS-F-8-5-COMMISSION-01 and AUTHORITY-ECOS-F-8-6-COMMISSION-01
consuming the adopted dependency mappings, expected to feed :8:8
(Certification Evidence Assembly) and :8:V-01 (Independent Validation).

'''
s = s.replace(footer, sec21 + '*End of session log (§1–§21).*', 1)
open(sl, 'w').write(s)
assert open(sl).read().count('§1–§21') == 1

# --- tranche-map ---
tm = '.fugue/state/ecos/tranche-map.md'
t = open(tm).read()
anchor = '\n---\n\n*End of tranche map.'
assert t.count(anchor) == 1, t.count(anchor)
note = '''**Submission-review acceptance update (2026-11-27):**
AUTHORITY-ECOS-F-8-7-REVIEW-01 filed verbatim at the Tranche-8 directory;
ECOS-F:8:7 recorded **COMPLETE · ACCEPTED** (RF-1..RF-9; AD-1..AD-9).
AD-2..AD-5 adopt the seam-consumption, trust-consumption,
trust–provenance-separation and integrated-failure baselines as governing
for successor work; AD-6 accepts the integration evidence as authoritative
preparatory evidence for M6-4/M6-5/M6-6/M6-8; AD-7/AD-8 adopt DP-5-1..DP-5-5
and DP-6-1..DP-6-5 as the governing dependency chains for :8:5/:8:6 (no
successor commission may redefine them without Authority approval); AD-9
records RC-1 closed and RC-2..RC-6 unchanged, no new routed concern.
Programme position: :8:0..:8:4 and :8:7 all COMPLETE · ACCEPTED. Next
eligible authority actions: AUTHORITY-ECOS-F-8-5-COMMISSION-01 and
AUTHORITY-ECOS-F-8-6-COMMISSION-01, consuming the adopted dependency
mappings; success expected to feed :8:8 (Certification Evidence Assembly)
and :8:V-01 (Independent Validation). Tranche remains OPEN · ACTIVE-TRANCHE;
:8:5..:8:8 + :8:V-01 remain PROPOSED — NONE OPENED; thirteen pauses
UNLIFTED.

'''
t = t.replace(anchor, '\n' + note + '---\n\n*End of tranche map.', 1)
open(tm, 'w').write(t)
print('session-log §21 + tranche-map note written')
