# ED-34 — Confidence Recommendation Carriage Hardening (Synthesis Understanding Formation)

## Registered Future Concern

**Concern ID:** ED-34
**Registered:** 2026-12-11
**Authority:** ECOS Authority (direction recorded during the
`AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-IMPLEMENTATION-04` follow-up
field-completeness audit; booked into the future areas by authority direction
of the same date)
**Status:** FUTURE CONCERN — Unresolved, Not Scheduled
**Destination views:** [RC](rc/future-concerns.md) (primary consumption lens),
[POST-1.0](post-1.0/future-concerns.md) (evidence horizon)

---

# Document Metadata

| Field | Value |
|---|---|
| Concern ID | ED-34 |
| Lineage | Outside the CF/EP/UP/SU/SF lineage — see Placement Note |
| Source evidence | `WSG-D04-Evidence-Dereference/` field-completeness audit over the Implementation-04 evidence corpus (100 live provider captures, 72 echo-battery/live-battery run outputs, 72 journals), reported to the ECOS Authority 2026-12-11 |
| Related programme records | `ECOS-F/Tranche-17-Applications-Trust/WSG-D04-I1..I6` deliverables; `WSG-D04-I7-EX-SUN-DUAL-LEG-CLASSIFICATION.md`; Design-04 disposition (DP-1/DP-2/DP-3, Minimum Useful Context, Two-Tier Replay) |
| Consuming runtime | Lattice synthesis/understanding formation surfaces (`cmd/lattice/synthesis.go`, `cmd/lrv/provider_llm.go`, `internal/generation/`) — as potential consumers of later authorised work only |

---

# Placement Note

This concern originates from an Implementation-04 acceptance-follow-up audit
(authority question: *"should `confidence_recommendations` be made required?
are there things we should now make stronger?"*), not from the Strategic
Review finding corpus. It is registered under the future-concern register's
change rules (README rule 5 — recorded future update identifying the evidence,
the authority direction, and the destination) following the ED-29–ED-33
directive-added precedent. It creates no work, reserves no identifier, and
blocks nothing in the pending Implementation-04 disposition.

---

# Origin

During the Implementation-04 field-completeness audit (2026-12-11) the
Authority received the following verified observations over the
`WSG-D04-Evidence-Dereference/` corpus:

1. **Required-field completeness holds.** The live provider-request JSON
   schema requires `schema_version, summary, findings, evidence,
   reasoning_trace, proposed_assertions, proposed_relationships, explanation`;
   all 8 required fields are present in 100/100 captured live responses.
   Record shapes are uniform: 178 findings, 150 proposed assertions, 116
   proposed relationships, 708 evidence items — no record deviates from its
   field set.
2. **`confidence_recommendations` is declared but optional.** The field is
   declared in the request schema and is explicitly excluded from the
   `required` list. 99/100 captures omit it (each validation outcome honestly
   discloses "confidence recommendations absent"); 1 capture emits it as an
   empty list (schema-valid, accepted).
3. **The per-proposal confidence locus exists and is unused.** Each proposed
   assertion carries an optional, typed `producer_confidence_recommendation`
   string. It was used 0 times across 100 captures — the corpus exercises
   only the Absent confidence posture (ACM-3/ACM-5).
4. **Ordinal anchoring is already fail-closed.** Proposals and candidates
   citing evidence ordinals outside the result's evidence range are refused
   (`internal/generation/proposal.go`, `candidate.go`; DG-09). No hardening
   gap exists here.
5. **Vocabulary enums are already enforced.** Proposal class
   `{Primary, Supporting}`, status `{Adopt, Discard, Hold}`, relationship type
   `{Contradicts, Supports}`, finding class `{Anomaly, Procedural,
   Structural}` — all observed values fall within.

# Recorded Determination

The Authority determines that `confidence_recommendations` shall **not** be
made a required provider field:

- **Doctrine.** Confidence is a recommendation, never a decision
  (ACM-3/ACM-5 ratified posture; disclosed in every journal's Disclosed
  Optional Stages). Requiring the field would pressure providers into
  fabricating confidence they cannot ground — against the no-fabrication
  discipline (RAT-SUN-F4) and the accepted "absences disclosed, never
  fabricated" posture.
- **Evidence.** 99/100 accepted live captures omit the field; requiring it
  would have failed nearly the entire live corpus at validation for zero
  epistemic gain, regressing an honest-absence posture into a
  fabrication posture.
- **Explicitness is already satisfied.** The field is declared in the request
  schema (the provider knows it may supply it); absence is disclosed in the
  validation outcome and journal posture. The "no implicit behaviour remains"
  standard (Design-04) is met.

This determination is recorded so the question is not silently reopened.

# Concern Summary

Confidence recommendation carriage in the synthesis formation surface is
currently exercised only in its Absent posture. Three hardening enhancements
would strengthen explicitness and conformance without mandating confidence:

## ECH-01 — Confidence posture declared in the materialised request

Declare the confidence posture (Absent / Declared) in the provider-request
instruction envelope rather than disclosing it journal-side only. The
materialised request then states what confidence carriage was invited, making
posture explicit and request-identity-visible under both replay tiers
(Tier R1 deterministic, Tier R2 witnessed-request). Aligns with the ratified
"no implicit dereference behaviour remains" standard.

## ECH-02 — Declared-confidence fixture corpus

The accepted corpus (FX-A..F, EX-SUN echo+live) exercises only the Absent
confidence posture. A future fixture inviting
`producer_confidence_recommendation` under a declared posture would
demonstrate the per-proposal confidence carriage path when actually used —
the honest route to confidence signal, preferred over mandating
document-level recommendations.

## ECH-03 — Recommendation vocabulary enum (contingent on ECH-02)

The confidence `recommendation` and `key` values are free strings. If ECH-02
proceeds and declared-posture recommendations enter evidence, enum-constrain
the `recommendation` value vocabulary at schema level so governance
admissibility review never parses arbitrary provider strings. Low priority
in isolation; only worth executing alongside ECH-02.

# Destination Placement

- **RC (Reference Conformance consumption lens)** — primary. All three
  enhancements are provider-contract/schema hardening of the formation
  surface: request-envelope explicitness, validation-corpus extension, and
  vocabulary conformance. They belong in the conformance consumption lens,
  not in near-term WS-G scope.
- **POST-1.0 (evidence horizon)** — secondary. ECH-02's declared-confidence
  corpus expansion is substantial new operational evidence of the kind the
  POST-1.0 horizon describes; ECH-01/ECH-03 are small enough to travel with
  any earlier authorised formation-surface change that independently
  opens the request envelope.

None of the three is scheduled work. No programme, tranche, charter or ADR is
created or reserved. If any is executed, it travels through ordinary
implementation work under its own acceptance evidence, and the concern is
discharged by a recorded future update per README change rule 5.

# Change Rules

This document is a consumption record. It may be resolved, superseded,
reassigned or retired only through a recorded future update identifying the
evidence, authority where applicable, date and replacement destination. It
does not amend Design-04/Implementation-04 doctrine, the ratified confidence
postures, or any accepted disposition.
