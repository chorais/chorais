# G — Static site architecture recommendation

Status: Advisory. No generator, graph, site or deployment implemented here.

## Evidence and architectural stance

Chorais already has a documentation-only automation ADR and scaffold covering
deterministic navigation, indexing, linking, versioning, metadata, diagrams and
publication gates (E18/E19). Do not discard it or treat it as an implemented
DOCS-V1 static publisher. Compatibility and precedence need explicit resolution.

Lattice demonstrates dependency-light static generation and source-qualified
metadata (X03/X04). Its current search fetches JSON and explicitly directs users
away from `file://` on failure (X05). Therefore it is **not evidence of true
offline file-browsing search support**, and copying it does not meet this
commission's requirement.

Recommend build-time processing with a self-contained HTML/CSS/classic-JS
distribution. No server runtime, database, remote search, API, CDN or online font
should be required by the published bundle. A framework choice is unnecessary
at discovery stage.

## Proposed generation boundaries

```text
Four-folder source census + reviewed eligibility decisions
  -> source acquisition and exact-byte snapshot manifest
  -> record classification and scoped metadata extraction
  -> definition / evidence / interview / temporal-lineage resolution
  -> reviewed semantic graph + explicit gaps and unresolved relationships
  -> audience/capability/architecture/history/governance projections
  -> static rendering and local search assets
  -> validation, deterministic regeneration comparison and release package
```

Discovery does not execute this pipeline beyond its inventory/evidence outputs.
Source-file enumeration must never determine the final site's structure by
itself. Concepts precede reference projections; source parsing does not license
invented definitions. Missing metadata is an error or explicit missing finding,
not an empty success-shaped page.

The graph contract requires six content node kinds, meaningful connectivity,
no orphans and no circular definitions. Existing candidate associations are not
validated edges. If these conditions cannot be met from evidence, report
the blocked graph; do not generate fake links.

## Output and ownership recommendation

Follow the shared website contract's separation:

- source policies and semantic/discovery artefacts in Chorais;
- eventual generated site under the website repository's
  `chorais/generated/`;
- human website additions separately under `chorais/custom/`;
- a release manifest listing every generated path and input hash.

These are proposed future locations, not folders created by this commission.
No live build dependency on Lattice is needed. A versioned export or explicit
build input can supply any deliberately shared schema or primitives.
Do not publish the four-folder repository tree wholesale.

On regeneration, replace only previous-manifest-owned files after containment
checks; fail on unknown conflicting files. Preserve custom content. Rebuilding
with the generated tree absent must recreate the package from approved inputs.
No broad directory deletion is needed for either test or implementation.

## Navigation architecture

Render ordinary HTML links for all essential routes. Include audience indexes,
capability and component indexes, architecture/decision lineage, historical
eras, governance records and open questions. Each page has local breadcrumbs,
meaningful related items, backlinks, source references and scope/status notices.

Relationship browsing needs a usable list/table alternative to any interactive
graph. No generated diagram receives canonical standing. Diagram sources and
scope remain visible; offline diagrams are pre-rendered assets, not a CDN
renderer.

Use explicit relative `*.html` links rather than root-absolute URLs, extensionless
routes or server rewrites. Test arbitrary deployment prefixes and nested pages.
Avoid symlink/path traversal during acquisition and generation.

## Search architecture

Build a local search index with stable record IDs, title, summary/search text,
audience, domain, capability/component, era, source status and independent
publication eligibility. Index only material eligible for that package:
search snippets must not leak content omitted from visible pages.

For true disconnected `file://` browsing:

- ship search data as safely serialised local classic-script assets, or embed
  inert data in HTML with correct escaping;
- do not require `fetch`, ES-module loading, a service worker, remote worker or
  web server for basic search;
- provide HTML alphabetical/topic/evidence indexes when JS is unavailable;
- escape source text for HTML/script contexts and test hostile literal strings;
- expose failed search loading explicitly while retaining working indexes.

Larger corpus size may justify partitioned indexes loaded via local script
elements. Measure bundle size and search performance on the eligible corpus
before choosing a library or segmentation. Do not equate 4,288 input files with
4,288 published pages or select an arbitrary performance threshold as authority.

## Evidence and interview navigation

The approved publication package should contain eligible, sanitised local
source views or excerpts with stable line/fragment anchors; sources must not
link only to sibling working directories or GitHub.
Preserve repository-qualified identity, source revision/hash, passage locator,
original record status, applicable later act and generator revision.

A redacted public source is a distinct derived representation. Keep the
unredacted source identity/hash, redaction decision and representation hash
traceable without including the secret text in the package or index.
Classification and redaction precede source copying.

An interview explorer should distinguish topic, lifecycle, findings, review,
closure/hold and unresolved gaps. Reviewed findings and source authority are
separate. Historical interview preparations must not override later records.

## Publication modes

| Mode | Required behaviour |
|---|---|
| Local HTTP | Any ordinary static file server; no application backend |
| GitHub Pages-style | Deployable at an arbitrary subpath with explicit assets and ordinary HTML links |
| Simple hosting | Same build artefact, no rewrite rules or framework runtime |
| Disconnected offline browsing | Open entry HTML directly; navigation, search, source anchors and diagrams work with network disabled |

The existing website Pages workflow uploads the repository tree (X07).
A future Chorais publication must review that boundary and publish only an
approved staged package or otherwise prove every uploaded file eligible.
This commission changes neither workflow nor hosting configuration.

## Recommended acceptance evidence for a later implementation

1. Build with only declared approved sources; missing policy or required input
   fails with a named diagnostic.
2. Validate every generated local page/asset/source-fragment link, including
   arbitrary nested paths and case-sensitive hosting.
3. Open the same package at root, under a Pages-style prefix and via `file://`
   with networking disabled. Search yields known eligible records and all
   eight audience routes remain distinct.
4. Evidence, interview and relationship traversal work offline; JS-disabled HTML
   navigation remains useful.
5. Verify no restricted text enters pages, source views, search, metadata or
   manifests; test escaping and unsafe paths.
6. Compare two independent builds byte-for-byte using identical input bytes,
   tool revisions and an explicit fixed build timestamp. Wall-clock time must
   not make the deterministic package drift.
7. Rebuild into a fresh output location and compare; verify custom/unowned files
   remain byte-identical and ownership conflicts fail.
8. Validate metadata/status separation, provenance, source preservation,
   accessibility and evidenced graph connectivity before a release claim.

These are future acceptance checks, not tests reported as passing in this
discovery.
