"""WS6-D D6: institutional source-of-origin provenance chains.

AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D6-INSTITUTIONAL-PROVENANCE-AND-REPLAY-
IMPLEMENTATION-PLAN-01 §2/§3/§4.

Every accepted collective outcome is traceable through an attributable chain
to the recorded sources and execution events that contributed to it. The
chain distinguishes the original source, the member that consumed or produced
the contribution, the execution and materialisation events, subsequent
transformations, the collective evaluation and the final decision or
non-converged outcome.

Provenance preserves the difference between evidence that is DIRECTLY
OBSERVED (a journalled record or trace event), evidence INHERITED from an
upstream record (an identity mapping), and information that is UNAVAILABLE
(an explicit absence classification). Missing provenance is never fabricated:
a final member identity alone never establishes source of origin, and a
Registry object establishes the identity of a persona definition without
being the original source of a generated claim. The chain claims no more
than its evidence establishes.

Representation: an append-only directed chain of typed nodes and explicit
relations (plan §4 conceptual schema, reconciled to the runtime's dict-based
canonical-JSON evidence convention). Integrity is a canonical-JSON SHA-256
digest over the chain payload (same convention as the accepted-output
journal), recomputable for tamper detection. Validation rejects duplicate
identities, unknown vocabulary, dangling references and cyclic references;
replay reconstructs the recorded chain without provider calls.
"""

from __future__ import annotations

import copy
import hashlib
import json
from typing import Any, Iterable, Mapping

# The closed node-kind vocabulary. The nine ORIGIN categories of plan §3.2
# come first; the remaining kinds are structural (evaluation, deliberation,
# institutional authority, governance, outcome) and the explicit absence
# classification. Kinds are evidence categories, not authority grants: no
# node kind confers decision authority.
NODE_KINDS: frozenset[str] = frozenset(
    {
        # Plan §3.2 origin categories
        "authored_chord_input",
        "calling_scena_input",
        "prior_stage_output",
        "member_output",
        "tool_output",
        "provider_response",
        "registry_object",
        "recorded_replay_input",
        "collective_derived",
        # Structural kinds
        "evaluation",
        "deliberation_round",
        "chairman_action",
        "arbiter_action",
        "governance_decision",
        "decision_outcome",
        # Explicit absence (evidence_class is always "unavailable")
        "source_absence",
    }
)

# The closed edge-relation vocabulary. Every edge carries exactly one
# explicit relationship; relations never imply authority.
EDGE_RELATIONS: frozenset[str] = frozenset(
    {
        "produced",
        "consumed",
        "evaluated",
        "convened",
        "adjudicated",
        "contributed_to",
        "governed",
        "revised_from",
        "resolved_from",
    }
)

# Directly observed vs inherited vs unavailable (plan §2/§3).
EVIDENCE_CLASSES: frozenset[str] = frozenset(
    {"observed", "inherited", "unavailable"}
)

# The chain schema version. Additive evolution only; a version mismatch is
# an explicit integrity failure, never a silent reinterpretation.
INSTITUTIONAL_PROVENANCE_SCHEMA_VERSION = "ws6d-institutional-provenance:1.0"


def _canonical_json(value: Any) -> str:
    """Canonical JSON representation (sorted keys, compact separators,
    non-ASCII preserved) — the same convention as the accepted-output
    journal's digest machinery (EMJ-S06), so chain digests and record
    digests verify under one independent recomputation rule."""
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def chain_digest(chain: Mapping[str, Any]) -> str:
    """SHA-256 over the canonical JSON of the chain payload.

    The payload is the chain WITHOUT its ``integrity`` block (which carries
    the digest itself); every consumer can recompute it independently.
    """
    payload = {key: value for key, value in chain.items() if key != "integrity"}
    return hashlib.sha256(_canonical_json(payload).encode("utf-8")).hexdigest()


def verify_chain_digest(chain: Mapping[str, Any], expected_digest: str) -> bool:
    """Recompute the chain digest and compare (tamper detection)."""
    integrity = chain.get("integrity")
    recorded: Any = None
    if isinstance(integrity, Mapping):
        recorded = integrity.get("digest")
    if recorded is None:
        recorded = expected_digest
    return chain_digest(chain) == recorded


def build_institutional_provenance_chain(
    *,
    execution_id: str,
    stage_id: str,
    decision_mode: str,
    outcome: Mapping[str, Any],
    round_provenance: Mapping[str, Any],
    cluster_provenance: Mapping[str, Any],
    member_records: Iterable[Any],
    stage_events: Iterable[Mapping[str, Any]] | None = None,
) -> dict[str, Any]:
    """Build the institutional provenance chain for one collective outcome.

    Inputs are the evidenced surfaces already present at the collective
    journalling boundary (all additive reads — nothing is fabricated):

    * ``outcome`` — the ``ws6d-collective-outcome`` payload (decision
      status, resolution, evaluations, agreement summary, optional
      deliberation/arbiter-adjudication evidence).
    * ``round_provenance`` — the journalled round/evaluation attribution.
    * ``cluster_provenance`` — the stage cluster-provenance dict (cluster
      identity, arbitration, member statuses, collective-decision config).
    * ``member_records`` — the execution journal's accepted-output records
      for this stage (duck-typed: the builder reads only the record
      attributes it needs). These carry the per-document origin evidence:
      persona identity, provider/model, governance, output digest,
      member/output identity and invocation identity.
    * ``stage_events`` — the stage trace events. ``binding_resolved``
      events carry WS-3 reference provenance (upstream stage-outputs
      identity where mapped); ``tool_result`` events carry tool-origin
      evidence. Only what the events actually record is emitted.

    Nodes and edges are sorted deterministically so the digest is stable
    across otherwise-identical executions.
    """
    # The builder iterates the member records several times (contributions,
    # revision grouping, round-partition linking); materialise defensively so
    # a generator argument cannot silently truncate later passes.
    member_records = list(member_records)
    nodes: list[dict[str, Any]] = []
    edges: list[dict[str, Any]] = []

    def _node(node_id: str, kind: str, evidence_class: str, **attributes: Any) -> str:
        entry: dict[str, Any] = {
            "id": node_id,
            "kind": kind,
            "evidence_class": evidence_class,
        }
        for key, value in attributes.items():
            if value is not None:
                entry[key] = value
        nodes.append(entry)
        return node_id

    def _edge(source: str, target: str, relation: str) -> None:
        edges.append({"from": source, "to": target, "relation": relation})

    # -- Origin: the calling Scena and the authored Chord cluster ----------
    # The authored cluster declaration is observed evidence (the cluster
    # provenance records it at execution time); the calling-Scena input is
    # evidenced by the stage execution itself.
    cluster = cluster_provenance.get("cluster")
    cluster_name: Any = cluster.get("name") if isinstance(cluster, Mapping) else None
    cluster_version: Any = (
        cluster.get("version") if isinstance(cluster, Mapping) else None
    )
    scena_node = _node(
        "origin:calling-scena",
        "calling_scena_input",
        "observed",
        execution_id=execution_id,
        stage_id=stage_id,
    )
    authored_node = _node(
        "origin:authored-cluster",
        "authored_chord_input",
        "observed",
        cluster_name=cluster_name,
        cluster_version=cluster_version,
        source=cluster_provenance.get("source"),
    )
    _edge(scena_node, authored_node, "produced")

    # -- Member contributions: per-document origin from the journal --------
    # Accepted-output records are the recorded source evidence for member
    # outputs: each carries the persona identity, provider/model attribution,
    # governance posture, output digest, member/output identity and the
    # invocation identity, all observed at the acceptance boundary.
    contributions_by_invocation: dict[int, list[str]] = {}
    contributions_by_member: dict[str, list[tuple[int, str]]] = {}
    seen_members: set[str] = set()
    for record in member_records:
        member_id = getattr(record, "member_id", None) or getattr(
            record, "persona_name", None
        )
        if member_id is None:
            continue
        invocation_index = int(getattr(record, "invocation_index", 0) or 0)
        output_index = getattr(record, "output_index", None)
        # The invocation index is part of the node identity (WS6-D D6:
        # R-D6-03/DS-15 — round identity prevents evidence collision). A
        # member revising its contribution in a later deliberation round
        # produces a NEW accepted-output record with the same member and
        # output identity but a distinct invocation; the revision is a
        # distinct attributable node, never a silent overwrite of the
        # earlier round's node.
        contribution_id = (
            f"contribution:{member_id}:{invocation_index}:{output_index or 0}"
        )
        provider = getattr(record, "provider", None)
        model = getattr(record, "model", None)
        # W7-M5: additive model-attribution carriage. The provenance
        # distinction is preserved — the provider_response node establishes
        # where text was GENERATED, never the factual origin of its claims.
        model_attribution = getattr(record, "model_attribution", None)
        output_digest = getattr(record, "output_digest", None)
        persona_name = getattr(record, "persona_name", None)
        persona_version = getattr(record, "persona_version", None)
        governance = getattr(record, "governance", None)
        authored_alias = getattr(record, "authored_alias", None)
        materialisation = getattr(record, "materialisation", None)
        _node(
            contribution_id,
            "member_output",
            "observed",
            member_id=str(member_id),
            output_index=output_index,
            authored_alias=authored_alias,
            persona_name=persona_name,
            persona_version=persona_version,
            invocation_index=invocation_index,
            provider=provider,
            model=model,
            governance=governance,
            materialisation=materialisation,
            output_digest=output_digest,
            origin_reference=(
                f"accepted-output:{execution_id}:{stage_id}:"
                f"{invocation_index}:{persona_name}:{member_id}:{output_index or 0}"
            ),
        )
        _edge(authored_node, contribution_id, "consumed")
        # Provider-response origin: attributed only WHERE EVIDENCED. The
        # provider/model attribution establishes where text was generated —
        # not the factual origin of every claim within it — so the node
        # carries exactly the record's attribution and nothing more.
        if provider:
            provider_id = f"provider-response:{invocation_index}:{output_index or 0}"
            _node(
                provider_id,
                "provider_response",
                "observed",
                provider=provider,
                model=model,
                invocation_index=invocation_index,
                output_index=output_index,
                output_digest=output_digest,
                model_attribution=(
                    copy.deepcopy(dict(model_attribution))
                    if isinstance(model_attribution, Mapping)
                    else None
                ),
            )
            _edge(provider_id, contribution_id, "produced")
        # Registry-object origin: the persona identity resolved through the
        # Registry boundary (name/version establish the definition identity,
        # never the claim origin).
        if persona_name:
            registry_node_id = f"registry-object:{persona_name}:{persona_version or ''}"
            if registry_node_id not in {node["id"] for node in nodes}:
                _node(
                    registry_node_id,
                    "registry_object",
                    "observed",
                    persona_name=persona_name,
                    persona_version=persona_version,
                    origin_reference=f"registry:persona:{persona_name}",
                )
            _edge(contribution_id, registry_node_id, "resolved_from")
        contributions_by_invocation.setdefault(invocation_index, []).append(
            contribution_id
        )
        seen_members.add(str(member_id))
        contributions_by_member.setdefault(str(member_id), []).append(
            (invocation_index, contribution_id)
        )

    # Member revisions: the same logical member producing outputs at
    # different invocation indices across deliberation rounds. The revision
    # edge links the later invocation's outputs to the member's immediately
    # preceding invocation's outputs (same member, later round); earlier
    # evidence is never overwritten.
    for member_id, entries in contributions_by_member.items():
        ordered = sorted(entries)
        groups: dict[int, list[str]] = {}
        for invocation_index, contribution_id in ordered:
            groups.setdefault(invocation_index, []).append(contribution_id)
        invocation_order = sorted(groups)
        for position in range(1, len(invocation_order)):
            later = invocation_order[position]
            earlier = invocation_order[position - 1]
            for later_id in groups[later]:
                for earlier_id in groups[earlier]:
                    _edge(later_id, earlier_id, "revised_from")

    # -- Governance: admission/refusal posture over the member body --------
    member_statuses = cluster_provenance.get("member_statuses")
    governance_node = _node(
        "governance:member-admission",
        "governance_decision",
        "observed",
        member_statuses=(
            dict(member_statuses) if isinstance(member_statuses, Mapping) else None
        ),
    )
    for contribution_ids in contributions_by_invocation.values():
        for contribution_id in contribution_ids:
            _edge(governance_node, contribution_id, "governed")

    # Explicit absence: a member whose admission posture is refused or
    # failed but which produced NO accepted-output record has no source
    # evidence — classified explicitly, never fabricated.
    if isinstance(member_statuses, Mapping):
        members_with_records = set(contributions_by_member)
        for output_key, status in sorted(member_statuses.items()):
            status_text = str(status)
            if status_text not in ("refused", "failed"):
                continue
            # Output keys are authored aliases (optionally "alias#index");
            # match against recorded authored aliases and member ids.
            alias = str(output_key).split("#", 1)[0]
            if alias in members_with_records:
                continue
            absence_id = f"absence:{output_key}"
            _node(
                absence_id,
                "source_absence",
                "unavailable",
                member_alias=alias,
                status=status_text,
                classification="no_accepted_output_record",
            )
            _edge(governance_node, absence_id, "governed")

    # -- Upstream and tool origins from the stage trace events -------------
    # binding_resolved events carry WS-3 reference provenance: a
    # ``stages.*`` reference consumed upstream stage outputs (identity
    # mapping provenance where the authored→plan mapping applied). The
    # invocation index links the consumed origin to the specific member
    # invocation whose authored marker resolved it.
    for event in stage_events or ():
        if not isinstance(event, Mapping):
            continue
        kind = event.get("event_kind")
        metadata = event.get("metadata")
        if not isinstance(metadata, Mapping):
            continue
        if kind == "binding_resolved":
            reference = str(metadata.get("reference") or "")
            root = str(metadata.get("root") or reference.split(".", 1)[0])
            if root not in ("stages", "stage"):
                continue
            invocation_index = metadata.get("invocation_index")
            upstream_id = f"prior-stage-output:{reference}"
            mapping = None
            if metadata.get("identity_source") is not None:
                mapping = {
                    "identity_source": metadata.get("identity_source"),
                    "authored_stage_ref": metadata.get("authored_stage_ref"),
                    "plan_stage_id": metadata.get("plan_stage_id"),
                }
            if upstream_id not in {node["id"] for node in nodes}:
                _node(
                    upstream_id,
                    "prior_stage_output",
                    "observed",
                    reference=reference,
                    identity_mapping=mapping,
                )
            if invocation_index is not None:
                for contribution_id in contributions_by_invocation.get(
                    int(invocation_index), []
                ):
                    _edge(upstream_id, contribution_id, "consumed")
        elif kind == "tool_result":
            invocation_index = metadata.get("invocation_index")
            tool_id = metadata.get("tool_id") or metadata.get("tool")
            tool_node_id = f"tool-output:{tool_id}:{invocation_index}"
            _node(
                tool_node_id,
                "tool_output",
                "observed",
                tool_id=tool_id,
                invocation_index=invocation_index,
            )
            if invocation_index is not None:
                for contribution_id in contributions_by_invocation.get(
                    int(invocation_index), []
                ):
                    _edge(tool_node_id, contribution_id, "produced")

    # -- Collective evaluation and deliberation rounds ---------------------
    evaluations = round_provenance.get("evaluations")
    evaluation_node_ids: dict[str, str] = {}
    if isinstance(evaluations, Mapping):
        for evaluation_name in ("cce", "equal_voice"):
            entry = evaluations.get(evaluation_name)
            if not isinstance(entry, Mapping):
                continue
            evaluated = bool(entry.get("evaluated", False))
            evaluation_id = f"evaluation:{evaluation_name}"
            attributes: dict[str, Any] = {"evaluated": evaluated}
            if evaluated and evaluation_name == "equal_voice":
                agreement = outcome.get("agreement")
                if isinstance(agreement, Mapping):
                    attributes["procedure"] = agreement.get("procedure")
                    attributes["agreement_threshold"] = agreement.get(
                        "agreement_threshold"
                    )
                    if agreement.get("weighting_policy") is not None:
                        attributes["weighting_policy"] = agreement.get(
                            "weighting_policy"
                        )
                    if agreement.get("dissent_ratio") is not None:
                        attributes["dissent_ratio"] = agreement.get("dissent_ratio")
                    if agreement.get("veto_status") is not None:
                        attributes["veto_status"] = agreement.get("veto_status")
            _node(evaluation_id, "evaluation", "observed", **attributes)
            evaluation_node_ids[evaluation_name] = evaluation_id
            if evaluated:
                for contribution_ids in contributions_by_invocation.values():
                    for contribution_id in contribution_ids:
                        _edge(contribution_id, evaluation_id, "evaluated")

    # Deliberation rounds (WS6-D D5 zero-based round identity): per-round
    # records come from the outcome's deliberation evidence; the chairman
    # convenes rounds only where the round record attributes it.
    #
    # Round participation is precomputed BEFORE the round loop: the round's
    # recorded member identities (the round ``member_statuses`` keys) link
    # to the member's contribution nodes. Each participating member
    # produces exactly one accepted-output record per participated round
    # (one invocation), so the member's k-th invocation links to the k-th
    # round its recorded identity appears in — an evidence-derived pairing,
    # never a fabricated claim. Where the recorded evidence does not align
    # (counts differ), the member links to NO round rather than
    # over-claiming participation it cannot substantiate (plan §2:
    # provenance never claims more than its evidence establishes).
    deliberation = outcome.get("deliberation")
    if isinstance(deliberation, Mapping):
        rounds = deliberation.get("rounds")
        if isinstance(rounds, list):
            round_participation_edges: list[tuple[str, str]] = []
            round_entries = [
                round_entry for round_entry in rounds if isinstance(round_entry, Mapping)
            ]
            for member_id, entries in sorted(contributions_by_member.items()):
                matched_rounds = [
                    round_entry.get("round_index")
                    for round_entry in round_entries
                    if isinstance(round_entry.get("member_statuses"), Mapping)
                    and any(
                        str(output_key).split("#", 1)[0]
                        in _recorded_identity_names_for_member(
                            member_records, member_id
                        )
                        for output_key in round_entry["member_statuses"]
                    )
                ]
                invocations = sorted(invocation for invocation, _ in entries)
                if len(invocations) != len(matched_rounds):
                    continue
                invocation_to_round = dict(zip(invocations, matched_rounds))
                for invocation, contribution_id in entries:
                    matched_round = invocation_to_round.get(invocation)
                    if matched_round is not None:
                        round_participation_edges.append(
                            (contribution_id, f"round:{matched_round}")
                        )
            chairman_alias: Any = None
            chairman_rounds: list[int] = []
            for round_entry in rounds:
                if not isinstance(round_entry, Mapping):
                    continue
                round_index = round_entry.get("round_index")
                round_id = f"round:{round_index}"
                _node(
                    round_id,
                    "deliberation_round",
                    "observed",
                    round_index=round_index,
                    decision_mode=round_entry.get("decision_mode"),
                    decision_status=round_entry.get("decision_status"),
                    reason_code=round_entry.get("reason_code"),
                    eligible_member_count=round_entry.get("eligible_member_count"),
                    termination=round_entry.get("termination"),
                    member_statuses=(
                        dict(round_entry["member_statuses"])
                        if isinstance(round_entry.get("member_statuses"), Mapping)
                        else None
                    ),
                )
                _edge(round_id, f"outcome:{stage_id}:{decision_mode}", "contributed_to")
                for contribution_id, participation_round in round_participation_edges:
                    if participation_round == round_id:
                        _edge(contribution_id, round_id, "evaluated")
                convened_by = round_entry.get("convened_by")
                if convened_by:
                    chairman_alias = convened_by
                    if round_index not in chairman_rounds:
                        chairman_rounds.append(round_index)
            if chairman_alias is not None:
                chairman_id = f"chairman:{chairman_alias}"
                _node(
                    chairman_id,
                    "chairman_action",
                    "observed",
                    authored_alias=str(chairman_alias),
                    authority="manage_rounds",
                    rounds_convened=chairman_rounds,
                )
                for round_index in chairman_rounds:
                    _edge(chairman_id, f"round:{round_index}", "convened")

    # -- Arbiter adjudication (explicitly appointed authority only) --------
    arbiter_evidence = outcome.get("arbiter_adjudication")
    if isinstance(arbiter_evidence, Mapping):
        arbiter_alias = arbiter_evidence.get("authored_alias") or arbiter_evidence.get(
            "arbiter_alias"
        )
        arbiter_id = f"arbiter:{arbiter_alias or 'appointed'}"
        _node(
            arbiter_id,
            "arbiter_action",
            "observed",
            authored_alias=(
                str(arbiter_alias) if arbiter_alias is not None else None
            ),
            authority="resolve_conflict",
            value_type=arbiter_evidence.get("value_type"),
            document_index=arbiter_evidence.get("document_index"),
            rationale=arbiter_evidence.get("rationale"),
            error=arbiter_evidence.get("error"),
        )
        _edge(
            arbiter_id,
            f"outcome:{stage_id}:{decision_mode}",
            "adjudicated",
        )

    # -- The recorded collective outcome -----------------------------------
    resolution = outcome.get("resolution")
    decision = outcome.get("decision")
    outcome_node = _node(
        f"outcome:{stage_id}:{decision_mode}",
        "decision_outcome",
        "observed",
        schema_version=outcome.get("schema_version"),
        decision_status=outcome.get("decision_status"),
        resolution_strategy=(
            resolution.get("strategy") if isinstance(resolution, Mapping) else None
        ),
        resolution_result=(
            resolution.get("result") if isinstance(resolution, Mapping) else None
        ),
        decision_reached=(
            decision.get("reached") if isinstance(decision, Mapping) else None
        ),
        value_present=(
            decision.get("value_present") if isinstance(decision, Mapping) else None
        ),
        reason_code=(
            (outcome.get("reason") or {}).get("code")
            if isinstance(outcome.get("reason"), Mapping)
            else None
        ),
        execution_id=execution_id,
        stage_id=stage_id,
        decision_mode=decision_mode,
        journal_reference=(
            dict(outcome["journal_reference"])
            if isinstance(outcome.get("journal_reference"), Mapping)
            else None
        ),
    )
    for evaluation_id in evaluation_node_ids.values():
        _edge(evaluation_id, outcome_node, "contributed_to")

    nodes.sort(key=lambda node: node["id"])
    edges.sort(key=lambda edge: (edge["from"], edge["to"], edge["relation"]))
    chain: dict[str, Any] = {
        "schema_version": INSTITUTIONAL_PROVENANCE_SCHEMA_VERSION,
        "outcome_reference": {
            "execution_id": execution_id,
            "stage_id": stage_id,
            "decision_mode": decision_mode,
        },
        "nodes": nodes,
        "edges": edges,
    }
    chain["integrity"] = {
        "algorithm": "sha256",
        "digest": chain_digest(chain),
    }
    return chain


def _recorded_identity_names_for_member(
    member_records: Iterable[Any], member_id: str
) -> frozenset[str]:
    """Every recorded identity name for a member id (WS6-D D6).

    The set covers the logical member id itself, the recorded persona name
    and the authored alias where carried — the round ``member_statuses``
    keys are recorded identities, and matching against ALL of them keeps
    aliased members attributable (a persona name is recorded evidence of
    the member's identity; it confers no authority).
    """
    names: set[str] = {member_id}
    for record in member_records:
        if str(getattr(record, "member_id", "") or "") == member_id:
            for attribute in ("persona_name", "authored_alias"):
                value = getattr(record, attribute, None)
                if value is not None:
                    names.add(str(value))
    return frozenset(names)


def validate_chain(chain: Mapping[str, Any]) -> list[str]:
    """Validate chain integrity; return the list of violations (empty = valid).

    Rejections (plan §4 mandatory properties): unknown schema version,
    duplicate node identities, unknown node kinds / relations / evidence
    classes, dangling edge references, cyclic references and fabricated
    absence nodes (an absence node must carry the ``unavailable`` evidence
    class and nothing presented as observed evidence).
    """
    errors: list[str] = []
    if chain.get("schema_version") != INSTITUTIONAL_PROVENANCE_SCHEMA_VERSION:
        errors.append(
            f"unknown chain schema_version {chain.get('schema_version')!r}"
        )
    nodes = chain.get("nodes")
    edges = chain.get("edges")
    if not isinstance(nodes, list) or not isinstance(edges, list):
        errors.append("chain must carry list-shaped nodes and edges")
        return errors
    seen_ids: set[str] = set()
    for node in nodes:
        if not isinstance(node, Mapping):
            errors.append("node must be a mapping")
            continue
        node_id = node.get("id")
        if not isinstance(node_id, str) or not node_id:
            errors.append("node id must be a non-empty string")
            continue
        if node_id in seen_ids:
            errors.append(f"duplicate node id {node_id!r}")
        seen_ids.add(node_id)
        if node.get("kind") not in NODE_KINDS:
            errors.append(f"node {node_id!r} carries unknown kind {node.get('kind')!r}")
        if node.get("evidence_class") not in EVIDENCE_CLASSES:
            errors.append(
                f"node {node_id!r} carries unknown evidence_class "
                f"{node.get('evidence_class')!r}"
            )
        if node.get("kind") == "source_absence" and node.get("evidence_class") != (
            "unavailable"
        ):
            errors.append(
                f"absence node {node_id!r} must carry the unavailable "
                "evidence class"
            )
    adjacency: dict[str, list[str]] = {}
    for edge in edges:
        if not isinstance(edge, Mapping):
            errors.append("edge must be a mapping")
            continue
        source = edge.get("from")
        target = edge.get("to")
        if source not in seen_ids:
            errors.append(f"edge references unknown source node {source!r}")
        if target not in seen_ids:
            errors.append(f"edge references unknown target node {target!r}")
        if edge.get("relation") not in EDGE_RELATIONS:
            errors.append(
                f"edge {source!r}->{target!r} carries unknown relation "
                f"{edge.get('relation')!r}"
            )
        if isinstance(source, str) and isinstance(target, str):
            adjacency.setdefault(source, []).append(target)
    # Cyclic references fail integrity validation (plan §4).
    visiting: set[str] = set()
    visited: set[str] = set()

    def _visit(node_id: str) -> None:
        if node_id in visiting:
            errors.append(f"cyclic reference detected at node {node_id!r}")
            return
        if node_id in visited:
            return
        visiting.add(node_id)
        for target in adjacency.get(node_id, ()):
            _visit(target)
        visiting.discard(node_id)
        visited.add(node_id)

    for node_id in sorted(seen_ids):
        _visit(node_id)
    return errors


def _adjacency(chain: Mapping[str, Any], direction: str) -> dict[str, list[str]]:
    result: dict[str, list[str]] = {}
    for edge in chain.get("edges", ()):
        if not isinstance(edge, Mapping):
            continue
        source = edge.get("from")
        target = edge.get("to")
        if not isinstance(source, str) or not isinstance(target, str):
            continue
        key, value = (source, target) if direction == "forward" else (target, source)
        result.setdefault(key, []).append(value)
    return result


def trace_forward(chain: Mapping[str, Any], node_id: str) -> list[str]:
    """All node ids REACHABLE FROM ``node_id`` along edge direction
    (source → outcome): which outcomes a source influenced."""
    adjacency = _adjacency(chain, "forward")
    seen: set[str] = set()
    frontier = [node_id]
    while frontier:
        current = frontier.pop()
        for target in adjacency.get(current, ()):
            if target not in seen:
                seen.add(target)
                frontier.append(target)
    return sorted(seen)


def trace_backward(chain: Mapping[str, Any], node_id: str) -> list[str]:
    """All node ids that REACH ``node_id`` along edge direction
    (origin → outcome): the originating sources behind an outcome."""
    adjacency = _adjacency(chain, "backward")
    seen: set[str] = set()
    frontier = [node_id]
    while frontier:
        current = frontier.pop()
        for source in adjacency.get(current, ()):
            if source not in seen:
                seen.add(source)
                frontier.append(source)
    return sorted(seen)


def node_ids_by_kind(chain: Mapping[str, Any], kind: str) -> list[str]:
    """All node ids of one kind (deterministic order)."""
    return sorted(
        node["id"]
        for node in chain.get("nodes", ())
        if isinstance(node, Mapping) and node.get("kind") == kind
    )


def classify_absence(*, kind: str, member_id: str | None, reason: str) -> dict[str, Any]:
    """An explicit absence classification node (never a fabricated origin).

    Used wherever a provenance dimension's evidence is unavailable: the
    node records WHAT is absent and WHY, carries the ``unavailable``
    evidence class and claims nothing else.
    """
    if kind not in NODE_KINDS:
        raise ValueError(f"absence node kind must come from NODE_KINDS: {kind!r}")
    node_id = f"absence:{member_id or reason}"
    return {
        "id": node_id,
        "kind": kind,
        "evidence_class": "unavailable",
        "classification": reason,
        **({"member_id": member_id} if member_id is not None else {}),
    }
