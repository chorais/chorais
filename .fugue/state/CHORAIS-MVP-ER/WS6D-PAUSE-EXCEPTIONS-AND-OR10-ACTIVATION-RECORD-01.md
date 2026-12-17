# WS6D-PAUSE-EXCEPTIONS-AND-OR10-ACTIVATION-RECORD-01

WS6-D Certified Implementation — Standing-Pause Exceptions and O-R10 Activation Record (IMP-D07..IMP-D10)
Authorising instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS6D-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 (§7)
Design predecessor: WS6D-D0-DESIGN-PACKAGE-D01-D24-01.md §D16; D0 Authority review (AD-1..AD-10 determinations)
Recorded: 2026-12-17, at WS6-D implementation entry, BEFORE any behavioural edit
Baseline at recording: HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, membership 399, X.M.8 LOCKED

This record is ADDITIVE EVIDENCE of the narrow exceptions and the activation act granted by commission §7 upon formal issue. It grants nothing beyond the commission text; no pause is lifted or released; the post-WS-6 forecast (0 full releases, 3 potential partial releases, 10 retained) remains a planning recommendation, not a disposition.

## 1. Pause #1 — NEW NARROW WS6-D EXCEPTION (GRANTED; IMP-D07)

The expired WS6-C pause #1 exception is NOT reused. A new, narrow WS6-D exception is granted for exactly:

- Explicit institutional-role carriage (authored Arbiter/Chairman appointment contracts).
- Bounded Arbiter adjudication under an explicit appointment contract (D0 D10).
- Chairman procedural execution (convene rounds, enforce ceilings, manage deliberation order, record procedural outcomes) with NO automatic casting vote, veto, override, appointment or escalation (D0 D11).
- Multi-round institutional deliberation under authored round ceilings with per-round governance revalidation (D0 D12).
- Authorised conflict resolution (CR-1 fail_explicit, CR-2 bounded_deliberation, CR-3 appointed_arbiter, CR-4 escalation; D0 D09).

Expiry: formal WS6-D closure (Authority-reserved). ADR-RX-01 implementation and unrelated handoff contracts remain PROHIBITED. Any capability outside the enumerated scope remains pause-#1 territory.

## 2. Pause #2 — CONTINUING-USE CONFIRMATION (IMP-D08)

Continuing use of the accepted canonical WS6-A/B/C cluster pathway is CONFIRMED sufficient for WS6-D. Not authorised: any new activation route, general unfencing, cluster nesting beyond accepted semantics, or distributed/mesh execution. WS6-D rides the accepted cluster dispatch boundary (`_execute_cluster_stage`).

## 3. Pause #5 — NARROW CCE INTEGRATION EXCEPTION (GRANTED; IMP-D09)

Permitted, and only:

- Wiring the EXISTING CCE engine (`cognition/consensus/engine.py`, frozen at `e0ce4ec9…`) through the authorised adapter (D0 D05/D05-A).
- Consuming the engine's ranking and veto evidence (document-level dissent ratio recorded alongside; member-level ratio authoritative for veto classification, INV-M1..M5).
- Preserving consensus-before-arbitration ordering (D0 D09 precedence).

Not permitted: general engine modification, unrelated cognition wiring, institutional authority bypass, or general consensus unfencing. Expiry: WS6-D closure unless separately extended by Authority.

## 4. O-R10 — EXPLICIT WS6-D ACTIVATION ACT (GRANTED; IMP-D10)

The explicit activation-authority act required by O-R10 is granted, bounded to:

- The approved CCE integration adapter boundary (engine frozen; adapter-only consumption).
- The institutional decision procedures ratified at D0 (three-mode architecture; Equal-Voice reuses the accepted WS6-C agreement evaluation logic unchanged; CCE engine remains the authoritative ranking implementation).

No other O-R10 territory is activated by this act. O-R10 itself remains binding outside this bounded grant.

## 5. All other standing pauses

The remaining ten standing pauses remain IN FORCE and untouched by this record. No pause disposition (lift, partial release, permanent release) is effected here; D7-era pause forecasts remain proposals for separate Authority acts.

## 6. Gate mapping

| Gate | Evidence |
|---|---|
| IMP-D07 | §1 above; commission §7.1 recorded verbatim in programme-history |
| IMP-D08 | §2 above; commission §7.2 |
| IMP-D09 | §3 above; commission §7.3 |
| IMP-D10 | §4 above; commission §7.4 |
