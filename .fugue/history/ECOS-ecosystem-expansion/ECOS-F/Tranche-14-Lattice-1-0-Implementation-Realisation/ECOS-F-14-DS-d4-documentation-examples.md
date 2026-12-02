# F14-DS-D4 — Documentation Examples

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

Reusable documentation examples drawn from the canonical corpus (LS-1..LS-7). Every example below is
verbatim from the executed Mode B transcript — these are not invented snippets.

## 1. Storing competing understanding (LS-1/LS-3/LS-4)

```yaml
# Admitted through: lattice registry create -provider filesystem -location <estate> -payload '<doc>'
revision: 14
type: FA-ASSERTION
object:
  Id: ls1-eng-cause
  Statement: The delivery delay was caused by an under-specified integration contract between the registry and addressing subsystems.
  Fact Status: Supposed
  Canonical Confidence: "0.72"
  Perspective Confidence Profiles:
    engineering: "0.85"
  Evidence:
    - target_class: FA-ASSERTION
      identifier: ls1-eng-cause-evidence-000
  Provenance: Inferred
  Authority: { authority_ref: ECOS-F, regime: organisational }
  Behaviour: { profile: default }
  Perspective Interpretations: []
  Derived From: []
  Supersedes: []
  Contradictions:
    - target_class: FA-ASSERTION
      identifier: ls1-sales-cause   # typed contradiction — ADR-0118 D-6
  Metadata: {}
  Visibility Classification: Standard
```

The counterpart sales assertion declares `ls1-eng-cause` back. Both are admitted; neither overwrites the
other (SP-1/SP-4).

## 2. Evolving understanding without destroying history (LS-2/LS-5)

```console
$ lattice assertion create ls5-hypothesis -statement "Root-cause hypothesis V1: registry cache misconfiguration." -confidence 0.60
ASSERTION: CREATED FA-ASSERTION/ls5-hypothesis address assertion://ls5-hypothesis
$ lattice assertion update ls5-hypothesis -statement "Root-cause hypothesis V2: admission-policy rollback replaying stale records." -confidence 0.72
ASSERTION: SUPERSEDED FA-ASSERTION/ls5-hypothesis-2 (successor of the chain tip; predecessor history retained, UPS-2)
```

Retirement keeps history honest:

```console
$ lattice assertion retire ls2-policy-escalation
ASSERTION: RETIRED ls2-policy-escalation (tombstone FA-ASSERTION/ls2-policy-escalation-tomb; retirement binds the chain identity, DEL-4; terminal, DEL-3)
$ lattice registry enumerate ... -class FA-ASSERTION
ACTIVE    FA-ASSERTION/ls2-org-design-2
RETIRED   FA-ASSERTION/ls2-policy-escalation (by FA-ASSERTION/ls2-policy-escalation-tomb)
TOMBSTONE FA-ASSERTION/ls2-policy-escalation-tomb (for FA-ASSERTION/ls2-policy-escalation)
```

Documented limitation (operator-facing): a retired record's content is withheld through the CLI plane,
and discovery executed after a retirement in the same estate fails closed. Run discovery before any
retirement step in a scenario sequence.

## 3. Discovery with a deterministic ordering digest (all scenarios)

```console
$ lattice discover -id ls7-discovery-baseline
DISCOVERY CHAIN — request ls7-discovery-baseline
  scope: FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP
  STAGE GOVERNANCE-FILTER — in 5, out 5 — …
  STAGE COLLECTION-FILTER — … (DM-8 accelerator)
  STAGE DISCOVERY — … (real B-8 executor; discovery record persisted)
  STAGE RANKED-CANDIDATES — … (Result References + ordering digest)
  STAGE DESIGNATION-HANDOFF — assertion://… rendered from candidate provenance
  STAGE REFERENCE-RESOLUTION — resolved through (authority, lookup, revalidation, B-7)
  NARROWING: enumerated 5 > governed 5 > collected 5 > discovered 5 > designated 5 > resolved 5 (monotonic true)
  ORDERING DIGEST: 4c12e5f7908888bf07eff578de056bc5b21830c6eeeb67fb49592160e4d1047b
DISCOVER: DONE (DM-1 chain executed and its discovery record persisted)
```

The ordering digest is the stability contract for cross-run and cross-provider equivalence. Documented
limitation: the digest does not change when perspectives are created — discovery is perspective-invariant
at Register Revision 14 (recorded gap G-1).

## 4. Honest refusals (explanation-first documentation)

```console
$ lattice lookup -class SIGNAL
LOOKUP: FAIL: addressing: UNRESOLVED (IR-1): class "SIGNAL" is not a declared register class
$ lattice perspective update ls5-persp-incident -purpose "Attempted evolution."
PERSPECTIVE: FAIL (update): operator: class FA-PERSPECTIVE does not declare a Supersedes binding (UPS-9)
$ lattice inspect engram://ls6-engram-support-health
INSPECT: OUTCOME VISIBILITY-DENIED (honest negative; content withheld, nothing synthesised)
$ lattice discover -class FA-PERSPECTIVE
    DISCOVERY DENIAL (content-free): request scope contains classes outside the ratified discovery scope set
```

## 5. Confidence layering as recorded data (LS-4/LS-7)

```yaml
Canonical Confidence: "0.80"
Perspective Confidence Profiles:
  aunty: "0.85"
  grandad: "0.30"
```

Confidence is a recorded, verified document field (ADR-0115 F1-D5 posture; confidence never alters Fact
Status). Documented limitation: no retrieval operator selects by confidence (recorded gap G-5).

## 6. Understanding formation demonstration (LS-6)

```console
$ go run ./cmd/understanding -root /tmp/ws14ds/understanding-ls6 -evidence-out /tmp/ws14ds/understanding-ls6-evidence
INSPECT:  ecos/understanding/ecos-demonstration@1.0.0 carried digest e38956dac9b81ce1…
UNDERSTANDING: PASS
$ lattice engram create ls6-engram-support-health -perspective ls6-persp-support -knowledge ls6-signal-support-volume -confidence 0.77
ENGRAM: CREATED FA-ENGRAM/ls6-engram-support-health address engram://ls6-engram-support-health
```

Documented limitation: engram production is operator craft over the understanding-event placeholder; the
understanding demonstrator is an echo demonstrator (recorded gap G-2).
