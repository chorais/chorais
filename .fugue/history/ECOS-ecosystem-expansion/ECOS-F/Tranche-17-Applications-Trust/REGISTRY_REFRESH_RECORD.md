# ECOS-F:17 Registry Refresh Record (RR-D2)

> Commission: AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01 — executed 2026-12-10
> by the Fugue Agent (Zed) under ECOS Authority. Programme-record copy;
> authoritative execution evidence: `.fugue/work/tranche-candidates/ECOS-F-17/registry-refresh-452.py`
> (script with inline assertions) + `.fugue/programmes/INDEX.md` refresh log
> entry 452 + RR-D1 preservation file.

## 1. Commission Receipt (verbatim of record)

AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01 — ECOS-F:17 Activation Registry
Refresh Commission — received and filed verbatim at
`ECOS-F/AUTHORITY-ECOS-F-17-REGISTRY-REFRESH-01.md`. Scope of record (§10):
"This commission does not change programme findings. It changes only the:
Derived Registry View — to align with the accepted and already-recorded
programme reality."

## 2. Authoritative Source of Truth

The accepted opening state (per commission §2):

- `.fugue/state/ecos/active-tranche.md` — ECOS-F:17 ACTIVE (Priority 1)
- `.fugue/state/ecos/tranche-open-report.md` — opening report of record
- `Tranche-17-Applications-Trust/session-log.md` §5 (opening record,
  confidence 85 HIGH)
- AUTHORITY-ECOS-F-17-OPENING-01 §15 + ADDENDUM-01 (grants + lrv regime)
- `.fugue/state/ecos/tranche-map.md` `:17-opening-01` entry
- Registry refresh-451 entry (INTER-TRANCHE posture, now superseded)

## 3. Mutations Executed (exactly three, per refresh-451 precedent)

1. **RR-D1 — Preservation.** Pre-refresh ECOS OPEN · INTER-TRANCHE row
   (1847 bytes, 7 pipes) captured verbatim, single line, byte-identical,
   no trailing newline →
   `ECOS-F/state/registry-ecos-row-refresh-451-preservation.md`
   (commission §3 naming followed exactly).
2. **Active-tranche row inserted** in `OPEN · ACTIVE-TRANCHE`, immediately
   after the section separator (newest historical vacate notes remain
   below, unmodified). Row content: ECOS-F:17 — Applications, Runtime
   Surfaces & Trust Foundations — OPEN · ACTIVE · AUTHORISED TO COMMENCE
   (USABILITY & TRUST); full workstream visibility (T17-W1 WS-G — ACTIVE —
   Proof Of Usability; T17-W2 WS-S — ACTIVE — Proof Of Trust) with
   ownership lists of record (OPENING-01 §6/§7); lineage chain (Tranche-15
   → LATTICE REALISED → Tranche-16 → UNDERSTANDING OPERATIONALISED →
   Tranche-17 → USABILITY & TRUST); CF/DP mandatory-review summary
   (R-17-6); lrv regime summary (R-17-2/-3); opening authority cell citing
   OPENING-01 §15 verbatim + ADDENDUM-01 + REGISTRY-REFRESH-01; charter
   cell (TIER-1, DRAFT · NOT APPROVED, WS-G/WS-S commissions pending per
   R-17-4); state-domain cell (active-tranche.md = ECOS-F:17 + records
   path).
3. **Inter-tranche row vacated** — replaced with a refresh-452 vacate note
   in the refresh-451/450 wording pattern, pointing to RR-D1 ("no content
   lost").
4. **Refresh log entry 452** prepended at the top of `## Refresh log`
   (newest-first ordering preserved; refresh 451 remains second).

## 4. Non-Mutations (asserted)

- No historical refresh-log entry modified (refresh-451 entry verified via
  distinctive verbatim fragment; all historical vacate notes preserved).
- No other programme's row touched.
- No accepted artefact modified; no commits (G-11/G-12).
- No tranche-map, session-log, DECOR or opening-record content changed by
  the refresh itself (those were written by the opening, before this
  commission).

## 5. Method

Line-index Python script (`.fugue/work/tranche-candidates/ECOS-F-17/registry-refresh-452.py`),
modeled on `registry-refresh-451.py` (kept for provenance at
`ECOS-F-16/`), executed once from the repository root; all pre-write and
post-write assertions passed on first run. Assertions are scoped to the
live registry sections (OPEN · ACTIVE-TRANCHE → OPEN · INTER-TRANCHE →
OPEN · DORMANT) because the refresh log embeds historical ECOS row copies
as log-entry lines.

## 6. Deliverable Map

| Deliverable | Artefact |
|---|---|
| RR-D1 Registry Preservation Record | `ECOS-F/state/registry-ecos-row-refresh-451-preservation.md` |
| RR-D2 Registry Refresh Record | this file + INDEX.md refresh-log entry 452 + refresh script |
| RR-D3 Activation Verification Report | `Tranche-17-Applications-Trust/REGISTRY_ACTIVATION_VERIFICATION.md` |
