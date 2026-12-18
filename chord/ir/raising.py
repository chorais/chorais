"""
Raising module: Convert IR back to Chord source.

This module implements the inverse of lowering (IRBuilder):
- IR → Chord reconstruction with semantic equivalence
- Uses metadata flags to decide implicit vs explicit form
- Follows G.2.4 (goto-elision), G.2.5 (implicit transitions), and G.2-C rules
- Produces valid Chord that round-trips faithfully

G.2.4 (Goto Elision):
  - Omit explicit gotos if implicit_next=True (goto to next stage elided)
  
G.2.5 (Implicit Entry):
  - Omit entry_stage if implicit_entry=True (first stage is default)

G.2-C (Implicit Transitions):
  - Omit implicit_when_true transitions (tautological "when true")
  - Omit implicit_error_fallback transitions (fallback to global handler)
  - Omit implicit_self_loop transitions (self-loops with no side effects)
  - Track block_presence to emit/omit blocks according to metadata

G.2-D Enhancements (Deterministic Reconstruction):
  - Deterministic stage ordering (by source_order)
  - Deterministic transition ordering (preserved from IR)
  - Deterministic block ordering (explicit order in this module)
  - Deterministic value reconstruction (scalars, lists, maps, interpolations)
  - Metadata-driven reconstruction guarantees (all flags respected)
  - Cross-IR consistency via round-trip validation

Guarantees (G.2-D):
  1. Metadata-driven: Never emits implicit transitions, always emits explicit
  2. Deterministic: Same IR produces identical Chord every run
  3. Stable: Values, whitespace, interpolations are stable
  4. Consistent: Reconstruction matches semantic intent exactly
"""

from __future__ import annotations

from chord.ir.types import (
    ChordFileIR,
    PersonaIR,
    ScenaIR,
    StageIR,
    TransitionIR,
    InvocationIR,
    ValueIR,
    StringIR,
    NumberIR,
    BooleanIR,
    NullIR,
    ListIR,
    MapIR,
    ReferenceIR,
    InterpolatedStringIR,
    HeredocIR,
    strip_injected_values,
)


def raise_chord_file(ir: ChordFileIR) -> str:
    """
    Reconstruct complete Chord file from IR.
    
    Processes all declarations in IR and produces valid Chord source.
    
    Args:
        ir: ChordFileIR containing all parsed declarations
        
    Returns:
        Reconstructed Chord source code as string
    """
    lines: list[str] = []

    # Process all personas in order
    for persona_ir in ir.personas.values():
        lines.append(raise_persona_to_chord(persona_ir))
        lines.append("")  # Blank line between declarations

    # Process all scenas in order
    for scena_ir in ir.scenas.values():
        lines.append(raise_scena_to_chord(scena_ir))
        lines.append("")  # Blank line between declarations

    return "\n".join(lines).strip()


def raise_persona_to_chord(persona_ir: PersonaIR) -> str:
    """
    Reconstruct a unified persona declaration from PersonaIR.

    Emits the fully-resolved unified form. `uses` is a compile-time
    composition directive that is resolved during lowering (its referenced
    cognition/config are merged into PersonaIR.cognition/config), so raising
    emits the merged cognition/config directly rather than a `uses` block
    (Addendum 7 §4: no uses reconstruction without provenance).

    Per Addendum 7 §2, extracted identity/governance/compatibility metadata
    is raised back into the config block (config-first extraction home).
    Uses-merge conflicts recorded under overrides["_conflicts"] are NOT
    raised (Addendum 7 §3: reserved metadata namespace never emitted).

    K.5/K.6 provenance enforcement (Addendum 6; K.5-Q3): raising emits
    AUTHORED + safe DERIVED metadata only. INJECTED metadata is stripped
    entry-level from every raiseable surface (defensive today — nothing
    injects at lowering, so output is byte-identical without injected tags).
    """
    # K.5 provenance-stripped raiseable views (persona exit enforcement).
    cognition = strip_injected_values(persona_ir.cognition)
    config = strip_injected_values(persona_ir.config)
    inheritance = strip_injected_values(persona_ir.inheritance)
    visibility = strip_injected_values(persona_ir.visibility)
    imports = strip_injected_values(persona_ir.imports)
    capabilities = strip_injected_values(persona_ir.capabilities)
    identity = strip_injected_values(persona_ir.identity)
    governance = strip_injected_values(persona_ir.governance)
    compatibility = strip_injected_values(persona_ir.compatibility)

    lines = [f"persona > {persona_ir.name}@{persona_ir.version} {{"]

    if cognition:
        lines.append("  cognition {")
        for key in sorted(cognition):
            lines.append(f"    {key}: {_raise_value_to_chord(cognition[key])}")
        lines.append("  }")

    # Config block: plain keys first, then extracted metadata
    # (identity/governance/compatibility — Addendum 7 §1/§2), then profile,
    # then profile refs. Metadata emitted in deterministic sorted order.
    config_lines: list[str] = []
    for key in sorted(config):
        config_lines.append(f"    {key}: {_raise_value_to_chord(config[key])}")
    for key, metadata in (("compatibility", compatibility), ("governance", governance), ("identity", identity)):
        if metadata:
            metadata_value = _raise_value_to_chord(MapIR(entries=dict(metadata)))
            config_lines.append(f"    {key}: {metadata_value}")
    if persona_ir.profile is not None:
        escaped_profile = persona_ir.profile.replace('"', '\\"')
        config_lines.append(f'    profile: "{escaped_profile}"')
    for ref in persona_ir.profile_refs:
        escaped_ref = ref.replace('"', '\\"')
        config_lines.append(f'    use profile "{escaped_ref}"')

    if config_lines:
        lines.append("  config {")
        lines.extend(config_lines)
        lines.append("  }")

    if inheritance:
        lines.append("  inheritance {")
        extends = inheritance.get("extends")
        if isinstance(extends, ListIR):
            for item in extends.items:
                if isinstance(item, StringIR):
                    lines.append(f"    extends {item.value}")
        lines.append("  }")

    if visibility:
        lines.append("  visibility {")
        for key in sorted(visibility):
            lines.append(f"    {key} {_raise_value_to_chord(visibility[key])}")
        lines.append("  }")

    if imports:
        lines.append("  imports {")
        personas = imports.get("persona")
        if isinstance(personas, ListIR):
            for item in personas.items:
                if isinstance(item, StringIR):
                    lines.append(f"    persona {item.value}")
        lines.append("  }")

    # Addendum 7 §3: _conflicts is a reserved metadata namespace; never raised.
    # K.5: INJECTED entries are additionally stripped (persona exit).
    raiseable_overrides = {
        ref: value
        for ref, value in strip_injected_values(persona_ir.overrides).items()
        if ref != "_conflicts"
    }
    if raiseable_overrides:
        lines.append("  overrides {")
        for ref in sorted(raiseable_overrides):
            lines.append(f"    override {ref} {_raise_value_to_chord(raiseable_overrides[ref])}")
        lines.append("  }")

    if capabilities:
        lines.append("  capabilities {")
        requires = capabilities.get("requires")
        if isinstance(requires, ListIR):
            for item in requires.items:
                if isinstance(item, StringIR):
                    lines.append(f'    requires "{item.value}"')
        lines.append("  }")

    lines.append("}")
    return "\n".join(lines)


def raise_scena_to_chord(scena_ir: ScenaIR) -> str:
    """
    Reconstruct single scena from IR with metadata-driven decisions.
    
    Key decisions (from G.2.4-G.2-D):
    - Entry stage: omit if implicit_entry=True (first stage is default)
    - Stage transitions: omit explicit gotos if implicit_next=True
    - Implicit transitions: omit when, error_fallback, self_loop when flags set
    - Block ordering: deterministic (resources, providers, memory, ...)
    - Stage ordering: deterministic (by source_order)
    - Invocations: always preserve exactly as-is
    - Values: stable reconstruction (scalars, lists, maps, interpolations)
    
    Deterministic Guarantees (G.2-D):
    1. Blocks always appear in same order
    2. Stages always in source_order
    3. Transitions always in same order
    4. Invocations always in same order
    5. Values always reconstruct identically
    
    Args:
        scena_ir: ScenaIR to reconstruct
        
    Returns:
        Reconstructed scena declaration as string
        
    Note:
        Round-trip: Chord → Parse → Build IR → Raise → Parse → Build IR
        Produces identical IR at every step (verified by test suite)
    """
    lines: list[str] = []
    
    # Header
    if getattr(scena_ir, "extends", None):
        lines.append(f"scena > {scena_ir.name}@{scena_ir.version} extends {scena_ir.extends} {{")
    else:
        lines.append(f"scena > {scena_ir.name}@{scena_ir.version} {{")
    
    # Entry stage (only if explicit, not inferred)
    if not scena_ir.implicit_entry and scena_ir.entry_stage:
        lines.append(f'  entry_stage: "{scena_ir.entry_stage}"')
    
    # Resources block
    if scena_ir.resources.categories:
        lines.extend(_raise_resources_block(scena_ir.resources))
    
    # Providers block
    if scena_ir.providers.values:
        lines.extend(_raise_providers_block(scena_ir.providers))
    
    # Memory block
    if scena_ir.memory.values:
        lines.extend(_raise_memory_block(scena_ir.memory))
    
    # Safety block
    if scena_ir.safety.values:
        lines.extend(_raise_safety_block(scena_ir.safety))
    
    # Ingress block
    if scena_ir.ingress.entries:
        lines.extend(_raise_ingress_block(scena_ir.ingress))
    
    # Allow block
    if scena_ir.allow.patterns:
        lines.extend(_raise_allow_block(scena_ir.allow))
    
    # Deny block
    if scena_ir.deny.patterns:
        lines.extend(_raise_deny_block(scena_ir.deny))
    
    # Registry block
    if scena_ir.registry.entries:
        lines.extend(_raise_registry_block(scena_ir.registry))
    
    # Run block
    if scena_ir.run.name:
        lines.append(f'  run {{ chorus: {scena_ir.run.name}@{scena_ir.run.version} }}')
    
    # Stages (in source order). G.2.6 round-trip (Batch L, ruling L-Q1):
    # stages inherited via `extends` are marked by ScenaMerger with origin
    # "extends:<parent>"; they are re-derived by the merger on re-parse, so
    # re-declaring them inside the child would assign fresh own-source
    # source_order that cannot reproduce the merged IR (stage ids embed
    # source_order). Emit only child-declared stages.
    own_stages = [
        stage_ir
        for stage_ir in sorted(scena_ir.stages.values(), key=lambda s: s.source_order)
        if not str(getattr(stage_ir, "origin", None) or "").startswith("extends:")
    ]
    for stage_ir in own_stages:
        lines.extend(_raise_stage_to_chord(stage_ir))
    
    # Outputs block (WS3-D D5 declared composition outputs). Emitted after
    # stages, matching the authoring convention. Only presence + content matter
    # for IR equality: block_presence marks "outputs" explicit iff non-empty,
    # so raising a non-empty outputs map restores the explicit presence marker
    # on re-parse (omitting it demoted explicit -> implicit and failed the
    # G.2.6 round-trip). An explicit-but-empty `outputs {}` block maps to the
    # same "implicit" presence in both parse directions, so nothing is lost.
    if scena_ir.outputs:
        lines.extend(_raise_outputs_block(scena_ir.outputs))
    
    # Uses block
    if scena_ir.uses:
        lines.extend(_raise_uses_block(scena_ir.uses))
    
    # Metadata block
    if scena_ir.metadata.values:
        lines.extend(_raise_metadata_block(scena_ir.metadata))
    
    # Identity block
    if scena_ir.identity:
        lines.extend(_raise_identity_block(scena_ir.identity))
    
    # Governance block
    if scena_ir.governance:
        lines.extend(_raise_governance_block(scena_ir.governance))
    
    # Compatibility block
    if scena_ir.compatibility:
        lines.extend(_raise_compatibility_block(scena_ir.compatibility))
    
    # Closing brace
    lines.append("}")
    
    return "\n".join(lines)


def _format_duration_ms(timeout_ms: int) -> str:
    """Render a millisecond duration as canonical Chord duration syntax.

    Chooses the largest unit among h/m/s/ms that divides the value evenly, so
    every parsed timeout round-trips losslessly (e.g. 120000 -> "2m",
    90000 -> "90s", 1500 -> "1500ms"). Since "ms" always divides, every
    non-negative timeout is representable.
    """
    if timeout_ms <= 0:
        raise ValueError(f"timeout_ms must be positive, got {timeout_ms}")
    for unit_ms, suffix in ((3600000, "h"), (60000, "m"), (1000, "s"), (1, "ms")):
        if timeout_ms % unit_ms == 0:
            return f"{timeout_ms // unit_ms}{suffix}"
    raise AssertionError("unreachable: ms unit always divides")


def _raise_outputs_block(outputs: dict[str, ValueIR]) -> list[str]:
    """Reconstruct scena declared-outputs block (deterministic sorted keys)."""
    lines = ["  outputs {"]
    for key in sorted(outputs):
        val_str = _raise_value_to_chord(outputs[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_deferred_as_blocks(invocations: list[InvocationIR]) -> list[str]:
    """Re-emit deferred ``as <kind> { ... }`` wrapper blocks (WS5-B Level-S).

    Block-level typing anchors (``as persona { ... }``) flatten into
    ``stage_ir.invocations`` at build time, so the block boundary provenance is
    not carried on the IR. The AST visitor assigns each as-block row a
    per-block 0-based ``source_order`` (visitScenaAsBlock), so a reset to 0
    marks the start of a new authored block and wrappers can be reconstructed
    deterministically.

    Re-emitting wrappers (rather than bare rows) is required for parallel
    stages: bare body rows re-parse through the ``> parallel`` fallback into
    ``parallel_actions``, while as-block rows must route back through
    ``as_blocks`` into ``invocations``. Row content is emitted with explicit
    kind prefixes, so the reconstructed wrapper kind never affects row kind
    resolution.
    """
    lines: list[str] = []
    open_kind: str | None = None
    for invocation in invocations:
        if open_kind is None or invocation.source_order == 0:
            if open_kind is not None:
                lines.append("    }")
            lines.append(f"    as {invocation.kind} {{")
            open_kind = invocation.kind
        inv_line = _raise_invocation_to_chord(invocation)
        lines.append(f"      {inv_line}")
    if open_kind is not None:
        lines.append("    }")
    return lines


def _raise_stage_to_chord(stage_ir: StageIR) -> list[str]:
    """
    Reconstruct single stage from IR.
    
    G.2.4: Omit explicit gotos if implicit_next=True
    G.2.5: Omit entry_stage if inferred
    G.2-C: Omit implicit transitions (when_true, error_fallback, self_loop)
    G.3: Reconstruct parallel, wait, aggregate qualifiers with > syntax
    
    Args:
        stage_ir: StageIR to reconstruct
        
    Returns:
        Lines of Chord code for this stage
    """
    lines: list[str] = []
    
    # G.3: Reconstruct stage header with qualifiers
    stage_header = f"  stage {stage_ir.name}"
    # J.3 (4A/4B): preserve explicit stage-level typing anchor. "custom" is the
    # default (no anchor) and is not emitted.
    if stage_ir.stage_type and stage_ir.stage_type != "custom":
        stage_header += f" : {stage_ir.stage_type}"
    
    if stage_ir.parallel_mode:
        # G.5: Add timeout clause if present; J.3: add strategy qualifier if present.
        qualifier_parts = ["> parallel"]
        if stage_ir.timeout_ms is not None and stage_ir.timeout_mode is not None:
            # G.5/ADR-0089: canonical duration syntax (largest exact unit),
            # so raised text always re-parses and round-trips.
            qualifier_parts.append(
                f"timeout {_format_duration_ms(stage_ir.timeout_ms)} {stage_ir.timeout_mode}"
            )
        if stage_ir.parallel_strategy:
            qualifier_parts.append(f"strategy {stage_ir.parallel_strategy}")
        qualifier_str = " ".join(qualifier_parts)
        
        if stage_ir.parallel_actions:
            # > parallel [timeout Ns MODE] [strategy NAME] { invocations }
            lines.append(f"{stage_header} {qualifier_str} {{")
            for invocation in stage_ir.parallel_actions:
                inv_line = _raise_invocation_to_chord(invocation)
                lines.append(f"    {inv_line}")
        else:
            # > parallel [timeout Ns MODE] [strategy NAME] (no block)
            lines.append(f"{stage_header} {qualifier_str} {{")
    elif stage_ir.wait_for:
        # > wait A, B, C [timeout <dur> <mode>]
        # RC-WS4-6: preserve Level-S timeout authoring on round-trip.
        wait_list = ", ".join(stage_ir.wait_for)
        qualifier_str = f"> wait {wait_list}"
        if stage_ir.timeout_ms is not None and stage_ir.timeout_mode is not None:
            qualifier_str += (
                f" timeout {_format_duration_ms(stage_ir.timeout_ms)} {stage_ir.timeout_mode}"
            )
        lines.append(f"{stage_header} {qualifier_str} {{")
    elif stage_ir.aggregate_mode:
        # > aggregate [timeout <dur> <mode>]
        # RC-WS4-6: preserve Level-S timeout authoring on round-trip.
        qualifier_str = "> aggregate"
        if stage_ir.timeout_ms is not None and stage_ir.timeout_mode is not None:
            qualifier_str += (
                f" timeout {_format_duration_ms(stage_ir.timeout_ms)} {stage_ir.timeout_mode}"
            )
        lines.append(f"{stage_header} {qualifier_str} {{")
    elif stage_ir.barrier_stages:
        # J.3: > barrier <stage>
        barrier_list = ", ".join(stage_ir.barrier_stages)
        lines.append(f"{stage_header} > barrier {barrier_list} {{")
    elif stage_ir.deterministic:
        # J.3: > deterministic
        lines.append(f"{stage_header} > deterministic {{")
    else:
        # No qualifiers: stage StageName { ... }
        lines.append(f"{stage_header} {{")
    
    # Regular invocations (always included; empty if only parallel_actions exist)
    # Skip if parallel_mode=True (invocations are in parallel_actions block above)
    if not stage_ir.parallel_mode:
        for invocation in stage_ir.invocations:
            inv_line = _raise_invocation_to_chord(invocation)
            lines.append(f"    {inv_line}")
    elif stage_ir.invocations:
        # WS5-B Level-S: deferred `as <kind> { ... }` participant rows flatten
        # into stage_ir.invocations (not parallel_actions). Re-emit them as
        # wrappers so re-parse routes them back through as_blocks into
        # invocations; bare rows would be re-routed into parallel_actions by
        # the `> parallel` body-invocation fallback.
        lines.extend(_raise_deferred_as_blocks(stage_ir.invocations))
    
    # Transitions (omit if implicit flags are set)
    if not stage_ir.implicit_next:
        for transition in stage_ir.transitions:
            # G.2-C: Skip transitions marked as implicit
            should_omit = False
            
            if stage_ir.implicit_when_true and transition.kind == "when":
                # Omit "when true" transitions
                if transition.predicate and transition.predicate.strip().lower() == "true":
                    should_omit = True
            
            if stage_ir.implicit_error_fallback and transition.kind == "on_error":
                # Omit on_error if falling back to implicit global handler
                should_omit = True
            
            if stage_ir.implicit_self_loop and transition.kind == "goto":
                # Omit self-loop transitions
                if transition.target_stage == stage_ir.name:
                    should_omit = True
            
            if not should_omit:
                trans_line = _raise_transition_to_chord(transition)
                lines.append(f"    {trans_line}")
    
    # G.4: Reconstruct with-blocks (aggregate stages only)
    for with_block in stage_ir.with_blocks:
        with_target = "all" if with_block.target == "_all" else with_block.target
        lines.append(f"    with {with_target} {{")
        for invocation in with_block.invocations:
            inv_line = _raise_invocation_to_chord(invocation)
            lines.append(f"      {inv_line}")
        lines.append("    }")
    
    # Closing brace
    lines.append("  }")
    
    return lines


def _raise_invocation_to_chord(invocation: InvocationIR) -> str:
    """
    Reconstruct invocation statement.
    
    Format: kind target(args)
    
    Args:
        invocation: InvocationIR to reconstruct
        
    Returns:
        Chord invocation statement
    """
    args_str = ""
    if invocation.arguments:
        arg_parts = []
        for key, value in invocation.arguments.items():
            val_str = _raise_value_to_chord(value)
            arg_parts.append(f"{key}: {val_str}")
        args_str = f"({', '.join(arg_parts)})"

    # J.3 (4A.4): emit the DSL surface name (CapitalCase) when present, never
    # reconstruct it from the provider canonical target.
    name = invocation.dsl_name or invocation.target
    line = f"{invocation.kind} {name}{args_str}"
    # WS6-C: preserve authored stage-member aliases on round-trip; dropping
    # the alias demoted it to None on re-parse and failed IR equivalence.
    if invocation.alias:
        line += f" as {invocation.alias}"
    return line


def _raise_transition_to_chord(transition: TransitionIR) -> str:
    """
    Reconstruct transition statement.
    
    Formats:
    - goto StageName
    - when condition -> StageName
    - on_error StageName
    
    Args:
        transition: TransitionIR to reconstruct
        
    Returns:
        Chord transition statement
    """
    if transition.kind == "goto":
        return f"goto {transition.target_stage}"
    elif transition.kind == "when":
        condition_str = transition.predicate or "true"
        return f"when {condition_str} -> {transition.target_stage}"
    elif transition.kind == "on_error":
        return f"on_error {transition.target_stage}"
    else:
        return f"# unknown transition kind: {transition.kind}"


def _raise_value_to_chord(value: ValueIR) -> str:
    """
    Reconstruct value expression.
    
    Handles scalars, collections, references, interpolations.
    
    Args:
        value: ValueIR to reconstruct
        
    Returns:
        Chord value expression as string
    """
    if isinstance(value, StringIR):
        # Escape quotes in string content
        escaped = value.value.replace('"', '\\"')
        return f'"{escaped}"'
    
    if isinstance(value, NumberIR):
        return str(value.value)
    
    if isinstance(value, BooleanIR):
        return "true" if value.value else "false"
    
    if isinstance(value, NullIR):
        return "null"
    
    if isinstance(value, ReferenceIR):
        return ".".join(value.path)
    
    if isinstance(value, ListIR):
        items = [_raise_value_to_chord(item) for item in value.items]
        return "[" + ", ".join(items) + "]"
    
    if isinstance(value, MapIR):
        entries = [
            f"{key}: {_raise_value_to_chord(value.entries[key])}"
            for key in sorted(value.entries)
        ]
        return "{" + ", ".join(entries) + "}"
    
    if isinstance(value, InterpolatedStringIR):
        parts = []
        for part in value.parts:
            if isinstance(part, str):
                parts.append(part)
            else:
                # InterpolationIR
                ref_str = ".".join(part.reference.path)
                if part.format:
                    parts.append("${" + ref_str + ":" + part.format + "}")
                else:
                    parts.append("${" + ref_str + "}")
        return '"' + "".join(parts) + '"'
    
    if isinstance(value, HeredocIR):
        terminator = value.terminator or "EOF"
        tag = f":{value.tag}" if value.tag else ""
        return f"<<{tag}{terminator}\n{value.content}\n{terminator}"
    
    return f"# unknown value type: {type(value)}"


def _raise_resources_block(resources) -> list[str]:
    """Reconstruct resources block."""
    lines = ["  resources {"]
    for category_name in sorted(resources.categories):
        category = resources.categories[category_name]
        lines.append(f"    {category_name} {{")
        for entry_name in sorted(category.entries):
            val_str = _raise_value_to_chord(category.entries[entry_name])
            lines.append(f"      {entry_name}: {val_str}")
        lines.append("    }")
    lines.append("  }")
    return lines


def _raise_providers_block(providers) -> list[str]:
    """Reconstruct providers block."""
    lines = ["  providers {"]
    for key in sorted(providers.values):
        val_str = _raise_value_to_chord(providers.values[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_memory_block(memory) -> list[str]:
    """Reconstruct memory block."""
    lines = ["  memory {"]
    for key in sorted(memory.values):
        val_str = _raise_value_to_chord(memory.values[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_safety_block(safety) -> list[str]:
    """Reconstruct safety block."""
    lines = ["  safety {"]
    for key in sorted(safety.values):
        val_str = _raise_value_to_chord(safety.values[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_ingress_block(ingress) -> list[str]:
    """Reconstruct ingress block."""
    lines = ["  ingress {"]
    for entry_name in sorted(ingress.entries):
        entry = ingress.entries[entry_name]
        lines.append(f"    {entry_name} {{")
        for field_name in sorted(entry.fields):
            val_str = _raise_value_to_chord(entry.fields[field_name])
            lines.append(f"      {field_name}: {val_str}")
        lines.append("    }")
    lines.append("  }")
    return lines


def _raise_allow_block(allow) -> list[str]:
    """Reconstruct allow block."""
    lines = ["  allow {"]
    for pattern_kind in sorted(allow.patterns):
        patterns = allow.patterns[pattern_kind]
        if isinstance(patterns, list):
            for pattern in patterns:
                lines.append(f"    {pattern_kind}: \"{pattern.pattern}\"")
        else:
            lines.append(f"    {pattern_kind}: \"{patterns.pattern}\"")
    lines.append("  }")
    return lines


def _raise_deny_block(deny) -> list[str]:
    """Reconstruct deny block."""
    lines = ["  deny {"]
    for pattern_kind in sorted(deny.patterns):
        patterns = deny.patterns[pattern_kind]
        if isinstance(patterns, list):
            for pattern in patterns:
                lines.append(f"    {pattern_kind}: \"{pattern.pattern}\"")
        else:
            lines.append(f"    {pattern_kind}: \"{patterns.pattern}\"")
    lines.append("  }")
    return lines


def _raise_registry_block(registry) -> list[str]:
    """Reconstruct registry block."""
    lines = ["  registry {"]
    for key in sorted(registry.entries):
        val_str = _raise_value_to_chord(registry.entries[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_uses_block(uses) -> list[str]:
    """Reconstruct uses block."""
    lines = ["  uses {"]
    for dep in uses:
        lines.append(f"    {dep.dependency_type} {dep.name}@{dep.version} as {dep.alias}")
    lines.append("  }")
    return lines


def _raise_metadata_block(metadata) -> list[str]:
    """Reconstruct metadata block."""
    lines = ["  metadata {"]
    for key in sorted(metadata.values):
        val_str = _raise_value_to_chord(metadata.values[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_identity_block(identity: dict) -> list[str]:
    """Reconstruct identity block."""
    lines = ["  identity {"]
    for key in sorted(identity):
        val_str = _raise_value_to_chord(identity[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_governance_block(governance: dict) -> list[str]:
    """Reconstruct governance block."""
    lines = ["  governance {"]
    for key in sorted(governance):
        val_str = _raise_value_to_chord(governance[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines


def _raise_compatibility_block(compatibility: dict) -> list[str]:
    """Reconstruct compatibility block."""
    lines = ["  compatibility {"]
    for key in sorted(compatibility):
        val_str = _raise_value_to_chord(compatibility[key])
        lines.append(f"    {key}: {val_str}")
    lines.append("  }")
    return lines
