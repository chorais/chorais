# ECOS-F Part 1 Consistency Review

## Deliverable 4 — Consolidation Candidates

Status: Authority-Directed Review Output (Identify Only)

This report identifies duplicate findings, duplicate concerns, redundant
documents and potential merges. It consolidates nothing. Every candidate
requires a future authority act to action.

Classification scale:

```text
Problematic Duplication   — divergence risk: the same concern registered
                            more than once can be resolved in one venue
                            and left open in another
Candidate Consolidation   — overlapping concern space that would benefit
                            from a single owning registration
Benign Duplication        — same space, no divergence risk, no action
```

---

# CC-01 — Paradigm Definition (Problematic)

```text
Registrations: F1-FC1; F4-FC1; F4-OQ4; partial statement F3-A.8
Assessment:    The same paradigm-definition concern space is registered
               three times across two F-series domains, plus a partial
               statement in F:3.
Risk:          Resolution in one register will not propagate to the
               others.
Recommendation: Consolidate to a single owning registration with
               cross-references from the other three.
```

---

# CC-02 — Materialisation Economics (Candidate Consolidation)

```text
Registrations: F5-OQ5; F6-FC7; F12-FC1
Assessment:    All three concern when repeated or expensive Understanding
               becomes persisted/materialised and its economics.
Risk:          Moderate — three venues may mature independently.
Recommendation: Candidate consolidation under a single registration;
               ADR-0139's aggregates doctrine provides shared context.
```

---

# CC-03 — Chord Representation (Candidate Consolidation)

```text
Registrations: F4-FC4; F5-FC8
Assessment:    Both concern chord/representation structure for
               understanding artefacts.
Recommendation: Candidate consolidation.
```

---

# CC-04 — RegistryHub Question Cluster (Candidate Consolidation)

```text
Registrations: Note-level open question; F10-OQ1; F10-FC8; F11-FC12
Assessment:    Four registrations circle the same RegistryHub role/
               evolution question space. All were deliberately left
               open when ED-29 (Registry Family Federation Model) was
               registered, and ED-29 supplements rather than supersedes
               them — so this cluster is intentionally multi-registered
               by recent authority acts.
Risk:          Moderate — but the supplement-not-supersede posture was
               an explicit authority choice.
Recommendation: Retain the cluster; ensure any future reconciliation
               records the ED-29 relationship on all four entries, not
               only one.
```

---

# CC-05 — Understanding Persistence Pair (Candidate Consolidation)

```text
Registrations: F5-FC2; F6-FC5
Assessment:    Both concern Engram/Understanding persistence surfaces.
Recommendation: Candidate consolidation.
```

---

# CC-06 — F9-FC5 vs DA-FC1 (Candidate Consolidation)

```text
Registrations: F9-FC5; DA-FC1
Assessment:    Overlapping discovery-analytics concern space. Note:
               ADR-0131 claimed/owned/resolved F9-FC5 — verify DA-FC1
               status against that resolution before consolidating.
Recommendation: Candidate consolidation contingent on the ADR-0131
               disposition.
```

---

# CC-07 — Knowledge Heat Maps (Problematic)

```text
Registrations: F10-FC7 ("Knowledge Heat Maps"); F9-FC5
Assessment:    F10-FC7 substantially duplicates the F9-FC5 space.
Risk:          Divergent resolution; F9-FC5 has an ADR disposition that
               F10-FC7 does not reflect.
Recommendation: Cross-reference or consolidate after confirming the
               ADR-0131 disposition.
```

---

# CC-08 — Intra-File Duplicate Pairs (Problematic)

```text
Registrations: F9-OQ1 / F9-FC1; F8-OQ2 / F8-FC2
Assessment:    Within single files, an Open Question and a Future Concern
               state the same thing.
Risk:          One may be closed while its twin stays open.
Recommendation: Merge each pair to a single registration per file.
```

---

# CC-09 — PSU-004 / PSU-005 Content Duplication (Candidate Consolidation)

```text
Registrations: PSU-004; PSU-005
Assessment:    Trust domains, delegated identity and identity lifecycle
               passages are near-verbatim duplicated.
Risk:          Future amendment of one copy and not the other.
Recommendation: Designate one PSU as the owning document for shared
               identity/trust passages; the other references it.
```

---

# CC-10 — Benign Duplications (Recorded, No Action)

```text
Registrations: ED-29 / ED-30 / ED-31 mutual supplement references;
               remaining pairs classified Benign in the concern-register
               inventory (register tables retained in evidence notes).
Assessment:    Intentional supplement-not-supersede structure; no
               divergence risk beyond the CC-04 note.
Recommendation: None.
```

---

# Summary Counts

```text
Problematic Duplication:   3   (CC-01, CC-07, CC-08)
Candidate Consolidation:   6   (CC-02, CC-03, CC-04, CC-05, CC-06, CC-09)
Benign:                    remainder (CC-10)
```

No consolidation was performed. No registration was closed, merged or
edited by this review.
