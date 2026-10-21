# ROADMAP ADDENDUM — HITL-3 Programme Lineage Correction and Successor Establishment

**Status:** RATIFIED WITH AMENDMENTS — addendum of record
**Amended instrument:** `conversation_history/RC-Journey/HITL-3-to-RC-Alignment.md` (amended by ratified addendum per that document's own drift-rooting rule, §9.2 L386–394: "this document is amended by ratified addendum — milestones are extended, never silently bypassed")
**Application status:** NOT APPLIED — this record is the addendum of record only. Per the ratifying authority, no roadmap artefact is modified by this record; the in-document edits are queued as the authority-directed application schedule (§7).
**Authority:** figurativelycthulhu — Tech Lead. Decision received 2026-10-12 and recorded verbatim (§1). The statement carries no explicit signature or date line — recorded as received; authority identity follows the programme's ratification-authority convention (`ratification-record.md`; `closure-authority-record.md`; `V2_RESOLUTION_RECORD.md` §10; `PROMOTION_APPLICATION_RECORD.md` §1).
**Amendment basis:** A1–A8 of the Draft Addendum Review (2026-10-12), applied as directed by the ratifying authority.
**Dating caveat:** FM-10 — all dates in this record are system-clock readings recorded 2026-10-12; the dating-authority question remains open (`BASELINE_REVIEW.md` §Methodology Questions Q8; `PROMOTION_APPLICATION_RECORD.md` §10).

---

## 1. Ratified Authority Decision (verbatim, as received)

```text
Authority Decision

Roadmap Addendum

Status:
RATIFIED WITH AMENDMENTS

Apply amendments A1–A8 from the
Draft Addendum Review.

Do not yet modify any roadmap artefact.

Produce:

ROADMAP_ADDENDUM_HITL-3_LINEAGE.md

as the ratified addendum of record.

The output must include:

- executed milestone restatement
- Batch P establishment
- HITL-3 completion condition updates
- RC identifier correction
- residual-routing corrections
- CLI Mode B disposition
- xm8 ownership/disposition model
- ECOS entry gate

The addendum must contain the
required path-and-locator citations
identified by amendment A1.

The addendum must preserve:

- historical tranche records
- closure records
- ratification records
- roadmap history

The addendum shall amend roadmap
interpretation and future planning
only.

Do not apply edits directly to:

HITL-3-to-RC-Alignment.md

Do not modify existing roadmap files.

Create only the addendum record.

After generation, provide a readiness
assessment indicating whether the
addendum is ready for authority-
directed application.
```

---

## 2. Purpose and Preservation Boundaries

**Purpose** (as ratified):

- reconcile roadmap milestones with executed tranche history;
- establish the successor tranche following Batch O;
- remove identifier ambiguity;
- preserve historical lineage without rewriting prior records.

**Preserved — untouched by this record:**

- historical tranche records (all `conversation_history/HITL-3/` tranche directories, including protected Batch O records, `DECOR.md` L139–141);
- closure records and ratification records (cited in §3 exactly as they exist);
- roadmap history — the superseded planned definitions remain part of the roadmap document until the §7 application executes, and remain recoverable thereafter through the restatement tables in §3, which quote them;
- `.fugue/state/` and `archive/` (always protected).

**Amendment scope:** roadmap interpretation and future planning only. This record creates no authority, opens no tranche, authorises no implementation, and modifies no existing file. `HITL-3-to-RC-Alignment.md` is not edited by this record.

---

## 3. Executed Milestone Restatement (Part 1, as amended by A1)

The executed tranche records are the authoritative description of actual programme activity. Where the roadmap's planned definition differs from the executed tranche, the planned description is superseded as a description while the milestone's position in programme lineage is preserved.

| Milestone | Roadmap planned definition (locator) | Executed as | Closed | Closure instrument (as it exists) | Evidence (path + locator) |
|---|---|---|---|---|---|
| K | Persona Grammar Hardening & Persona Lowering (roadmap §2, L39–116; already recorded CLOSED, §9.1 item 1) | Same | 2026-09-24 | Session-log closure declaration with full-suite k7 state | `conversation_history/HITL-3/Batch-K/HITL-3-BATCH-K-SESSION-LOG.md` §18.4 L2173–2176; predecessor citation in `Batch-L/HITL-3-BATCH-L-SESSION-LOG.md` L21 (k7, zero residuals) |
| L | Domain Remediation & RC Stabilization (§3.1 L122–130) | Same — "Batch L — Domain Remediation & RC Stabilization" | 2026-09-24 | No standalone closure record exists; closure evidenced by the successor tranche's own record (pre-Fugue-chain governance shape) | Formal name: `Batch-L/HITL-3-BATCH-L-SESSION-LOG.md` §1 L15. Closure: `Batch-M/session-log.md` §1 L23 — "CLOSED 2026-09-24, 100% green (`tests/results/HITL-3/Batch-L/testsuite-L6.json`)". Note: the Batch L log's own header status line (L6, "OPEN — PHASE L.0 COMPLETE") is the opening-state snapshot of an append-only log; the closure fact rests on the Batch M citation |
| M | Grammar Unification & Cognition Engine Integration (§3.2 L130–137) | Same — "Batch M — Grammar Unification & Cognition Engine Integration" (M-R4) | 2026-10-06 | Tech-lead closure and certification ruling, verbatim in the session log | `Batch-M/session-log.md` §39 L8532–8566 ("Batch M is now COMPLETE and CLOSED"; Single-Persona Cognition Runtime "CERTIFIED — WITH DEFERRED ITEMS"; authority fig/figurativelycthulhu); cross-cited at `Batch-N/closure-record.md` §Historical Context L47 |
| N | Runtime Contract Consolidation (§3.3 L137–143) — **superseded** | **Production Cognition Materialisation** | 2026-10-08 | Full Fugue record set (reconciliation, ratification, closure) | `Batch-N/closure-record.md` L1–4 (formal name, date), L29 (ratification-record.md, RATIFIED 2026-10-08); cross-cited at `Batch-O/closure-record.md` §Historical Context L51 |
| O | Full-System Determinism & SHA Pinning (§3.4 L143–149) — **superseded** | **Cluster Materialisation & Execution** | 2026-10-12 | Full Fugue record set (reconciliation, ratification, closure) | `Batch-O/closure-record.md` L1–7; `Batch-O/ratification-record.md` §Ratification Status L109–111; roadmap replacement effected by the O-R2 amendment (`Batch-O/DECOR.md` L13) |

**Governance-shape note (recorded honestly, not silently normalised).** Batch K/L/M closures predate the Fugue skill chain: their closure instruments are verbatim authority rulings recorded in their session logs (M §39; K §18.4). Batch N/O closures carry the full Fugue closure/ratification record set. Both shapes are programme-record evidence, and HITL-3 completion condition 1's "full session logs and ratified rulings" is evidenced in both.

**Supersession basis.** The Batch N and Batch O executed definitions supersede the roadmap's planned descriptions per each tranche's own records and the O-R2 roadmap-amendment pattern (`Batch-O/DECOR.md` L13; Batch O reconciliation Routing row 14, `Batch-O/SUCCESSOR_INPUTS.md` §2 — "disposition of the replaced scope is not Batch O work"; recorded here as the separate-authority roadmap matter it was routed as).

---

## 4. Successor Establishment (Part 2, as amended by A2)

A successor milestone is established **after Batch O and before the HITL-3 formal closure node** (roadmap §3.5 diagram L151–158; §8.2 L350–351) — the insertion point is inside HITL-3, not merely "before RC".

| Field | Value |
|---|---|
| Identifier | **HITL-3 Batch P** (identifier released by §6 of this addendum) |
| Name | **Governed Cluster Capability Completion** |
| Purpose | Complete governed cluster cognition as an LLM-executing and deployment-reachable capability while retiring remaining HITL-owned capability and governance debt before ECOS. |
| Status | PLANNED |
| Authority | NOT YET OPENED |

**Effects boundary.** This establishment creates no charter approval, no opening authority, no work units, and no implementation authorisation. Charter approval remains a separate authority decision (Successor Formation Review §2 action 1); opening proceeds only through `fugue-tranche-open` with a verbatim A1/A2/A3 capture (Successor Formation Review §6). The establishment records the milestone; it does not approve the draft charter.

---

## 5. HITL-3 Completion Conditions (Part 3, as amended by A3/A4)

Restated interpretation of roadmap §3.6 (L160–173) using executed-programme evidence. The restatement applies to the roadmap document at application (§7 edit 4).

**Condition 1 — AMENDED (A3).** Batches L, M, N, O **and P** are closed with full session logs and ratified rulings. (Evidence map per §3; Batch P's closure evidence will be its own record set at closure. As originally written the condition listed L/M/N/O only — a final tranche cannot stand outside its own programme's closure condition.)

**Condition 2 — as ratified, sharpened by A4.** Satisfied only when the post-Batch-M grammar state and gate posture are evidenced in the programme record. Named evidence sources for that citation:

- `Batch-M/session-log.md` §2 rulings table, M-R1 (L46): the grammar gate was reopened **exclusively** for Batch M surfaces; "No other surfaces may mutate grammar";
- `Batch-K/HITL-3-BATCH-K-SESSION-LOG.md` §18.4 (L2173–2176): the gate stood CLOSED at Batch K closure;
- `Batch-M/session-log.md` §39 (L8532–8566): the closure/certification ruling;
- the M.1 grammar-contract validation record: full suite 17,443/17,443 (`Batch-M/session-log.md` header L6; `tests/results/HITL-3/Batch-M/testsuite-M1.json`).

**Status note (honest).** A standalone post-Batch-M "grammar gate re-CLOSED" declaration is **not located** in the reads underlying this addendum. Condition 2 exists precisely to force that citation at Batch P closure; until it is cited from the Batch M record set, condition 2 is **UNSATISFIED-BY-EVIDENCE** — not waived, and not satisfied by silence.

**Condition 3 — RE-SCOPED (as ratified).** From:

> "Full-system determinism is SHA-pinned and verified end-to-end"

to:

> "Deterministic governed cluster execution is evidenced end-to-end by recorded corpus validation, deterministic replay evidence, trace-envelope equality checks, and accepted capability assessment."

Executed-evidence basis (each cited from accepted Batch O records): corpus sha256 ledger with 252/252 cross-check (`BATCH_O_CAPABILITY_ASSESSMENT.md` §10 item 6, citing o6 evidence L21–44, L252); double-run determinism equalising payload, trace hash and envelope id (assessment §7 L181, citing `determinism.json` L2–21); deterministic trace events carrying the run's own data (assessment §7 L184); accepted capability statement ("Governed deterministic cluster cognition has been materialised and demonstrated end-to-end within the authority boundaries of Batch O" — `ratification-record.md` L66–71).

Artifact-set-wide SHA pinning is **delegated to RC** as already scheduled by roadmap §7 items 1–2 (L315–319: "RC freeze: … manifest-locked (SHA-pinned) artifact set"; "Determinism validation: full-suite determinism proof under pinned artifacts").

**Condition 4 — as ratified.** Satisfied when the full suite is green, or all residual failures possess a ratified disposition and a recorded owner.

**Condition 5 — unchanged.** A closure record is written to the HITL-3 programme log, and the DECOR lineage for ECOS is established.

---

## 6. RC Identifier Correction (Part 4, sharpened by A8)

The roadmap references "RC (Batch P)". **This designation is retired.**

Future references shall use **RC**, unless replaced by a future ratified roadmap amendment. This releases the identifier **Batch P** for HITL-3 successor use (§4).

Roadmap locators carrying the retired designation (to be edited at application, §7):

- §7 heading — "## 7. RC (Batch P)" (L311);
- §8.1 canonical chain — "… → RC (Batch P)" (L338);
- §8.2 diagram node — "Batch P — RC" (L362);
- §9.1 milestone item 12 — "Batch P (RC)" (L384).

---

## 7. Application Schedule (A8 — mechanical edits for the authority-directed application step; NOT performed by this record)

Per the ratifying authority, no roadmap artefact is modified by this record. The following edit manifest is queued for a separate authority-directed application, at which point every edit is verified by post-application re-read of the edited locator; any divergence between applied text and this addendum of record is a surfaced contradiction, and this record remains authoritative.

| # | Roadmap locator | Edit |
|---|---|---|
| 1 | §3.5 diagram (L151–158) | Insert the Batch P node: `O --> P[...] --> CLOSE` — Batch P sits between Batch O and HITL-3 formal closure |
| 2 | §3.3 (L137–143) | Restate Batch N as executed ("Production Cognition Materialisation", CLOSED 2026-10-08) per §3, with citations; planned text superseded as description, lineage position preserved |
| 3 | §3.4 (L143–149) | Restate Batch O as executed ("Cluster Materialisation & Execution", CLOSED 2026-10-12) per §3, with citations |
| 4 | §3.6 (L160–173) | Restate the five completion conditions per §5 (condition 1 includes P; condition 2 evidence sources named; condition 3 re-scoped with RC delegation) |
| 5 | §7 heading (L311) | "## 7. RC" — retire "(Batch P)" |
| 6 | §8.1 (L335–340) | Canonical chain: HITL-3 (K → L → M → N → O → P) → ECOS (A → … → I) → HITL-4 → GOV → RC |
| 7 | §8.2 (L342–363) | Insert P node (`O --> P --> CLOSE`); rename the RC node "Batch P — RC" → "RC" |
| 8 | §9.1 (L369–386) | Items 2–5: Pending → Closed, executed definitions + citations per §3; insert Batch P milestone row (PLANNED) after item 5; item 6 (HITL-3 formal closure) updated to post-P; item 12 → "RC" |
| 9 | §9.4 (L405–421) | Alignment summary chain restated (through Batch P; RC unlabelled) |

**Application discipline.** No git commit unless the authority directs it (standing no-unsolicited-commits rule; `PROMOTION_APPLICATION_RECORD.md` §9 precedent). FM-10 dating caveat applies to all recorded dates.

---

## 8. Residual Routing (Part 5, as amended by A5/A6/A7)

The following items are explicitly removed from HITL-3 tranche scope and assigned to their recorded owners/destinations. **Routing records ownership and destination; it authorises no work.**

| # | Item | Disposition model | Destination / owner | Basis (citations) |
|---|---|---|---|---|
| 1 | **xm8 lockdown manifest re-freeze** | Two-layer model (A5). **Decision ownership: EXTERNAL** — the authority owning the xm8 lockdown manifest. **Residual disposition: WITHIN HITL-3** — condition 4 still binds: either the owning authority executes the re-freeze (suite goes green) or the residual enters Batch P reconciliation as a **ratified drift with the manifest-owning authority recorded as owner**. Recommended timing: the decision is recorded before Batch P opening (Successor Formation Review entry precondition G7), so the suite can pursue green | The authority owning the xm8 lockdown manifest (identity not named in the records underlying this addendum — recorded as the owning authority per grant 2) | `Batch-O/SUCCESSOR_INPUTS.md` §2 row 16; reconciliation grant 2 (`Batch-O/reconciliation-report.md` §Open Decisions L210–229 per SUCCESSOR_INPUTS §1 L20; resolution recorded §O.17); `BATCH_O_CAPABILITY_ASSESSMENT.md` §9 L228–233 (three failing pins — `chorais/governance_metadata_family.py`, `chorais/runtime/persona_executor.py`, `chord/parser/generated/ChordLexer.py`; consistent with Batch N-era changes; disjoint from Batch O's blast radius); Batch M xm8 re-pin artefacts (`Batch-M/xm8-hash-audit-post-repin-*.txt` — the manifest's last recorded re-pin activity). **This item is NOT removed from condition 4** — only its decision ownership is external |
| 2 | **Artifact-set-wide SHA pinning** | Removed from HITL-3 completion criteria | **RC** | Roadmap §7 items 1–2 (L315–319); condition 3 re-scope (§5 above) |
| 3 | **Roadmap housekeeping activities** | Removed from tranche scope | **Governance maintenance**, unless explicitly absorbed by an approved tranche charter | O-R2 boundary (`Batch-O/DECOR.md` L13); Routing row 14 (`Batch-O/SUCCESSOR_INPUTS.md` §2) |
| 4 | **CLI Mode B transport wiring (+ N1 §9 R1 scope slice)** | **Disposition: re-routed to the ECOS entry-debt register** (§9). The disposition is exercised by the Batch P opening A3 verbatim decision, which records it verbatim. A third deferral into a non-existent HITL-3 successor is unavailable — Batch P is the final HITL-3 tranche | **ECOS entry-debt register** (destination recorded by this addendum; exercised at Batch P opening) | Routing row 9 (`Batch-O/SUCCESSOR_INPUTS.md` §2, §3); deferred twice by recorded authority — Batch O A3 verbatim ("CLI Mode B transport wiring: DEFERRED to charter evaluation", preserved at `Batch-O/state/active-tranche.md` L103–105) and confirmed OUT OF SCOPE by Batch O charter evaluation (`Batch-O/SUCCESSOR_TRANCHE_CHARTER.md` §7 row 1, L191); the same class was deferred at Batch M closure ("production transport wiring; production governance-ingress writer", `Batch-M/session-log.md` §39 L8550–8555) |
| 5 | **ECOS entry-debt register** | Established: every capability/governance item explicitly not done by HITL-3 carries a recorded destination and owner at Batch P closure — absorbed, re-routed with a recorded post-HITL-3 destination, or ratified as drift. Minimal debt is catalogued debt, not silent debt | Recorded at Batch P closure; gate condition in §9 | Successor Formation Review §8 (ECOS completion criteria); §9 below |

---

## 9. ECOS Entry Gate (Part 6, as amended by A7)

ECOS consideration may occur only after **all** of the following:

1. **Batch P capability assessment** — produced and accepted;
2. **Batch P reconciliation** — complete;
3. **Batch P ratification** — recorded;
4. **Batch P closure** — recorded;
5. **Terminal disposition of every remaining HITL-directed capability remainder** — terminal disposition means: absorbed into Batch P scope and evidenced, re-routed with a recorded post-HITL-3 destination and owner, or ratified as a recorded drift item. No remainder may carry the destination "HITL-3 successor";
6. **The ECOS entry-debt register recorded** (§8 item 5) — every explicitly-not-done item carries destination and owner;
7. **This addendum applied to the roadmap document** — the §7 application schedule executed and verified, so ECOS opens against a coherent roadmap lineage.

This addendum creates no authority, opens no tranche, and authorises no implementation. Historical tranche records remain the authoritative source of executed work.

---

## 10. Determinations Summary (Known / Inferred / Unknown)

| Item | Classification |
|---|---|
| Executed formal names and closure dates, Batches L, M, N, O | **KNOWN** — cited at source (§3 table) |
| Closure instrument shapes (session-log rulings for K/L/M; Fugue record sets for N/O) | **KNOWN** — §3 governance-shape note |
| Roadmap locators for all scheduled edits | **KNOWN** — verified by direct read (§6, §7) |
| Batch O executed-evidence basis for condition 3's re-scope | **KNOWN** — §5 citations |
| Mode B deferral chain (two recorded deferrals + Batch M closure deferral of the same class) | **KNOWN** — §8 row 4 |
| xm8 failing-pin facts and blast-radius disjointness | **KNOWN** — §8 row 1 |
| Standalone post-Batch-M grammar-gate re-closure declaration | **UNKNOWN** — condition 2 forces the citation at Batch P closure; UNSATISFIED-BY-EVIDENCE until then |
| Identity of the xm8 manifest-owning authority | **UNKNOWN** — recorded as "the authority owning the xm8 lockdown manifest" per grant 2; never named in the reads underlying this addendum |
| All dates | Subject to FM-10 (system clock) |

**Confidence: 85 (HIGH).** Explicit evidence exists at every load-bearing point; multiple authoritative artefacts agree; the two UNKNOWNs are explicitly gated conditions inside the addendum's own structure, not unsupported claims. No contradiction was surfaced during preparation: the executed restatements agree with every tranche record read, and the roadmap's stale descriptions are recorded divergences (Batch O Routing row 14) that this addendum resolves by design.

---

## 11. Completion Statement

This record is the ratified addendum of record, created under the authority decision recorded verbatim in §1. It amends roadmap interpretation and future planning only; it modifies no existing file, alters no historical tranche, closure, or ratification record, and preserves the superseded roadmap definitions as history (quoted in §3). The in-document edits await the separate authority-directed application defined in §7. The readiness assessment accompanying this record is provided separately, as directed.

**End of Addendum.**