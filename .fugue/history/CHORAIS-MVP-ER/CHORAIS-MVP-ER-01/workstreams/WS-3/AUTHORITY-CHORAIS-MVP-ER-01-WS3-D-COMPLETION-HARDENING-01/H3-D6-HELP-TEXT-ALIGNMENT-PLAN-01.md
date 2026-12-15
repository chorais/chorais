# H3-D6 — Help-Text Alignment Plan (PLAN ONLY — DEFERRED)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (ADDENDUM WS3-D-H3)
**Date:** 2026-12-15 · **Executor:** Zed · **Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01

Classification: CLI CONTRACT ASSESSMENT AND BOUNDED CONFORMANCE — NO FROZEN-CONTRACT CHANGE AUTHORISED

> **PLAN ONLY. NOTHING HERE IS AUTHORISED TO BE APPLIED.** `chord/cli.py` is an
> XM8-pinned surface (digest 7398fc7c…). Any help-text edit is a
> behavioural-surface change (help text is part of the operator contract) and
> requires an **interim XM8 ledger row appended BEFORE modification**. This plan
> is explicitly deferred to a separate authority decision (H3-D7 Q5 carries the
> related CHORAIS_OUTPUT_FORMAT decision).

## Corrections catalogue

| # | Location | Current defect | Proposed text |
|---|---|---|---|
| 1 | `chord/cli.py` L84–95 (top-level epilog) | Claims `CHORAIS_OUTPUT_FORMAT` "takes precedence over --output-format" — **no code reads that variable** (H3-D2 §7, grep-verified dead) | Either remove the precedence sentence entirely, or (if the variable is implemented per H3-D7 Q5) keep it with an accurate description of the implemented precedence chain |
| 2 | `chord/cli.py` L288 (`explain` help/epilog) | Documents `--output` for explain; the flag is **accepted but never forwarded** (L508–514) | Remove the `--output` mention from explain help, or mark it "(reserved; not consumed by this command)" pending the H3-D3 canonical decision |
| 3 | `chord/cli.py` L314 (`inspect` help/epilog) | Same class of defect: `--output` documented broadly but consumed only by the scena/assembly + inheritance-flag branch (L528) | Scope the help claim: "consumed by scena/assembly inspection and inheritance flags; ignored otherwise" — or remove pending the canonical decision |
| 4 | `chord/cli.py` L389–394 (`config list --format`) | Uses `--format` where the emerging canonical name is `--output` (naming inconsistency, not a behavioural defect) | Defer to a post-ratification naming pass; do not rename unilaterally (CLI-05 backwards compatibility) |
| 5 | `chord/cli.py` L182–188 (`test --output`) | Documented as reserved no-op — accurate, but should cross-reference the canonical option if H3-D7 Q1 ratifies one | Add a pointer to the ratified canonical option once it exists |
| 6 | `chorais/cli/main.py` L228–235 help | Says `text` is a supported format; in reality `text` renders indented JSON (L1184–1185) | If H3-D7 Q3 selects T2, the help becomes accurate after implementation; if T1, amend help to state "text renders the envelope as indented JSON" — protected surface, separate amendment |

## XM8 ledger prerequisite (applies to every row)

Before any edit to `chord/cli.py`:

1. Append an interim XM8 ledger row to the aggregate XM8 record for
   AUTHORITY-CHORAIS-MVP-ER-01 recording: target file, current pinned digest
   (7398fc7c…), the rows above to be applied, and the authorising decision
   reference (H3-D7 outcome).
2. Only then apply the edits in a single commit, re-record the new digest, and
   verify the pinned digest chain.

## Deferred-by-design

- No rename of `--format` on diagnostic surfaces (trace/observability, abyss
  list, governance dashboard, config list) — their contracts are locally
  coherent (H3-D3 §3.6).
- No behavioural change accompanies any row in this plan; help-text accuracy
  only. Behavioural alignment is H3-D3/H3-D7 scope.
