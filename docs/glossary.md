# Chorais Glossary

Governance glossary for project terminology. Entries are added only when ruled
by the tech lead (HITL standing practice). Prospective usage is binding;
historical documents are preserved exactly as written (do not rewrite history).

---

## CEIT / CIET

**Ruled:** Batch M ratification R-2 (user, 2026-09-25; session log
`conversation_history/HITL-3/Batch-M/session-log.md` §10.9).

**Rule:** preserve both terms historically; standardise prospectively.
**CEIT = implementation lineage. CIET = integration / certification lineage.**

| Term | Ruled lineage | Covers |
|---|---|---|
| **CEIT** | Implementation lineage | Cognition Engine **implementation** tranches (CEIT-1.x → CEIT-2.6.V2): substrate, orchestration, determinism, verification, and distributed-substrate work recorded in `docs/design/cognition/ledger.json`, `docs/CEIT-*`, `docs/audits/CEIT/`, and the 2026-07-13/14 session logs. Attested expansion: "Cognition Engine Implementation Tranches" (`docs/audit/chorais -v1-master-audit.md:2919`; `docs/conversation_history/2026-07-13-CIET1.x-2.4-session-log.md:3`). |
| **CIET** | Integration / certification lineage | Cognition Engine **integration / certification** tranches: system-test flight evidence (CIET-2.9) and freeze/lock evidence (CIET-2.10) under `conversation_history/CIET-2.9_cognition-engine-integration-tests/` and `conversation_history/CIET-2.10/`. |

**Usage rules going forward:**

1. **Do not rewrite history.** Existing artefacts keep their recorded names —
   including `cognition/e2e_envelope` docstrings that reference "CEIT-2.5.x"
   and historical session-log titles that mix the two prefixes.
2. **Standardise prospectively.** New documents classify implementation work
   as CEIT and integration/certification work as CIET.
3. **Naming-conflation caution** (state-of-the-union §2.2.1): the CIET-2.9/2.10
   evidence exercises the **chorais runtime** (Persona/Scena/Runtime locks),
   not the `cognition/` package.
4. The literal expansion of "CIET" is not documented anywhere in the repo
   (state-of-the-union §2.2.1 marks it UNKNOWN); the ruled lineage semantics
   above are authoritative regardless. Do not invent an expansion.