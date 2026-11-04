# ADR-GOV Programme Inputs
## Programme Opening Record

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-GOV |
| Tranche | None (Programme-Level) |
| Document Type | Working State — Programme Inputs |
| Subject | Inputs Consumed During Programme Opening |
| Status | COMPLETE |
| Record Class | Working State Record |
| Stage | Programme Open |
| Classification | Operational |
| Discipline | Governance |

---

# 1. Purpose

Records the inputs consumed and discoveries made during ADR-GOV programme opening (programme-open skill execution). This is a working-state record; constitutional content lives in the historical domain.

---

# 2. Authority Inputs

| Input | Disposition |
|---------|---------|
| FM-M4-D11-AUTHORITY-01 | Programme establishment; candidate scope; boundary conditions BC-01–BC-05; skill and template sequencing |
| FM-M4-CLOSURE-01 | FM-M4 closed; successor direction; open items transferred |
| ADR-GOV Programme Opening Commission (user-issued) | Opening authorisation; state/history domains; separation principles SP-01–SP-03 |

---

# 3. Discovery Inputs (Phase 1)

| Input | Key Findings Consumed |
|---------|---------|
| `.fugue/codebase-guide.md` | Federated platform; `.fugue/history/` canonical history root; open-tranche exception for history mutability; FM-M4 records now nominally protected (closed tranche); `docs/adr/` requires explicit approval — not touched |
| `.fugue/repository-map.md` | History Root resolution rule; historical records are first-class governance evidence |
| `.fugue/fugue-config.yaml` | Repository locations; protected areas; conventions |
| `.fugue/state/` inventory | Root contains prior programme working artefacts — not overwritten (Mutation Discipline §10); ADR-GOV state routed to `.fugue/state/adr-gov/` per commission |
| `.fugue/history/governance/` inventory | FM-M4 historical domain intact; 9 promoted artefacts + 8 archived trail reviews/admin notes; closure inventory and state transition record present |

---

# 4. Conflict Check (Phase 2)

```text
ADR-GOV artefact name search (find **/*adr-gov*, **/*ADR-GOV*):
    No matches found — clean opening.

Target domains .fugue/state/adr-gov and
.fugue/history/governance/ADR-GOV:
    Did not exist prior to creation — no overwrite.

.fugue/state/ root artefacts:
    Belong to a prior programme — untouched.
```

---

# 5. Interview and Confirmation Note (Phase 4 / Phase 7)

The user's ADR-GOV Programme Opening Commission text served as the opening interview and confirmation for this programme:

- Programme identity, purpose and authority basis: supplied in commission.
- State and history domains: mandated in commission (overriding skill defaults).
- Separation principles SP-01–SP-03: mandated in commission.
- Initial evidence baseline (13 artefacts): mandated in commission.
- Candidate set ADR-GOV-0101 through ADR-GOV-0106 with dispositions: mandated in commission, consistent with FM-M4-D11-AUTHORITY-01 §6.
- Explicit non-goals (no drafting, no standards, no skills, no templates): mandated in commission.

No conflicting answers arose. Authority basis and commission are internally consistent.

---

# 6. Boundary Compliance

- Working state recorded only under `.fugue/state/adr-gov/`.
- No `.fugue/state/` root files touched.
- No ECOS artefacts touched.
- FM-M4 historical records read-only.

---

End of Programme Inputs