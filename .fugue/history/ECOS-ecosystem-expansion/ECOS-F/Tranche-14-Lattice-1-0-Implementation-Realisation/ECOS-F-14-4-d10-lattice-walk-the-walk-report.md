# ECOS-F-14-4-d10 — Lattice Walk-The-Walk Report (F14-D4-D10)

> Work unit: **ECOS-F:14:4** — Lattice 1.0 Integration, Understanding and
> Capability Validation. Deliverable F14-D4-D10 (master report).
> Status: REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-4-REVIEW-01.
> Commission: AUTHORITY-ECOS-F-14-4-COMMISSION-01. Explicit Authority
> instruction: **"Optimise for truth."**

## 1. The Authority question

> Can Lattice walk the walk?

**Answer: YES on the substrate; NOT YET on the understanding layer it was
built to serve.** Lattice demonstrably walks on every infrastructure
capability — records, registries, addressing, topology, discovery, lifecycle,
verification — with executable, typed, fail-closed evidence. It does not yet
walk the interpretive, evolutionary or multi-actor capabilities that the
programme's own corpus names as its purpose. Nothing observed was fabricated
positive; every negative below is backed by exit codes and transcripts.

## 2. Executive summary

Seven scenarios (SM-14-D-1..D-7) were executed against a fresh estate at
lattice HEAD `4cc637f`, Register Revision 14, captured verbatim with exit
codes. Four corpus reconciliation matrices (ADR claims, shared understanding,
platform decisions, implementation architecture + feasibility) were produced.
The picture is consistent across all five evidence streams:

- **0 drifted ADR claims** out of 152; 78 implemented, 22 partial, 2 missing
  (mesh machinery, authorised absence), 47 authorised deferrals.
- **Platform decisions: 7 of 8 match; 1 diverged** (PSU-004 — anonymous
  record mutation; no identity/roles).
- **The dominant gap is a single cluster**: the understanding layer
  (perspective influence, lens execution, understanding→engram production,
  engram maturity, re-evaluation) plus estate-wide identity/attribution.
- Infrastructure discipline is excellent: content-free denials, monotonic
  narrowing, deterministic digests, typed failures, machine-verified absence.

## 3. What walks (executable evidence)

1. **Records and registries.** Envelope-conformant admission
   (`revision/type/object`), 10 registry operations, family-scoped views,
   register-authoritative tips. (SM-14-D-1, D-7)
2. **Addressability and resolution.** Canonical addresses, identity-first
   resolution (RG-1 authority before lookup), resolve-twice determinism, the
   six-outcome typed legend, addressability-never-confers-authority (AM-7;
   NO-AUTHORITY for `plugins://`). (SM-14-D-1, D-6, D-7)
3. **Discovery.** The DM-1 six-stage chain executes end-to-end, persists
   discovery records, preserves monotonic narrowing, and produces
   deterministic ordering digests — including honest content-free denials.
   (SM-14-D-2, D-5, D-6, D-7)
4. **Lifecycle and evolution (assertion class).** Typed successor chains
   (UPS-2) with retained history and lineage-carrying documents; registry
   tip authority. (SM-14-D-5)
5. **Access discipline.** Fail-closed visibility: Standard delivers, Mesh
   denies, missing/ambiguous/unevaluable denies uniformly; denials counted
   content-free; verification of a denial is deterministic. (SM-14-D-7)
6. **Absence discipline.** Federation/collaboration/cross-estate machinery is
   absent by disposition and machine-verified (AB-1..AB-7 PASS over 46
   register classes / 216 Go files).
7. **Trust and fidelity.** Trust at use, verdict discarded post-use; C-12
   fidelity checks pass; no trust carriage.

## 4. What does not walk (executable evidence)

1. **Perspectives do not influence discovery** — identical ordering digest
   `81e3efba…` before/after perspective creation. (SM-14-D-2)
2. **Lenses do not execute** — the discover operator accepts no lens input;
   identical digest with a lens present; FA-PERSPECTIVE/FA-LENS scopes are
   outside the ratified discovery scope set and B-7 denied. (SM-14-D-3)
3. **Understanding does not produce engrams** — the UE link is the
   placeholder `fa-understanding-event-000`; the only understanding provider
   is an echo demonstrator that passes its own 13-item evidence suite.
   (SM-14-D-4)
4. **Engram content is not readable** — located, verified, but VISIBILITY-
   DENIED on the VG-2 fail-closed plane for perspectives, lenses and engrams
   alike. The knowledge classes beyond assertions are write-and-verify only.
   (SM-14-D-2/D-3/D-4)
5. **Evolution is assertion-only** — perspective/lens/engram update refuses
   UPS-9; no re-evaluation loop (`re_evaluation_executed: false`); maturity
   machinery dormant. (SM-14-D-5)
6. **Nobody is anybody** — no identity on the record path, no roles, no
   permissions; differential visibility is classification-driven only
   (SM-14-D-7 executed as a disclosed surrogate for the role scenario).
   Root cause: PSU-004 divergence.
7. **Chorais integration is CLI-mediated only** — no programmatic client or
   service surface; cross-estate exchange absent by disposition.
   (SM-14-D-6)

## 5. Answering the corpus, not the ADRs alone

The commission required reconciliation beyond the ADR corpus. The matrices
show the same pattern at every level:

- ADR claims: infrastructure conformance, interpretive gaps (F14-D4-D1).
- Shared understanding: the interpretive/evolutionary axis is the dominant
  unrealised discussion; three documented drifts (collections containment,
  corpus nomenclature, stale deferral notes) (F14-D4-D2).
- Platform decisions: one divergence, PSU-004, with a clear root-cause chain
  into the identity/roles findings (F14-D4-D3).
- Implementation architecture: majority delivered; IA-05 (understanding
  services) is the strongest EXEC flag, scenario-confirmed; IA-01 concurrency
  remainder; IA-06/IA-09 dormant machinery (F14-D4-D4).
- Feasibility report: confirmed on substance; superseded on language
  (Python→Go; DF-A→ADR convergence); trust drifted upward in importance.

## 6. Findings register

| ID | Finding | Severity | Required action / closure criteria |
|---|---|---|---|
| WTW-1 | Understanding layer non-operational (perspective influence, lens execution, engram production, maturity, re-evaluation) | **Major** (capability, not conformance) | Route to Authority for tranche/backlog decision; closure = executable interpretive scenarios passing |
| WTW-2 | PSU-004 divergence — anonymous record mutation; no identity/roles/permissions | **Major** (platform decision divergence) | Route to Authority for divergence disposition; closure = recorded authority act (amend decision or commission identity work) |
| WTW-3 | VG-2 fail-closed withholding of perspective/lens/engram content | Moderate | Confirm whether withholding is intended permanent posture (doctrine) or an access-model to be realised; closure = authority classification |
| WTW-4 | Discovery scope excludes FA-PERSPECTIVE/FA-LENS; no "Everything" scope (DM-6) | Moderate | Route for scope-set disposition |
| WTW-5 | Chorais integration CLI-only; no programmatic surface | Moderate | Route as backlog candidate |
| WTW-6 | Collections containment drift; corpus nomenclature unreflected; stale deferral notes; OP register staleness (OP-3/OP-5) | Minor | Documentation/register refresh at next authority action |
| WTW-7 | Mesh machinery authorised-but-absent | Informational | Consistent with F14-ARCH-1 Option B / ADR-0150; machine-verified absence |
| WTW-8 | IA-05 understanding provider is an echo demonstrator | Minor (EXEC flag stands) | Closed as "demonstrator confirmed demonstrator"; substantive IA-05 work folds into WTW-1 |

Severity rule applied: Major = certification/programme decision required
(capability gap or decision divergence); Moderate = tracked concern;
Minor/Informational = observation. No finding contradicts a certified F:13
conformance outcome.

## 7. Definitive answer (AC-D-10)

> **Can Lattice walk the walk?**

**Yes — it walks every step its certified architecture requires of it, and
the walking is proven, repeatable and fail-closed. What it does not yet do is
think: the understanding layer — the reason the programme says Lattice exists
— is stored, addressed and verified but not operational.** The gap is
precisely bounded, evidenced by exit codes rather than narrative, and
traceable to one cluster (interpretive/evolutionary machinery) plus one
decision divergence (PSU-004 identity). Lattice 1.0 as an *infrastructure
substrate* is real; Lattice 1.0 as a *shared-understanding platform* is
partially real, with the difference named, evidenced and routed above.

## 8. Governance compliance statement

- Scope: no implementation work performed in this work unit; evidence
  generated against the accepted baseline (HEAD `4cc637f`) only.
- ADR-0145..0150 untouched; D-3 unactivated; no pause lifted; Register
  Revision 14 in force throughout.
- No commits made; all evidence retained in the working trees pending a
  preservation grant.
- Honest-degradation discipline observed in all negative evidence; no
  success-shaped failure anywhere in the transcripts.

## 9. Recommended Authority actions (recommendations only)

1. Receive this report as the F:14:4 execution record (with F14-D4-D1..D9).
2. Disposition WTW-1 and WTW-2 — both are tranche-shaping decisions
   (understanding-layer realisation; identity divergence) and belong in
   F:14 closure review or a successor commission, not silent tracking.
3. Confirm intended postures for WTW-3 (content withholding) and WTW-4
   (discovery scope set).
4. Consider whether F:14 exit criteria EC-14-A..EC-14-M are assessable
   against this evidence at review, given that several named capabilities
   (mesh, federation, collaboration; understanding operability) are absent
   or partial by disposition rather than by defect.
