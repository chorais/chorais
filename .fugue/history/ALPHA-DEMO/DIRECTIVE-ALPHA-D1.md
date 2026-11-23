# Directive ALPHA-D1 — Baseline Commit Confirmation

**Programme:** ALPHA-DEMO
**Record class:** Authority record (verbatim)
**Recorded:** 2026-11-22
**Disposition outcome:** SATISFIED — see §Execution Evidence

---

## Directive (verbatim)

> Before opening ALPHA-DEMO:1:
>
> Disposition:
> Confirm Lattice 7:1 Commit and Push
>
> Reason:
> Baseline Integrity
>
> Outcome Required:
> Committed and recoverable pre-ALPHA-DEMO state
> consistent with AP-6
>
> No additional implementation is authorised as part of this disposition.
>
> It is a repository hygiene and baseline-preservation action only.
>
> Following Completion
>
> Immediately proceed with:
>
> fugue-tranche-open
>
> Programme:
> ALPHA-DEMO
>
> Tranche:
> ALPHA-DEMO:1
>
> Title:
> Opening Readiness Review and Demonstration Gap Assessment
>
> including the FM-M3 Authority Context Review.

## Additional Direction (verbatim)

> Given AD-SC-11 and AD-SC-12, I would formally expand the assessment matrix to four categories:
>
> | Classification | Meaning |
> |---|---|
> | Exists | Demonstrably present today |
> | Wiring Gap | Capability exists but requires integration |
> | Controlled Implementation | New work permitted under §6 |
> | Deferred | Remains owned by ECOS/GOV/DX/RC |
>
> and perform that classification separately for:
>
> Perspective A - Developer
> Perspective B - Operator
> Perspective C - End User
>
> I suspect the findings will look roughly like:
>
> Developer  -> Mostly Exists / Wiring
> Operator   -> Mostly Exists / Wiring
> End User   -> Controlled Implementation
>
> which is precisely the insight we want before commissioning ALPHA-DEMO:2.

## Recommendation (verbatim)

> Yes, proceed with ALPHA-DEMO:1.
>
> But commit and push Lattice 7:1 first.
>
> That gives you a fully traceable:
>
> ECOS-F Closure
>         ↓
> Baseline Commit
>         ↓
> ALPHA-DEMO Open
>         ↓
> ALPHA-DEMO:1 Gap Assessment
>
> which is likely the cleanest lineage available to the programme.

---

## Execution Evidence

Repository: `~/dev/lattice`, branch `main`.

- ECOS-F:7 implementation work was found already committed at `bd32d97` ("Work up to ECOS-F:7 - Ecosystem placed into dormancy while alpha demo programme is opened..."), in sync with `origin/main` at the time of the disposition check. The previously carried "Lattice 7:1 uncommitted/unpushed" flag is RESOLVED by this observation (Known — `git log`, 2026-11-22).
- Untracked files found: `README.md` (1,951-byte baseline document describing the Lattice repository and its ECOS-F governance lineage), `lattice` and `restartcheck` (Mach-O arm64 build binaries).
- Hygiene actions taken (no implementation change):
  - Committed `README.md` and `.gitignore` additions ignoring the two extensionless build binaries (`/lattice`, `/restartcheck`).
  - Commit: `a48b2e4` — "ALPHA-D1 baseline hygiene: track README.md, ignore local build binaries (lattice, restartcheck). Repository hygiene and baseline-preservation only per Directive ALPHA-D1; no implementation change."
  - Pushed to `origin/main` (`bd32d97..a48b2e4`); working tree clean post-push.
- Outcome check: pre-ALPHA-DEMO Lattice state is committed and recoverable at `origin/main a48b2e4` — consistent with AP-6.

*End of record.*
