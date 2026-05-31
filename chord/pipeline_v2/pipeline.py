from __future__ import annotations

from chord.ir.types import ScenaIR
from chord.pipeline_v2.handoff import build_evaluator_runtime_envelope, build_scena_evaluator_envelope
from chord.pipeline_v2.lowering import lower_scena_ast_to_ir_v2, lower_scena_ir_to_ir_v2
from chord.pipeline_v2.projection import project_ir_v2_to_effective_ir_v2
from chord.pipeline_v2.semantic_projection import project_effective_ir_v2_to_semantic_scena
from chord.pipeline_v2.types import CompilerPipelineV2Result


def compile_scena_ir_v2(scena_ir: ScenaIR) -> CompilerPipelineV2Result:
    ir_v2 = lower_scena_ir_to_ir_v2(scena_ir)
    effective_ir_v2 = project_ir_v2_to_effective_ir_v2(ir_v2)
    semantic_scena_v2 = project_effective_ir_v2_to_semantic_scena(effective_ir_v2)
    scena_evaluator_envelope = build_scena_evaluator_envelope(effective_ir_v2, semantic_scena_v2)
    evaluator_runtime_envelope = build_evaluator_runtime_envelope(
        effective_ir_v2,
        semantic_scena_v2,
        scena_evaluator_envelope,
    )
    return CompilerPipelineV2Result(
        ir_v2=ir_v2,
        effective_ir_v2=effective_ir_v2,
        semantic_scena_v2=semantic_scena_v2,
        scena_evaluator_envelope=scena_evaluator_envelope,
        evaluator_runtime_envelope=evaluator_runtime_envelope,
    )


def compile_scena_ast_v2(ast_scena: dict[str, object]) -> CompilerPipelineV2Result:
    ir_v2 = lower_scena_ast_to_ir_v2(ast_scena)
    effective_ir_v2 = project_ir_v2_to_effective_ir_v2(ir_v2)
    semantic_scena_v2 = project_effective_ir_v2_to_semantic_scena(effective_ir_v2)
    scena_evaluator_envelope = build_scena_evaluator_envelope(effective_ir_v2, semantic_scena_v2)
    evaluator_runtime_envelope = build_evaluator_runtime_envelope(
        effective_ir_v2,
        semantic_scena_v2,
        scena_evaluator_envelope,
    )
    return CompilerPipelineV2Result(
        ir_v2=ir_v2,
        effective_ir_v2=effective_ir_v2,
        semantic_scena_v2=semantic_scena_v2,
        scena_evaluator_envelope=scena_evaluator_envelope,
        evaluator_runtime_envelope=evaluator_runtime_envelope,
    )
