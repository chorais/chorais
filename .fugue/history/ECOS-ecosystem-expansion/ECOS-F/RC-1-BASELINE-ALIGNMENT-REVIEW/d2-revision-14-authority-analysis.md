# RC-1 Baseline Alignment Review — D-2
# Revision 14 Authority Analysis (RQ-2)

Review: AUTHORITY-RC-1-BASELINE-DISPOSITION-REVIEW-01 (ECOS-ecosystem-expansion)
Origin: RC-1 routed concern, ECOS-F:8:1 (D-CON-1 CR-3)
Status: DIAGNOSTIC — no baseline changed, no ruling amended
Date of analysis: 2026-11-27

---

## 1. What the Canonical Contract Register Revision 14 is

**Fact:** The Canonical Contract Register (id `CCR`) is `lattice/contracts/register.yaml` — a single YAML source of truth plus generated derivatives (generated Go contract data, generated contract docs), owned by the `lattice-registergen` generator. Its header records `revision: 14`, `revised: "2026-11-26"`, and `supported_revisions: [1..14]` (`lattice/contracts/register.yaml` L29–30, L151, lattice repo).

**Fact:** The register's self-description subordinates it to owning records: "Derived artefact; no authority beyond the contracts; divergence resolves to the record (ADR-0140 Determination 11)" (`lattice/contracts/register.yaml` L26–28).

**Fact:** The register's own comment ledger (in-file changelog, L43–150) records every revision and its establishing event. Revision 14 is recorded verbatim as:

> "Revision 14: REGISTRY-ARCHITECTURE realisation (AUTHORITY-REAL-LAT-04, PL-5 registry-seam activation; ADR-0153). Machinery-level declaration only — no field or class contract change, no source record amended" (`lattice/contracts/register.yaml` L43–69)

## 2. Where Revision 14 originated and what authority established it

**Fact:** Revision 14 was produced inside the REGISTRY-ARCHITECTURE programme's commissioned realisation chain:

1. **Commissioning** — AUTHORITY-REAL-LAT-04-COMMISSION-01: "Execute: PL-5 Registry Seam Activation" (`REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REAL-LAT-04-COMMISSION-01.md` §1; receipt recorded at RA session-log §37, `REGISTRY-ARCHITECTURE/RA-ADR-1/session-log.md` L4654–4668).
2. **Execution** — REAL-LAT-04 register amendment "Revision 13 → 14": new `registry_seam:` machinery block (regime RG-1, designation rule, modes, `failure_classes: [FF-4]`, six bounds including register pinning) (`REGISTRY-ARCHITECTURE` work-dir `REAL-LAT-04/D-REAL-LAT-16-implementation-changes.md` L18, L47–48; behavioural delta ledger `REAL-LAT-04/D-REAL-LAT-15-behavioural-delta-analysis.md` L10).
3. **Authority acknowledgement** — AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01 acknowledges the advance generically: "D-5 Revision-Pin Advance — ACKNOWLEDGED", "D-6 Corpus Pin Advance — ACKNOWLEDGED", and determines "all recorded behavioural changes fall within the scope explicitly authorised by AUTHORITY-REAL-LAT-04-COMMISSION-01. No unexplained behavioural delta has been identified." (`REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01.md` L269–299).
4. **Certified preservation** — AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01 §8 directed source-control preservation of the accepted realised state (`REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-REVIEW-01.md` L301–322); lattice commit `68f3ae6` (2026-11-26, "Preserve accepted REGISTRY-ARCHITECTURE realisation state (Lattice, PL-1..PL-5)") carries the revision-14 register; AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01 fixes that commit's hash as the certified lattice state (`REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.md` L36–40, L92–98 — hash `68f3ae61f70977a72ae80aa5e1a515fb2a293db3`).

**Fact:** The certified estate consumed by ECOS's own restart records the same position: RESTART-BASELINE-01 records the lattice closure state and hash (`ECOS-F/POST-7-RESTART/RESTART-BASELINE-01.md` L31–41).

**Finding (RQ-2, part 1): Revision 14 originated as the REGISTRY-ARCHITECTURE REAL-LAT-04 (PL-5 Registry Seam Activation, ADR-0153) machinery-level register amendment, executed 2026-11-26 under AUTHORITY-REAL-LAT-04-COMMISSION-01.**

**Finding (RQ-2, part 2): The authority that established it is the REGISTRY-ARCHITECTURE programme authority, through the commissioned execution chain and the submission-review acknowledgement (D-5/D-6 ACKNOWLEDGED; behavioural changes "within the scope explicitly authorised"), with the resulting state certified and hash-preserved by AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.**

Confidence: **HIGH (90)** — every link in the chain is an explicit, citable record; no step is inferred.

## 3. Documentary observation: revisions 13 and 14 are not numerically named in RA authority acts

**Fact:** The RA submission-review acts for REAL-LAT-03 and REAL-LAT-04 do not name revisions 13 or 14 numerically; the acknowledgement is generic ("Revision-Pin Advance", "Corpus Pin Advance") (`AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01.md` L269–281). Revisions 12→13 and 13→14 are recorded numerically only in the work-dir implementation records (`REAL-LAT-03/D-REAL-LAT-10-implementation-changes.md` L21; `REAL-LAT-04/D-REAL-LAT-16-implementation-changes.md` L18) and in the register's own changelog.

**Fact:** No RA authority act numerically *adopts* Revision 14 by number. However, the certified closure act binds the revision-14 state normatively by hash: the certified lattice commit `68f3ae6` **is** the revision-14 register tree (`register.yaml` `revision: 14` at that commit, verified).

**Assessment:** This is a **documentary granularity gap** (acknowledgement by category rather than by number), not an authority gap — the certification act fixes the exact realised state, and the register's changelog attributes each revision to its establishing authority act by name. No revision 13/14 evidence exists outside the commissioned chain.

Confidence: **HIGH (87)**.

## 4. Relationship to Registry Architecture certification

**Fact:** The certified Registry Architecture estate **is** the revision-14 estate. The closure act's fixed hash (`68f3ae6…`) resolves to a working tree whose register is at revision 14; every generated contract doc in that tree is headed "Generated by lattice-registergen v1.0.0 from Canonical Contract Register revision 14 (2026-11-26)" (`lattice/docs/contracts/generated/*.md` headers).

**Fact:** The corpus relationship is unchanged across revisions 12–14: each bump was a machinery-level register amendment with "no field or class contract change, no source record amended" (register changelog L45, L72–73, L93; `D-REAL-LAT-10` L21; `D-REAL-LAT-16` L18). The corpus (ADR-0151..ADR-0159) is immutable and untouched ("Corpus freeze: ADR-0151..ADR-0159 immutable", `RESTART-BASELINE-01.md` L129–130; R-1's own act §7 L261).

**Finding:** Registry Architecture certification and Revision 14 are the same object: the certified estate's register revision is 14. Treating Revision 14 as authoritative is consuming the certified estate exactly as realised; treating Revision 12 as the live construction baseline would require reaching behind the certified closure state.

Confidence: **HIGH (90)**.

## 5. Relationship to Registry Seam behaviour

**Fact:** The seam pins Revision 14 as a construction constant and refuses every other revision:

> "The seam is constructed once over `registergen.LoadContractSource()` and is immutable; every consultation occurs against the pinned revision (`registryseam.RegisterRevision = 14`; construction refuses any other revision — register-pinning bound)." (`REGISTRY-ARCHITECTURE` work-dir `REAL-LAT-04/D-REAL-LAT-13-registry-seam-design.md` L92)

**Fact:** This is enforced in code and contract alike:

- `lattice/internal/registryseam/seam.go` L52–59 ("The seam refuses construction against a register source at any other revision") and L187–192 ("register seam: register revision %d is not the pinned revision %d; fail closed").
- The register's own `registry_seam:` bounds: "Register pinning: every consultation occurs against the pinned register revision; the seam refuses construction against a register whose revision is not the pinned revision (fail-closed)" (`lattice/contracts/register.yaml` L461–464), with the regime note "The pinned register revision IS the declared version of the consulted authority" (L413–419).

**Fact:** The pin is a construction gate, not a resolution-time read: the seam does not dynamically adopt a register's current revision; construction against any non-pinned revision is refused. Advancing the pin requires a register amendment plus code/test pin updates (`D-REAL-LAT-16` L47–48).

**Finding:** Revision 14 is constitutive of Registry Seam behaviour — the seam as certified exists only against revision 14. There is no functioning configuration of the certified estate in which the seam consults a revision-12 register.

Confidence: **HIGH (92)** — design record, contract bounds, implementation and tests all agree.

## 6. Behavioural vs documentary status of the revision value

**Fact:** The revision value is behaviourally load-bearing: seam construction refusal (above), executor construction pins (`lattice/internal/assessment/assessment.go` L64–71, L136–142; `lattice/internal/determination/determination.go` L36–43, L159–165 — both fail closed off the pinned revision), envelope validation gate (documents declare their production revision; unknown revisions are structural non-conformance — `register.yaml` L39–42; generated validator accepts only `supportedRevisions` = [1..14], `lattice/internal/contract/gen/latticecontracts_gen.go` L1595–1607), and seam outcome provenance (every `Outcome` carries the pinned consultation revision, `seam.go` L139–158).

**Fact:** The 12→14 *content* change was machinery-level: "no field or class contract change" (changelog L45, L72, L93); D-REAL-LAT-15 classifies the deltas as corpus re-derivation events with document semantics unchanged except the newly declared machinery (D-1..D-7, `D-REAL-LAT-15-behavioural-delta-analysis.md`).

**Finding:** The revision number is a **behavioural construction/envelope gate**; the 12→14 increment itself is a **machinery-level declaration change** (see D-3). Both classifications are needed and are not in tension.

Confidence: **HIGH (90)**.

---

## D-2 conclusion

RQ-2 answered: **Revision 14 is the register revision produced by the REGISTRY-ARCHITECTURE REAL-LAT-04 "Registry Seam Activation" realisation stage (ADR-0153), established through AUTHORITY-REAL-LAT-04-COMMISSION-01 → commissioned execution → AUTHORITY-AD-REAL-LAT-04-SUBMISSION-01 (pin advance acknowledged, deltas ruled within authorised scope) → certified and hash-preserved by AUTHORITY-REGISTRY-ARCHITECTURE-CLOSURE-01.** It is the certified estate's register revision; the Registry Seam is construction-pinned to it and refuses every other revision; revisions 12 and 13 remain envelope-supported for persisted-record conformance.

Confidence: HIGH (90).
