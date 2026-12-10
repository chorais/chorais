# CE-D4 — Documentation Lineage Enhancement (Coverage Enrichment)

**Commission:** AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-01 §4 (CE-D4), §7 (future documentation must answer What/Why/Where-implemented/Where-demonstrated/How-replayed from accepted evidence); AC-CE-5
**Executor filing:** CANDIDATE — 2026-12-10 · lattice HEAD `c071e980` · no Go modification in this cycle (G-11 preserved); no commits/merges/tags (G-12 preserved)
**Inputs of record:** CE-D1 matrix, CE-D2 gap register, RTM-4 documentation matrix, CEM-D3 documentation-generation readiness, LV-D2..D6 lens filings
**Status:** CANDIDATE — nothing self-ACCEPTED.

---

## 1. Purpose

Documentation lineage = the recorded chain **accepted evidence → documentation claim**. The commission's §7 objective requires that future documentation generation (WS-G surfaces included) never asserts a capability without a traversable path to accepted evidence. This deliverable records the lineage spine and the consolidations needed to keep it intact.

## 2. The lineage spine of record

| Layer | Artefacts | Role |
|---|---|---|
| Evidence estates | `lattice/tests/results/ECOS/ECOS-F/Tranche-15..16-*/…` run directories (journals, captures, digests, verification scripts) | The ground truth — write-once, sha256-inventoried |
| Traceability matrices | RTM-1..6, RTM-LRV2-1..8, CEM-D1..D3 | Connect capabilities ↔ estates ↔ examples ↔ documentation |
| Canonical examples | CAN-1..CAN-12 + corroborating corpus (RTM-3); EX-LLV1..5 (provisional) | The teachable slices of the estates |
| Dispositions | Accepted Authority acts across LRV / LRV2 | The only source of "accepted" status |
| Future docs | WS-G surfaces, generated docs | Must cite downward, never assert upward |

## 3. Five-question lineage map (commission §7) — per concern, from accepted evidence

| Concern | What is it? | Why does it exist? | Where implemented? | Where demonstrated? | How can I replay it? |
|---|---|---|---|---|---|
| Perspective | A truth-model + conditioning surface carried into generation | So the same evidence can be understood under different, declared truth models | Runtime perspective types + `generation.Conditioning` (PC-02 chain of record) | EX-SUN (CAN-1), EX-L3 (CAN-9), PC-02 differential estate | S6A/EX-SUN replay families; PC-02 estates |
| Lens | A declared vocabulary + conditioning surface that changes what understanding notices | So the observer's declared concern changes formation, traceably (RL-1..3 chain) | `internal/lens/` (conditioning.go:155–164 order-sensitive digest; execute.go), `internal/generation/echo.go:366–380` | LV-02 corpus: s-gov vs s-none, o1-govpre vs o1-pregov, L8 conflict arms; EX-LLV1..5 | LV-02 run-01 arms (11 replay entries each); surface capture `understand-d4-stack.txt` |
| Confidence Family | The family bounding assertion posture | So interpretations assert within declared confidence bounds | Runtime confidence-family handling (Tranche-15 foundations; OA-D3 continuity of record) | Exercised within EX-SUN/EX-P1..P4 estates (no dedicated example — CE-D3 EX-CONF planned) | Via those estates' replay families; dedicated replay pending EX-CONF |
| Interpretation | The formed reading of evidence | So knowledge is derived, not asserted | Understanding/proposal/candidate formation chain | EX-P1..P4 (CAN-3..6), EX-B1/B2, EX-F1..F4 | S6A/S7/S9 replay families |
| Knowledge Status / Evolution | How knowledge records change state over time | So knowledge can evolve without losing lineage | Evolution/supersession handling; RTM-LRV2-2/3 estates | EX-P5 (CAN-2); OUV-1/OUV-2 estates | EX-P5 replay twins; OUV-1/2 replay evidence |
| Governance | The intake, boundary and review of formed knowledge | So formation never bypasses authority (RS-15: conditioning is a condition, never a governance surface) | Governance intake path; J-13 boundary | EX-L4/L6 (CAN-10/12), OUV-6; J-13 present in every LRV2/LV-02 arm | OUV-6 replay evidence; any LV-02 arm journal |
| Recovery | Deterministic recovery of interrupted or failed generation | So operational interruption never produces unrecorded state | Recovery path (attempt-1 acceptance pattern of record) | EX-L5 (CAN-11); OUV-5; recovery attempt 1 in every live LV-02 arm | EX-L5 estates; OUV-5 replay evidence |
| Stewardship | Who/what holds, holds-forward and attests knowledge | So custody is visible across the lifecycle (OUV-6 §5) | Stewardship continuity model; service-nomenclature stewardship model | OUV-6 stewardship determination; LV-02 stewardship corpus (live E4) | LV-02 stewardship arms; OUV-6 replay evidence |
| Exchange | Governed movement of understanding across services | So understanding can move without losing attribution or lineage | Model-1 Exchange Fabric (WSF-D7-OD1 realisation; RTM-LRV2-1) | OUV-4 cross-service estate (no dedicated canonical — CE-D3 EX-EXCH planned) | OUV-4 replay evidence; dedicated replay pending EX-EXCH |
| Replay | Bit-faithful re-execution of recorded runs | So every claim is independently re-verifiable | Replay doctrine (unchanged through all realisation cycles) | RTM-2 all estates; LV-02 L1 replay-integrity checks | Every estate's replay family |

## 4. Consolidations required (lineage hygiene)

1. **CEM-D1 extension-row consolidation** — B4 (lens chain) is the accepted base row; B21 (live lens validation) and the RL-1/RL-2 extension rows exist as *proposed* rows in RL1-D5/RL2-D5, not yet spliced into the CEM-D1 file of record. Consolidation should ride the LV-02 disposition so accepted status precedes consolidation.
2. **RTM-LRV2-9 (LV-02 corpus)** — the LV-02 corpus has digest-table + sha256 traceability but no named RTM row; a candidate RTM-LRV2-9 row file (pattern of RTM-LRV2-7/8) should be prepared with the LV-02 disposition.
3. **Invocation-posture documentation** — GAP-7: the harness invocation surface must state that lens conditioning requires `-multi-perspective` (single-run mode silently omits conditioning). This belongs in future agent-facing docs (CE-D5) and lens authoring guidance.
4. **Vocabulary-overlap guidance** — GAP-6: family term sets are distinct but not disjoint; future lens authors should declare complete sets + reasoning emphasis, not rely on a single stem.
5. **CE-D1 refresh after EX-CONF/EX-EXCH** — rows 3 and 11 move Partial → Fully; the five-question map rows for Confidence Family and Exchange gain replay paths.

## 5. Traceability rule going forward (AC-CE-5)

Every documentation claim must carry: the capability name, the RTM/CEM row, the canonical example designation, and the replay path — all resolvable to accepted evidence. Documentation may cite CANDIDATE material only with the CANDIDATE label visible; it may never present candidate material as accepted.
