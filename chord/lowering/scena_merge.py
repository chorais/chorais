"""
Scena Merger for H.3.1 Merge Semantics.

Operates at the ScenaIR level to merge fragments, apply inheritance,
detect conflicts, and inject origin tracking for the EffectiveIRBuilder.
"""

from __future__ import annotations

import copy
from typing import Dict, List, Optional, Any
from chord.ir.types import (
    MemoryConfigIR,
    MetadataIR,
    ProviderConfigIR,
    SafetyConfigIR,
    ScenaIR,
    StageIR,
    TransitionIR,
)


class ScenaMergeError(Exception):
    pass


class ScenaMerger:
    def merge_scenas(self, scenas_by_name: Dict[str, List[ScenaIR]]) -> Dict[str, ScenaIR]:
        self._detect_cycles(scenas_by_name)
        merged_scenas: Dict[str, ScenaIR] = {}
        
        for name in scenas_by_name.keys():
            merged_scenas[name] = self._resolve_scena(name, scenas_by_name, merged_scenas)
            
        return merged_scenas

    def _detect_cycles(self, scenas_by_name: Dict[str, List[ScenaIR]]) -> None:
        for name in scenas_by_name:
            visited: set[str] = set()
            stack: List[str] = [name]
            
            while stack:
                current = stack.pop()
                if current in visited:
                    cycle = " -> ".join(list(visited) + [current])
                    raise ScenaMergeError(f"SCENA_INHERITANCE_CYCLE: Circular scena inheritance detected: {cycle}")
                visited.add(current)
                
                fragments = scenas_by_name.get(current, [])
                extends_set = {f.extends for f in fragments if f.extends}
                if len(extends_set) > 1:
                    raise ScenaMergeError(f"Scena '{current}' has conflicting 'extends' across fragments: {extends_set}")
                
                if extends_set:
                    parent_ref = list(extends_set)[0]
                    if parent_ref not in scenas_by_name:
                        raise ScenaMergeError(f"SCENA_INHERITANCE_SCENA_UNKNOWN: Scena '{current}' extends missing parent '{parent_ref}'")
                    stack.append(parent_ref)

    def _resolve_scena(
        self,
        name: str,
        scenas_by_name: Dict[str, List[ScenaIR]],
        resolved: Dict[str, ScenaIR],
        parent_chain: List[str] = None
    ) -> ScenaIR:
        if parent_chain is None:
            parent_chain = []
            
        if name in resolved:
            return resolved[name]

        fragments = scenas_by_name[name]
        extends_set = {f.extends for f in fragments if f.extends}

        parent_scena: Optional[ScenaIR] = None
        new_parent_chain = list(parent_chain)
        if extends_set:
            parent_ref = list(extends_set)[0]
            new_parent_chain.append(parent_ref)
            parent_scena = self._resolve_scena(parent_ref, scenas_by_name, resolved, new_parent_chain)

        return self._merge_fragments(name, parent_scena, fragments, new_parent_chain)

    def _merge_fragments(
        self,
        name: str,
        parent: Optional[ScenaIR],
        fragments: List[ScenaIR],
        parent_chain: List[str]
    ) -> ScenaIR:
        # Base from parent
        merged_metadata = dict(parent.metadata.values) if parent and parent.metadata else {}
        merged_providers = dict(parent.providers.values) if parent and parent.providers else {}
        merged_memory = dict(parent.memory.values) if parent and parent.memory else {}
        # WS3-D D5: declared scena outputs merge last-wins like memory slots.
        merged_outputs = dict(parent.outputs) if parent else {}
        merged_safety = dict(parent.safety.values) if parent and parent.safety else {}
        merged_run = parent.run if parent and parent.run else None

        merged_stages: Dict[str, StageIR] = {}
        origins: Dict[str, str] = {}
        override_map: Dict[str, str] = {}
        conflicts: List[Dict[str, Any]] = []
        inheritance_traces: List[Dict[str, Any]] = []
        fragment_order = [f"fragment:{i}" for i in range(len(fragments))]

        if parent:
            for k in merged_metadata:
                origins[f"metadata.{k}"] = f"extends:{parent.name}@{parent.version}"
            for k in merged_providers:
                origins[f"providers.{k}"] = f"extends:{parent.name}@{parent.version}"
            for k in merged_memory:
                origins[f"memory.{k}"] = f"extends:{parent.name}@{parent.version}"
            for k in merged_safety:
                origins[f"safety.{k}"] = f"extends:{parent.name}@{parent.version}"
            for stage_id, stage in parent.stages.items():
                merged_stages[stage.name] = copy.deepcopy(stage)
                merged_stages[stage.name].origin = f"extends:{parent.name}@{parent.version}"
                for transition in merged_stages[stage.name].transitions:
                    transition.origin = f"extends:{parent.name}@{parent.version}"
                origins[f"stages.{stage.name}"] = f"extends:{parent.name}@{parent.version}"

        version = fragments[0].version if fragments else None
        extends = fragments[0].extends if fragments else None
        
        # Determine the latest values for simple properties like `implicit_entry`
        implicit_entry = False
        entry_stage = None
        if parent:
            implicit_entry = parent.implicit_entry
            entry_stage = parent.entry_stage
        
        for idx, fragment in enumerate(fragments):
            frag_id = f"fragment:{idx}"
            if fragment.version:
                version = fragment.version
            if fragment.implicit_entry:
                implicit_entry = True
            if fragment.entry_stage:
                entry_stage = fragment.entry_stage
            
            # Merge Metadata
            if fragment.metadata:
                for k, v in fragment.metadata.values.items():
                    if k in merged_metadata:
                        if type(merged_metadata[k]) != type(v):
                            conflicts.append({
                                "code": "SCENA_INHERITANCE_METADATA_TYPE_MISMATCH",
                                "key": f"metadata.{k}",
                                "origin": frag_id,
                                "parent_origin": origins.get(f"metadata.{k}")
                            })
                        else:
                            override_map[f"metadata.{k}"] = frag_id
                            inheritance_traces.append({
                                "from_path": origins.get(f"metadata.{k}"),
                                "to_path": frag_id,
                                "reason": "override"
                            })
                    merged_metadata[k] = v
                    origins[f"metadata.{k}"] = frag_id

            # Merge Providers
            if fragment.providers:
                for k, v in fragment.providers.values.items():
                    if k in merged_providers:
                        override_map[f"providers.{k}"] = frag_id
                        inheritance_traces.append({
                            "from_path": origins.get(f"providers.{k}"),
                            "to_path": frag_id,
                            "reason": "override"
                        })
                    merged_providers[k] = v
                    origins[f"providers.{k}"] = frag_id

            # Merge Memory & Safety
            if fragment.memory:
                for k, v in fragment.memory.values.items():
                    if k in merged_memory:
                        override_map[f"memory.{k}"] = frag_id
                    merged_memory[k] = v
                    origins[f"memory.{k}"] = frag_id
            if fragment.outputs:
                for k, v in fragment.outputs.items():
                    if k in merged_outputs:
                        override_map[f"outputs.{k}"] = frag_id
                    merged_outputs[k] = v
                    origins[f"outputs.{k}"] = frag_id
            if fragment.safety:
                for k, v in fragment.safety.values.items():
                    if k in merged_safety:
                        override_map[f"safety.{k}"] = frag_id
                    merged_safety[k] = v
                    origins[f"safety.{k}"] = frag_id

            # Merge Run Block
            if fragment.run and fragment.run.name:
                merged_run = fragment.run

            # Merge Stages — duplicate stage names across fragments resolve
            # last-wins (H.3.1): the winning fragment's StageIR wholesale
            # replaces the earlier one (fresh deep copy, never aliased to
            # either input); the override is traced below via override_map /
            # inheritance_traces and origins point at the winning fragment.
            for stage_id, stage in fragment.stages.items():
                if stage.name in merged_stages:
                    override_map[f"stages.{stage.name}"] = frag_id
                    inheritance_traces.append({
                        "from_path": origins.get(f"stages.{stage.name}"),
                        "to_path": frag_id,
                        "reason": "override"
                    })
                origins[f"stages.{stage.name}"] = frag_id
                merged_stages[stage.name] = copy.deepcopy(stage)
                merged_stages[stage.name].origin = frag_id
                for transition in merged_stages[stage.name].transitions:
                    transition.origin = frag_id

        # Build new ScenaIR.  The shallow copy carries over last-fragment
        # fields wholesale; every block this merger produces is replaced with
        # a fresh object below, so no input fragment is ever aliased or
        # mutated (WU-8 I-1 / X4 remediation).
        merged_scena = copy.copy(fragments[-1])
        merged_scena.version = version
        merged_scena.extends = extends
        merged_scena.origins = origins
        
        # We must reconstruct the stages dict to be keyed by stage.id as expected by downstream!
        final_stages = {s.id: s for s in merged_stages.values()}
        merged_scena.stages = final_stages
        
        # H.3.3 Attach merge reporting
        merged_scena.merge_report = {
            "parent_chain": parent_chain,
            "fragment_order": fragment_order,
            "override_map": override_map
        }
        merged_scena.conflicts = conflicts
        merged_scena.inheritance_traces = inheritance_traces

        # WU-8 I-1 / X4: blocks are fresh objects built from the merged dicts
        # and assigned unconditionally — merged values survive even when the
        # last fragment carries no block, and input fragments are never
        # mutated through shared block objects.
        merged_scena.metadata = MetadataIR(values=dict(merged_metadata))
        merged_scena.providers = ProviderConfigIR(values=dict(merged_providers))
        merged_scena.memory = MemoryConfigIR(values=dict(merged_memory))
        merged_scena.safety = SafetyConfigIR(values=dict(merged_safety))
        merged_scena.outputs = dict(merged_outputs)
        if merged_run:
            merged_scena.run = merged_run

        merged_scena.implicit_entry = implicit_entry
        merged_scena.entry_stage = entry_stage
        
        return merged_scena
