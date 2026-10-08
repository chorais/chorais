"""N7 grounding-matrix derivation (READ-ONLY).

Work unit: N7 — Cluster Materialisation Foundations (HITL-3 Batch N, session N.9).
Generates n7-foundations-evidence.json next to this script by verifying every
architectural claim of cluster-materialisation-foundations.md against its cited
locator. No repository file is modified by this script: every source read is
open-and-read-only; the only write is the generated evidence artefact.

Each claim carries (file, start, end, marker); verified = marker present in the
located slice (1-based inclusive). Existence claims verify path presence (and,
where noted, exact membership). Any verified=false is a contradiction to be
surfaced, never absorbed (N-S6).

Path convention: `file` fields use the record-citation display form
(`chorais/chorais/...` = repo-root name + core-runtime subproject, matching the
Batch N records); on disk the core runtime is single-prefixed, so resolution
strips one leading `chorais/` segment when the joined path does not exist.

Run from the repository root:
    .venv/bin/python tests/results/HITL-3/Batch-N/n7-foundations-derivation.py
"""

from __future__ import annotations

import json
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent / "n7-foundations-evidence.json"

# (id, claim, file, start, end, marker)
SLICE_CLAIMS: list[tuple[str, str, str, int, int, str]] = [
    # --- Authority and origin records (programme records, verified at source) ---
    ("charter-n7", "Charter unit N7 verbatim (Batch N session-log §4 L105)",
     "conversation_history/HITL-3/Batch-N/session-log.md", 105, 105,
     "N7 — Cluster Materialisation Foundations"),
    ("decor-routed-row", "DECOR routed row: cluster stream → N7, planning-only disposition",
     "conversation_history/HITL-3/Batch-N/DECOR.md", 63, 63,
     "Cluster cognition stream preparation"),
    ("decor-nr3", "Ruling N-R3: activation NOT APPROVED; N7 planning only",
     "conversation_history/HITL-3/Batch-N/DECOR.md", 14, 14,
     "N7 covers preparation and materialisation planning only"),
    ("a1-lift-verbatim", "A1 lift of 'no cluster cognition work' scoped to N7 planning; activation excluded",
     "conversation_history/HITL-3/Batch-N/session-log.md", 176, 183,
     'Lift: "no cluster cognition work"'),
    ("a3-grant-verbatim", "A3: cluster materialisation APPROVED for planning only; activation NOT APPROVED",
     "conversation_history/HITL-3/Batch-N/session-log.md", 218, 224,
     "APPROVED for preparation and materialisation"),
    ("origin-cr05", "CR-05: ARBITER resolution vs §16.25.2 — Deferred → Batch N cluster stream",
     "docs/design/cognition/m5s4f-decor-reconciliation.md", 140, 140,
     "ARBITER resolution vs §16.25.2"),
    ("origin-cr11", "CR-11: consensus/arbitration activation order — Deferred; gate-ordering question open",
     "docs/design/cognition/m5s4f-decor-reconciliation.md", 146, 146,
     "Consensus/arbitration activation order"),
    ("origin-o7", "O7: governance-aware reasoning — Deferred (partial); consensus/arbitration real-meaning future",
     "docs/design/cognition/m5s4f-decor-reconciliation.md", 116, 116,
     "real-meaning remains future"),
    ("origin-routing", "§9 remainder routing: CR-05/CR-11/O7 → Batch N cluster cognition stream",
     "docs/design/cognition/m5s4f-decor-reconciliation.md", 177, 177,
     "Batch N cluster cognition stream"),
    ("pause-origin", "Standing-pause origin: 'no cluster cognition work' awaits explicit authority (Batch M §39)",
     "conversation_history/HITL-3/Batch-M/session-log.md", 8564, 8566,
     "no cluster cognition work"),
    ("ruling-16-25-2", "§16.25.2 cluster-deferral ruling: clusters are a deferred item (Batch M M.4)",
     "conversation_history/HITL-3/Batch-M/session-log.md", 5317, 5330,
     "Anything to do with clusters is a"),
    # --- Cluster execution architecture grounding ---
    ("chorus-executor-fence", "ChorusExecutor placeholder fenced off the MVP runtime surface",
     "chorais/chorais/runtime/chorus_executor.py", 1, 18,
     "not supported for the MVP runtime surface"),
    ("surface-fence-error", "UnsupportedRuntimeSurfaceError semantics (NotImplementedError subclass)",
     "chorais/chorais/runtime/surface_fence.py", 6, 25,
     "class UnsupportedRuntimeSurfaceError(NotImplementedError)"),
    ("orchestration-family", "Chorus canonical family module map incl. ChorusRuntime (chorus_core)",
     "chorais/chorais/runtime/orchestration/__init__.py", 208, 262,
     '"ChorusRuntime": ("chorus_core", "ChorusRuntime")'),
    ("build-cluster-runtime", "build_cluster_runtime mapped to the orchestration cluster module",
     "chorais/chorais/runtime/orchestration/__init__.py", 208, 262,
     '"build_cluster_runtime": ("cluster", "build_cluster_runtime")'),
    ("chorus-effective-ir", "chorus_core imports ChorusEffectiveIR from chord.ir.types",
     "chorais/chorais/runtime/orchestration/chorus_core.py", 1, 16,
     "from chord.ir.types import ChorusEffectiveIR"),
    ("admissibility-entities", "RAE governs persona/cluster/assembly/chorus/scena execution under an RGE",
     "chorais/chorais/runtime/admissibility.py", 1, 9,
     "a persona, cluster, assembly, chorus, or scena may execute"),
    ("runtime-ceilings", "RuntimeCeilings carry max_cluster_fanout = 50 (chorus fan-out dimension exists)",
     "chorais/chorais/runtime/admissibility.py", 54, 58,
     "max_cluster_fanout: int = 50"),
    ("identity-envelope", "RuntimeIdentityEnvelope carries cluster_id (cluster execution identity dimension)",
     "chorais/chorais/runtime/admissibility.py", 190, 200,
     "cluster_id: str | None"),
    ("actor-model", "ActorType: personas, clusters, arbiters are cognitive actor types (M.3 capability finding)",
     "cognition/delegation/contracts.py", 108, 117,
     "arbiters are specialised adjudicative actors"),
    ("non-persona-loud", "Delegation resolver fails loudly on non-persona actors (cluster/arbiter deferred)",
     "cognition/engine/runtime.py", 350, 355,
     "Non-persona actors fail loudly"),
    ("cli-cluster-deferral", "Integrated CLI does not offer --cluster; deferral cited to §16.25.2",
     "chorais/chorais/cli/cognition_integration.py", 26, 30,
     "cluster actor execution is deferred"),
    # --- Arbitration grounding ---
    ("arbiter-skeleton-contract", "GovernanceAuthorityArbiter declares the MVP skeleton contract",
     "cognition/governance/arbiter.py", 18, 26,
     "No logic is implemented."),
    ("arbiter-policy-implemented", "Arbiter bodies implement governance policy (drift observation surface)",
     "cognition/governance/arbiter.py", 98, 128,
     "redacted_fields"),
    ("precedence-engine", "PrecedenceArbitrationEngine: deterministic arbitration (X.8.6.5) — in-runtime precedent",
     "chorais/chorais/execution/precedence_engine.py", 159, 169,
     "Deterministic precedence arbitration engine (X.8.6.5)"),
    ("escalation-metadata", "Structured escalation metadata for unresolved arbitration (ESCALATE state)",
     "chorais/chorais/execution/precedence_engine.py", 85, 96,
     "Structured escalation metadata for unresolved arbitration"),
    ("arbiter-golden-contract", "Delegation-boundary golden contracts exercise ARBITER actor (adjudication_outcomes)",
     "tests/golden/test_hitl_3_batch_m_s1_contracts_golden.py", 52, 62,
     "adjudication_outcomes"),
    ("chord-compilation-arbiter", "std-lib arbiter cluster chord compiles to a ClusterModel (integration-tested)",
     "tests/integration/test_chord_compilation.py", 29, 37,
     'reference="path:standard_library/clusters/arbiter/1.0.0/arbiter.chord"'),
    ("cli-default-cluster", "Cognition CLI default cluster reference is arbiter@1.0",
     "cognition/cli/main.py", 47, 48,
     'return "arbiter@1.0"'),
    ("reactive-c5-boundary", "Reactive boundary C-5: record-only activation; no arbiter invoked",
     "cognition/context/trigger_activation.py", 27, 31,
     "no arbiter is invoked"),
    # --- Consensus grounding ---
    ("consensus-strategy", "ConflictResolutionStrategy.CONSENSUS: require consensus; fail if not achievable",
     "chorais/chorais/execution/distributed_registry_conflict_resolver.py", 34, 53,
     'CONSENSUS = "consensus"'),
    ("quorum-state", "ConflictResolutionResult.REQUIRES_QUORUM exists (quorum semantics present)",
     "chorais/chorais/execution/distributed_registry_conflict_resolver.py", 44, 53,
     'REQUIRES_QUORUM = "requires_quorum"'),
    ("consensus-hash", "compute_registry_consensus_hash: canonical cross-node consensus hash",
     "chorais/chorais/execution/distributed_registry_consistency_contract.py", 180, 190,
     "def compute_registry_consensus_hash"),
    ("federation-posture", "validate_distributed_federation: require_consensus_posture (mixed postures violate)",
     "chorais/chorais/execution/evaluators/federation.py", 643, 659,
     "require_consensus_posture: bool = True"),
    ("routing-consensus-default", "DistributedRouter default registry_conflict_strategy is consensus-required",
     "chorais/chorais/routing/distributed_router.py", 77, 83,
     '"consensus-required"'),
    ("consensus-token", "RouteRegistryBridge computes a sha256 consensus token on registry consistency",
     "chorais/chorais/routing/route_registry_bridge.py", 159, 179,
     "consensus_token"),
    # --- Persona distribution / language surfaces ---
    ("cluster-ir", "ClusterIR language IR: cognition/config/identity/governance/inheritance surfaces",
     "chord/ir/types.py", 502, 512,
     "class ClusterIR:"),
    ("persona-effective-ir", "PersonaEffectiveIR effective surface (certified materialisation target)",
     "chord/ir/types.py", 520, 530,
     "class PersonaEffectiveIR:"),
    ("cluster-model-persona-ids", "ClusterModel declares persona_ids + weights — the persona-distribution hook",
     "cognition/engine/contracts.py", 38, 48,
     "persona_ids: Sequence[str] | None = None"),
    ("cluster-definition-loader", "ClusterDefinition wrapper loads/validates ClusterModel definitions",
     "cognition/cluster/model.py", 14, 26,
     "Wrapper for ClusterModel"),
    ("loader-drift-marker", "Skeleton docstring drift marker present in cluster/model.py (observed, surfaced)",
     "cognition/cluster/model.py", 18, 21,
     "All method bodies must raise NotImplementedError()"),
    ("ebnf-cluster-decls", "ClusterCognitionDecl/ClusterConfigDecl in canonical EBNF (unified grammar)",
     "spec/chord.ebnf", 323, 327,
     "ClusterCognitionDecl"),
    ("g4-cluster-decls", "clusterCognitionDecl/clusterConfigDecl in ANTLR4 grammar (EBNF ≡ G4)",
     "chord/grammar/Chord.g4", 288, 296,
     "clusterCognitionDecl"),
    ("stdlib-loader-namespaces", "Standard-library loader documents clusters/arbiter namespace resolution",
     "chord/stdlib/loader.py", 14, 18,
     "clusters/arbiter/1.0.0/arbiter.chord"),
]


def resolve(rel: str) -> Path:
    path = ROOT / rel
    if not path.exists() and rel.startswith("chorais/"):
        stripped = ROOT / rel[len("chorais/"):]
        if stripped.exists():
            return stripped
    return path


def check_slice(claim_id: str, claim: str, rel: str, start: int, end: int, marker: str) -> dict:
    path = resolve(rel)
    entry = {
        "id": claim_id, "claim": claim, "file": rel, "locator": f"{start}-{end}",
        "kind": "slice", "marker": marker, "verified": False, "note": "",
    }
    if not path.exists():
        entry["note"] = "file missing"
        return entry
    lines = path.read_text(encoding="utf-8").splitlines()
    if not (1 <= start <= end <= len(lines)):
        entry["note"] = f"locator out of range (file has {len(lines)} lines)"
        return entry
    slice_text = "\n".join(lines[start - 1 : end])
    import re

    norm = lambda s: re.sub(r"\s+", " ", s)
    entry["verified"] = norm(marker) in norm(slice_text)
    if not entry["verified"]:
        entry["note"] = "marker not found in located slice (whitespace-normalised comparison)"
    return entry


STDLIB_CLUSTERS = ["arbiter", "divergent_explorer", "mediator", "outcome_reviewer", "synthesiser"]
SUTARTI_MODULES = [
    "adapter.py", "dispatch.py", "execution_envelopes.py", "execution_runtime.py",
    "envelopes.py", "errors.py", "failover.py", "load_balancing.py", "metadata.py",
    "node_schema.py", "registry.py", "retry.py", "routing.py", "safety.py",
    "scheduling.py", "topology.py", "verification.py",
]


def check_exists(claim_id: str, claim: str, rel: str, extra: dict | None = None) -> dict:
    path = ROOT / rel
    entry = {
        "id": claim_id, "claim": claim, "file": rel, "locator": "existence",
        "kind": "existence", "marker": "", "verified": path.exists(), "note": "",
    }
    if extra:
        entry.update(extra)
    return entry


def build_claims() -> list[dict]:
    claims = [check_slice(*c) for c in SLICE_CLAIMS]

    # Existence claims
    claims.append(check_exists(
        "stdlib-arbiter-chord", "Standard-library arbiter cluster chord exists",
        "standard_library/clusters/arbiter/1.0.0/arbiter.chord"))
    census = sorted(
        p.name for p in (ROOT / "standard_library" / "clusters").iterdir() if p.is_dir())
    claims.append({
        "id": "stdlib-cluster-census",
        "claim": "Standard-library cluster set is exactly the five known clusters (1.0.0)",
        "file": "standard_library/clusters/", "locator": "directory census",
        "kind": "existence", "marker": ",".join(STDLIB_CLUSTERS),
        "verified": census == sorted(STDLIB_CLUSTERS),
        "note": f"census={census}",
    })
    claims.append(check_exists(
        "materialisation-precedent",
        "Batch M materialisation precedent cell (model-b/outputs.<scenario>/<persona>/response.txt)",
        "tests/results/HITL-3/Batch-M/materialisations-f/model-b/outputs.SC-K-tier1-priority/librarian/response.txt"))
    claims.append(check_exists(
        "activation-criteria-precedent",
        "Batch M activation-acceptance-criteria artefact exists (m5s4d5, trigger-activation D-5)",
        "tests/results/HITL-3/Batch-M/m5s4d5-activation-acceptance-criteria.json"))
    for rel in ("docs/design/chorais/cognition-engine-api.md",
                "docs/design/chorais/persona-cognition-engine.md"):
        claims.append(check_exists(
            f"design-contract:{Path(rel).name}", "Arbiter/cluster skeleton authoritative design contract exists", rel))
    sutarti = ROOT / "sutarti" / "cluster"
    present = sorted(p.name for p in sutarti.iterdir() if p.is_file() and p.suffix == ".py")
    missing = sorted(set(SUTARTI_MODULES) - set(present))
    claims.append({
        "id": "sutarti-cluster-census",
        "claim": "Distributed-runtime cluster module family present in sutarti/cluster (17 modules)",
        "file": "sutarti/cluster/", "locator": "module census",
        "kind": "existence",
        "marker": ",".join(SUTARTI_MODULES),
        "verified": not missing,
        "note": f"missing={missing}" if missing else f"count={len(present)}",
    })
    manifest = ROOT / "ensemble" / "freeze_manifest_x10.json"
    entry = check_exists(
        "ensemble-freeze-manifest",
        "Orchestration root maintains frozen persona bundles (freeze manifest present)",
        "ensemble/freeze_manifest_x10.json")
    if manifest.exists():
        top = sorted(json.loads(manifest.read_text(encoding="utf-8")).keys())
        expected = sorted(["compatibility", "files", "namespace", "provenance", "schema_version", "version"])
        entry["verified"] = top == expected
        entry["note"] = f"top-level keys={top}"
    claims.append(entry)
    return claims


def main() -> None:
    claims = build_claims()
    passed = sum(1 for c in claims if c["verified"])
    failed = [c["id"] for c in claims if not c["verified"]]
    payload = {
        "record": "N7 grounding-matrix evidence (cluster-materialisation-foundations.md)",
        "work_unit": "N7 — Cluster Materialisation Foundations",
        "tranche": "HITL-3 Batch N (ACTIVE)",
        "session": "N.9",
        "generated": date.today().isoformat(),
        "derivation": "tests/results/HITL-3/Batch-N/n7-foundations-derivation.py (read-only; this JSON is its generated output — FM-16 anti-transcription)",
        "verification_rule": "verified = marker present in the 1-based inclusive locator slice, or path/directory membership as noted; any verified=false is a contradiction to surface (N-S6), never absorb",
        "counts": {"total": len(claims), "verified": passed, "failed": len(failed)},
        "failed_claim_ids": failed,
        "all_verified": not failed,
        "claims": claims,
    }
    OUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"N7 grounding matrix: {passed}/{len(claims)} claims verified")
    if failed:
        print("FAILED CLAIMS (contradictions — surface, never absorb):")
        for cid in failed:
            print(f"  - {cid}")
    print(f"evidence artefact: {OUT}")


if __name__ == "__main__":
    main()