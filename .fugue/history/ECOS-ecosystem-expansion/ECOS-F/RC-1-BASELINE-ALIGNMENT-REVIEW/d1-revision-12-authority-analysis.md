# RC-1 Baseline Alignment Review — D-1
# Revision 12 Authority Analysis (RQ-1)

Review: AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 (ECOS-ecosystem-expansion)
Origin: RC-1 routed concern, ECOS-F:8:1 (D-CON-1 CR-3)
Status: DIAGNOSTIC — no baseline changed, no ruling amended
Date of analysis: 2026-11-27

---

## 1. R-1 verbatim

Ruling R-1 ("Register Baseline") is recorded at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/POST-7-RESTART/AUTHORITY-ECOS-F-POST-7-RESTART-CLOSURE-REVIEW-01.md` §3, L122–130:

> **R-1 Register Baseline**
>
> The Authority confirms:
>
> Register Revision 12 is the governing generation baseline for all successor ECOS work.
>
> Register Revision 11 remains supported solely for conformance exercise and historical compatibility purposes.
>
> No successor charter shall establish Revision 11 as its generation baseline.

R-1 was reaffirmed downstream by:

- **Charter approval D-2** — "Register Revision 12 remains the governing generation baseline for ECOS-F:8 … No ECOS-F:8 activity may establish Revision 11 as its generation baseline" (`ECOS-F/ECOS-F-8-charter-approval-determination-authority-act.md` L122–126).
- **Opening determination GC-3** — "Register Revision 12 remains the generation baseline" (`ECOS-F/ECOS-F-8-opening-determination-authority-act.md` L169).
- **Charter exclusion EX-9** — "Register Revision 11 generation baseline — prohibited (ruling R-1)" (`ECOS-F/ECOS-F-8-charter-evaluation-package/ECOS-F-8-charter-DRAFT.md` L210).

## 2. What kind of baseline did R-1 establish?

**Finding (RQ-1): R-1 established a generation/construction baseline — the register revision whose declared surfaces successor ECOS work must consume and generate contract data against. It is forward-looking, not historical, and not itself a conformance designation (the conformance role is assigned explicitly, and separately, to Revision 11).**

Classification: **generation baseline** (with construction-baseline effect). Not a historical baseline; not a conformance baseline.

**Fact:** R-1 does not define "generation baseline" anywhere in the act. Verified: the phrase occurs in the act only within R-1's three clauses (L122–130); no definition clause exists (`grep "generation baseline"` over the act: L126/L128/L130 context only).

**Fact:** The operative meaning is derivable from the executor records the ruling consumes. The realignment report that fed the ruling states, §2.3 (`ECOS-F/ECOS-F-post-closure-realignment-report-01.md` L184–195):

> "**Consequence for successor work:** ECOS successor charters must consume the revision-12 register and its generated contracts; they must not assume revision-11 surfaces as the working baseline."

and §2.4 (same file, L202):

> "Register Revision 11 as the governing register | **Superseded by RA** — revision 12 generated; rev 11 supported for conformance only"

**Fact:** The restart recommendation package asked the Authority to "Confirm Register Revision 12 as the generation baseline for all successor charters (Rev 11 conformance-only)" (`ECOS-F/POST-7-RESTART/AUTHORITY-RECOMMENDATION-PACKAGE-01.md` L96–97, L133), and the restart baseline carried the same settled constraint (`ECOS-F/POST-7-RESTART/RESTART-BASELINE-01.md` L61, L139).

**Fact:** The generation semantics are consistent with the register's own revision model — contract change enters only via owning-record amendment, then register amendment, then regeneration (`lattice/contracts/register.yaml` header L18–22, lattice repo; "WP-02 §6.1 V-1/V-2").

**Inference:** R-1's "generation baseline" therefore means: *the register revision against which successor ECOS charters consume generated contract surfaces and produce register declarations* — a generation/construction designation, exactly as consumed by ECOS-F:8's certification model (charter EX-9; GC-3) and by the :8:3 register-declaration obligation (ECOS-F:8:1 D-4/D-8 RC-1).

**Reasoning:** All three R-1 clauses operate on what successor work must be *built against* (generation baseline) and what older work may only be *exercised against* (conformance). Nothing in R-1 speaks to historical record-keeping. The downstream reaffirmations (D-2, GC-3, EX-9) uniformly use it as a generation/construction constraint.

Confidence: **HIGH (88)** — explicit ruling text plus consistent executor derivation records; the term itself is undefined in the act (noted), but the classification is supported by multiple Priority-1/2 sources in agreement.

## 3. Where did Revision 12 come from?

**Fact:** ECOS register revision numbering originates in the Canonical Contract Register (`lattice/contracts/register.yaml`, id CCR), whose revision is "the interchange-envelope revision (`{revision, type, object}`; E-VERSION discipline)" (`ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/ECOS-F-3-2-register-amendment-record.md` L43–49).

**Fact:** Revision 11 was the register position at ECOS-F:4 closure ("Register position: Revision 11 — 42 implemented / 0 derived", `ECOS-F/Tranche-4-Domain-Model-Realisation/closure-record.md` L514) and remained unchanged through ECOS-F:5, :6 and :7 ("Register Revision 11 UNCHANGED", `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/closure-record.md` L40, L171).

**Fact:** The 11 → 12 transition occurred 2026-11-26 during REGISTRY-ARCHITECTURE REAL-LAT-01 (PL-1 identity schema, PL-2 addressability): "Register revision 11 → 12 with full regeneration (generator change CR-8); revision 11 remains supported for old-revision conformance exercise" (`REGISTRY-ARCHITECTURE/RA-ADR-1/session-log.md` §26, L3513–3517), accepted by the RA Authority as finding F-LAT-1 "Revision-12 Realisation" (`REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REAL-LAT-01-SUBMISSION-01.md` §4 F-LAT-1, L122–148).

**Fact:** The realignment record that carried "Revision 12" into ECOS planning cited exactly that event and no later one: §2.3 cites "RA session-log §26, L3513–3517" as its sole register-revision evidence (`ECOS-F-post-closure-realignment-report-01.md` L184–188).

**Inference:** R-1's selection of Revision 12 rests on a revision-lineage observation that captured the REAL-LAT-01 bump (11→12) but did not account for the subsequent machinery-level register amendments of REAL-LAT-03 (12→13) and REAL-LAT-04 (13→14), both also executed 2026-11-26 and both inside the certified estate that R-1's own act certifies as unmodified and preserved (§7: "the certified Registry Architecture corpus remains unmodified", L261).

**Reasoning:** The realignment report's register evidence is exclusively §2.3's citation of the 11→12 event; no record between REAL-LAT-01 and R-1's issue mentions revisions 13 or 14 (verified across ECOS and RA authority records — see D-2 §3). The report was nevertheless produced against the certified closure estate, whose register is at revision 14 (`lattice/contracts/register.yaml` L29; certified hash in `AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` L96). This is characterised as an **incomplete lineage observation in the executor analysis**, not as an error in the ruling's operative intent — the intent (consume the post-RA generated contract estate, not revision-11 surfaces) is preserved under every revision the certified estate actually carries.

Confidence: **MEDIUM–HIGH (78)** — the lineage facts are HIGH (explicit register changelog + session-log records); the characterisation of *why* the report stopped at revision 12 is an inference from the cited evidence set (no record states the reason), and is labelled as such.

## 4. What R-1 did NOT establish

- R-1 did not establish a **historical baseline** — no clause addresses historical record interpretation.
- R-1 did not establish a **conformance baseline** for Revision 12 — conformance semantics attach to Revision 11 by explicit demotion ("remains supported solely for conformance exercise and historical compatibility purposes").
- R-1 did not define, restrict or freeze the register's future evolution — it fixes what successor ECOS work generates against, and is silent on register amendments occurring under the owning programmes' authority (as REAL-LAT-03/04 were).

## 5. Downstream consumption of R-1

| Consumer | Clause | Consumed as |
|---|---|---|
| ECOS-F:8 charter approval | D-2 (L122–126) | generation baseline reaffirmation |
| ECOS-F:8 opening determination | GC-3 (L169) | binding charter constraint |
| ECOS-F:8 charter draft | EX-9 (L210) | prohibition on rev 11 generation |
| ECOS-F:8:1 D-8 | RC-1 (L100) | routed concern origin |

All downstream consumers use R-1 identically: as a generation-baseline constraint. No consumer treats it as historical or conformance doctrine.

---

## D-1 conclusion

RQ-1 answered: **R-1 established a generation/construction baseline.** "Register Revision 12" designates the register revision whose declared surfaces successor ECOS work must consume and generate against, with Revision 11 explicitly demoted to conformance exercise and historical compatibility. The selection of the number 12 is traceable to the REAL-LAT-01 11→12 bump via the realignment record, which did not account for the certified estate's subsequent machinery-level register advances to revisions 13 and 14 (analysed in D-2).

Confidence: HIGH (88) on classification; MEDIUM–HIGH (78) on the incomplete-lineage characterisation (inference, labelled).
