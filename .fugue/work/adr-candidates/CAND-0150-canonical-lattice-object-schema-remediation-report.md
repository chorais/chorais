# CAND-0150 Remediation Report — Canonical Lattice Object Schema

## Remediation Authority

ECOS-F Architecture Authority Remediation Act — CAND-0150 — Canonical
Lattice Object Schema — Quality Review Remediation Record (2026-11-12).

The act authorised:

```text
Mandatory: F-1 (Exchange Modes enumeration authority)
Optional:  F-3 (Understanding Event co-citation)
           F-4 (enumeration-carriage consistency)
```

and directed production of this Remediation Report with:

```text
Change Summary

Evidence Summary

Boundary Verification

Confirmation Of F11-OQ2 Preservation
```

---

## Change Summary

Remediated file:

```text
.fugue/work/adr-candidates/CAND-0150-canonical-lattice-object-schema.md
```

Four changes were made. No other text was modified.

### Change 1 — Mandatory F-1: Exchange Modes removed from closed enumerations

Location: Determination 6 (Enumeration Authority, CQ-06), closed-enumeration
block.

Removed:

```text
Exchange Modes              the five ratified exchange modes
                            (ADR-0130)
```

The entry is deleted in its entirety. No closed-enumeration entry for
exchange modes remains anywhere in the record.

### Change 2 — Mandatory F-1: explicit open/unratified posture recorded

Location: Determination 6, Open Enumerations block (placed before the
"Any future vocabulary" catch-all).

Added:

```text
Exchange Modes              not a ratified closed enumeration;
                            any exchange-mode values remain
                            open and unratified (the value set
                            exists only as F:11 shared
                            understanding, consumed by
                            reference; ADR-0130 Non-Goals and
                            ADR-0133 Non-Goals exclude that
                            scope and ADR-0134 owns only the
                            trust-evaluation side); no canonical
                            enumeration authority exists until
                            ratified by the appropriate owning
                            venue — the schema carries no
                            exchange-mode value set and no
                            exchange-mode reference is
                            registry-resolved; F11-OQ2 ownership
                            posture preserved — no owner, venue
                            or interim taxonomy is created herein
```

This implements the Authority's required replacement posture verbatim in
substance: exchange modes are not a ratified closed enumeration; values
remain open and unratified; no canonical enumeration authority exists until
ratification by the appropriate owning venue.

### Change 3 — Mandatory F-1 (strictly necessary): provenance misattribution corrected

Location: the ADR-0130 line of the Provenance register (document header).

The provenance line repeated the same misattribution the review identified
("the exchange record classes with the five exchange modes"). Leaving it
would have preserved the DR-01 exception after remediation. The act permits
modification beyond the named Determination where strictly necessary to
implement the approved changes; this line is that case. Corrected to:

```text
the exchange record classes and the exchange discipline
records; the ratified exchange model is the source for
the exchange record contracts; the five exchange modes
are not ratified — they exist only as F:11 shared
understanding excluded by ADR-0130 Non-Goals and
ADR-0133 Non-Goals, with F11-OQ2 ownership posture
preserved and unratified herein
```

The ratified claims of the line (exchange record classes, exchange
discipline records, source for the exchange record contracts) are unchanged.

### Change 4 — Optional F-3: Understanding Event co-citation

Location: Determination 2 (Canonical Artefact Inventory, CQ-02), family
F-A.

Changed:

```text
Understanding Event        ADR-0123
```

to:

```text
Understanding Event        ADR-0123 with ADR-0122
                           (combined source lineage: the
                           execution construct from ADR-0123;
                           the Engram structural field from
                           ADR-0122 Determination 5)
```

Traceability improvement only. No architectural change.

### Change 5 — Optional F-4: enumeration-carriage consistency

Location: Determination 6, closed-enumeration block header.

A carriage convention was added to the block header, normalising the
presentation of value-carrying entries (ratified set listed inline) versus
reference-carrying entries (owning ADR determination named as value source),
with both forms declared canonical and divergence resolving per the
Registry Owns Meaning precedence rule. Reference-oriented clarification;
no entry value lists were altered; no semantic change.

---

## Evidence Summary

The remediation preserves the reviewed evidence chain exactly:

- **ADR-0130 (ratified):** its Non-Goals explicitly exclude knowledge
  exchange modes and agreement artefacts. ADR-0130 ratified the
  discovery-exchange boundary (exchange request/denial/filter-trail/
  ranking-selection record classes, XB-boundary discipline), not the
  exchange-mode value set.
- **ADR-0133 (ratified):** Non-Goals exclude agreement artefact classes.
- **ADR-0134 (ratified):** authors the trust-evaluation side only (Trust
  Posture Records, Alignment Records, Trust Event taxonomy); no
  exchange-mode ratification.
- **F:11 (shared understanding, unratified, consumed by reference):** the
  five exchange modes exist only here. The remediation adds no ratification
  force to F:11; the record continues to mark it unratified and
  by-reference.
- **F11-OQ2 (Open):** remains the recorded unresolved venue question for
  exchange modes and agreement artefacts.

Post-remediation verification performed:

```text
grep 'five ratified'        → no matches (defective phrase eliminated)
grep 'Exchange Modes'       → single match, in the Open Enumerations
                              block (the new unratified-posture entry)
fence parity                → 58 fences, even count preserved
Provenance ADR-0130 line    → read back, corrected, ratified claims intact
D2 F-A inventory            → read back, co-citation landed cleanly
D6 block header             → read back, carriage convention landed cleanly
```

---

## Boundary Verification

```text
Exchange Modes removed from closed enumerations      VERIFIED
No new closed enumeration created                    VERIFIED
Determination 1 unchanged                            VERIFIED
Determination 2 unchanged
  (except the F-A Understanding Event co-citation
  authorised as optional F-3)                        VERIFIED
Determination 3 unchanged                            VERIFIED
Determination 4 unchanged                            VERIFIED
Determination 5 unchanged                            VERIFIED
Determination 7 unchanged                            VERIFIED
Determination 8 unchanged                            VERIFIED
Determination 9 unchanged                            VERIFIED
Determination 10 unchanged                           VERIFIED
Determination 11 unchanged                           VERIFIED
Provenance register: only the ADR-0130 line touched
  (strictly necessary per the act's constraint)      VERIFIED
Fence parity (58, even) preserved across all edits   VERIFIED
```

No storage technologies, databases, protocols, programming languages, or
other implementation selections were introduced. Meaning ≠ Representation
and Schema ≠ Serialisation remain preserved. The closed-by-derivation
inventory, authority separation, validation layering, YAML replaceability,
Chord boundary and successor discipline are untouched.

---

## Confirmation Of F11-OQ2 Preservation

```text
F11-OQ2 remains Open                                 CONFIRMED
No new owner created                                 CONFIRMED
No new venue created                                 CONFIRMED
F11-OQ2 not closed by this remediation               CONFIRMED
Exchange modes not ratified                          CONFIRMED
No interim taxonomy created                          CONFIRMED
No ownership drift introduced anywhere               CONFIRMED
All other standing open questions untouched
  (CAND-0144-NQ1, F12-OQ1, F12-OQ4, DA-FC1,
  F12-FC1…FC6, F6-OQ1 detail, F4-OQ4, F4-FC4,
  F5-FC8, F11-OQ1 lineage as recorded)               CONFIRMED
```

---

## DR-01 Exception Disposition

The Quality Review's single registered DR-01 exception (the Determination 6
Exchange Modes entry not being reconstructable from its cited evidence) is
**eliminated**: the defective entry is removed, its replacement is
reconstructable directly from the corrected evidence chain (ADR-0130
Non-Goals, ADR-0133 Non-Goals, ADR-0134 scope, F:11 by reference, F11-OQ2
standing), and the repeated misattribution in the provenance register is
corrected. No other determination was affected by the review or the
remediation.

---

## Remediation Status

```text
CAND-0150 — Canonical Lattice Object Schema

REMEDIATION COMPLETE

Mandatory F-1: COMPLETE
Optional  F-3: COMPLETE
Optional  F-4: COMPLETE

Candidate: ready to return for
Readiness Determination under a separate authority act
```

No readiness determination is authorised by implication. Authority Act
remains open until this completion is accepted.
