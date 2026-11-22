# ECOS-F:4:0 — D-4 Enumeration Posture Handling Report

Status: Execution Deliverable (D-4)
Work Unit: ECOS-F:4:0 Pipeline Extension & Regeneration Hardening

---

## 1. Purpose

Evidence for activity A-4: verbatim closed enumeration support, derived enumeration support, recorded-not-enumerated posture support, and preservation of open-surface behaviour — without introducing any fabricated enumeration.

## 2. Delivered Model

`EnumerationPosture` (five ratified postures) and the mechanical classifier
`EnumerationPostureOf(f Field)` in `internal/registergen/model.go`, classified
from register data alone:

| Posture | Trigger (register data) | Membership |
|---|---|---|
| `closed-verbatim` | inline `enum` present, `enum_authority` does not disclose derivation | enforced (E-ENUM-MEMBERSHIP) |
| `closed-derived` | inline `enum` present, `enum_authority` discloses derived structural reading | enforced |
| `reference-carrying` | `carriage: reference-carrying` | never enumerated (Registry Owns Meaning) |
| `recorded-not-enumerated` | `value_rule` records `recorded-not-enumerated` | deliberately not enumerated |
| `open` | none of the above | no posture |

Only closed postures carry enforceable membership; open and
recorded-not-enumerated surfaces generate no membership constraint. The
classifier is deterministic and asserted by `TestEnumerationPostureOf` across
all five postures.

## 3. Generation Pathway

The adaptive fixture engine emits `negative-enum-violation.yaml`
(E-ENUM-MEMBERSHIP) wherever a class surface carries a closed-enumeration
anchor. The pathway is class-general: cohorts in ECOS-F:4:1..4:5 with closed
enumerations will receive the membership negative automatically; classes with
only recorded-not-enumerated or open surfaces will not.

## 4. No Fabricated Enumeration

No new enumeration content was authored under this work unit:

- the register was not mutated — every enum surface derives from ratified Register Revision 6 data;
- the realised FA-ASSERTION artefacts are byte-identical to the WP-04 baseline (16/16), so existing enumeration behaviour (and the existing enum-violation fixture) is preserved exactly;
- the `recorded-not-enumerated` posture is represented as a recorded posture, not widened into an enumeration.

## 5. Test Evidence

- `TestEnumerationPostureOf` — all five postures classified correctly (PASS).
- Certified battery: `negative-enum-violation.yaml` — `expected=rejected validator=rejected provider=rejected PASS`.
- Regeneration gate empty-diff and byte-identity comparison confirm no enumeration drift.

## 6. Result

AC-11, AC-12, AC-13, AC-14 satisfied.
