# LRV-BUILD-REALISATION-01 BR-D4 — Developer Reproduction Guide

**Programme:** ECOS-F:15 LRV · **Act:** AUTHORITY-ECOS-F-15-LRV-BUILD-REALISATION-01
**Status:** CANDIDATE — executor deliverable, awaiting Authority disposition
**Deliverable of record:** `lattice/docs/developer-build-guide.md` (in-repository, permanent).

## 1. Coverage of the guide

The guide (written for a third-party developer with no programme-historic
knowledge, AC-BR-6) covers, in order:

1. **Prerequisites** — Go 1.26.0, git; live execution additionally requires an
   Ollama-compatible endpoint; the deterministic default requires neither.
2. **Clone & Build** — `make build`, `make lrv` (BR-4 steps 1–2).
3. **Test & Verify** — `make test`, `make verify`, `make clean`.
4. **Run** — deterministic (default echo posture), multi-perspective, and the
   governed live path (`-provider llm -descriptor … -llm-salt …`), including
   the replay doctrine of record (RB-PC-1 §7: replay = validate captured
   estate, never regenerate understanding).
5. **Runtime Configuration Surface** — full table of all six live-transport
   parameters (flag / environment / default of record), the disclosed LAN-IP
   endpoint default, the closed model set (ADDENDUM-05), the governed PR-5
   recovery bound, the temperature-0 / execution-salt posture, and the
   echo-run refusal of live-transport flags.
6. **Third-Party Validation** — the exact steps an independent developer can
   execute to confirm buildability, determinism (byte-identical echo journals
   under fixed `-executed-at`) and configuration declaration.

## 2. Governance content of the guide

The guide carries the governance posture required for independent use:
closed model set, bounded recovery (≤3 attempts, first gate-passing attempt
accepted), declared salt discipline (PR-4), quote-fidelity gate lineage
(POSTURE-REVIEW-01 PR-1..PR-8), write-once estate discipline, and the
distinction between producing a new estate and replaying an accepted one.

## 3. Documentation placement

`docs/` is the established in-repository documentation root (WP-05/WP-06
handoff documents, contracts, providers material already present). The guide
joins that set so the traceability matrix's documentation path (RTM-4) can
reference it without programme-history knowledge.
