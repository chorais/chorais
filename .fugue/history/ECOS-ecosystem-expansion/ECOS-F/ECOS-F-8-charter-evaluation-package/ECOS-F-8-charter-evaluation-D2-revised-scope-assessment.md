# ECOS-F:8 Charter Evaluation — D2 Revised Scope Assessment

> **INTER-TRANCHE REVIEW ACTIVITY — ADVISORY.** No authority is granted;
> no tranche is opened; no work unit is commissioned. Date: 2026-11-27.

## 1. Object of assessment

TRANCHE-REFORMULATION-01 §3.1 (ECOS-F:8 — Understanding Services on the
Certified Registry Architecture, verdict SUBSTANTIAL REVISION), ACCEPTED
as the current planning baseline by closure finding F-3 and **as amended
by ruling R-4** (RE-EVALUATE execution machinery formally routed to
ECOS-F:9 and removed from consideration as an ECOS-F:8 objective; the
reformulation record itself remains historical and unamended).

## 2. Revised scope, restated (as amended by R-4)

First Understanding Artefact class consuming:

1. certified discovery candidate sets (`internal/discovery`,
   `internal/query` — classified in ECOS-CON-DIS-01 as registry-side
   discovery substrate / query layer, compatible with ADR-0156's
   prohibitions);
2. Registry Seam resolution (exclusive resolution path);
3. the named admission pipeline for artefact admission, per the
   ECOS-CON-ADM-01 stage mapping;
4. PR-1..PR-6 provenance carriage (CR-5 monotonicity).

Deterministic Replay and Engram Boundaries as closure-critical concerns.
Narrow charter boundaries (BRIEF watch item). Dependency graph:
ECOS-F:7 (closed baseline) → ECOS-F:POST-7-RESTART (closed) → ECOS-F:8 →
(ECOS-F:9 consumption of understanding outputs). Consumes the Lattice
estate at preservation commit 68f3ae61.

## 3. Assessment

**SA-1 — Integration-first posture is correct.** The substrate consumed
changed beneath the original F:8 planning (certified discovery/seam/
admission/provenance per the Registry Architecture corpus); the
substantial-revision verdict and the integration-first re-scope match the
recorded A–E classification (TRANCHE-REFORMULATION-01 §2). No new
infrastructure is scoped; every consumption point maps to a certified
surface.

**SA-2 — Scope is appropriately narrow.** One artefact class; one
admission surface (mapped); one resolution path (Registry Seam); one
trust posture (Layer B). This satisfies the BRIEF's narrow-boundary
watch item and keeps the tranche inside the Capability Track (BRIEF
consolidated interpretation, L384–414).

**SA-3 — R-4 amendment cleanly applied.** RE-EVALUATE machinery is
excluded from the F:8 scope and routed to F:9. The scope restated above
contains no RE-EVALUATE objective, and the charter draft carries it as
an explicit exclusion. No residual ambiguity: ECOS-CON-TRUST-01 and
ECOS-CON-ADM-01 impose no F:8 obligation that RE-EVALUATE touches.

**SA-4 — No duplication, bypass or partial reimplementation.** Checked
against TRANCHE-REFORMULATION-01 §5 (registry-consumption constraints
inherited by every reformulated scope): identity `namespace/name@version`
unchanged; addressability via locator/designation/reference; admission
via the mapped pipeline; trust Layer-B-only consumption; provenance
PR-1..PR-6 with CR-5 monotonicity; resolution exclusively via the
Registry Seam; discovery via the ECOS-CON-DIS-01 classification. The
scope touches each facility by consumption, never by reconstruction.

**SA-5 — Legacy roadmap identifiers preserved.** The original F:8 routing
items (IA-05 Understanding Services, B-10 Understanding, R-2) carry
forward as the roadmap provenance of the tranche (P-01 D-1 row "ECOS-F:8
Understanding Services"; ECOS-F:7 charter EX-1/EX-2 routing). Their
realisation is now bounded by the certified corpus rather than the
pre-corpus planning assumptions.

**SA-6 — One structural open point (deliberate).** The concrete
enumeration of the Understanding Artefact class (class name, fields,
determination-of-record shape) is generation work that belongs to the
charter approval and opening path, not to this evaluation. The charter
draft records the class at the level fixed by the reformulated scope and
leaves enumeration to the commissioned work units (FM-M2 convention,
assigned at charter approval).

## 4. Verdict

The revised scope is **evaluated as suitable** to proceed to charter
approval materials unchanged (advisory), subject to Authority settlement
of decision items DI-A (certification target shape) and DI-B (M-6
sub-criteria) recorded in D1.

*End of D2.*
