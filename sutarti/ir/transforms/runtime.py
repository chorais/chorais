from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from ..errors import IRContractError, IRExecutionError, IRMappingError, IRTransformError, propagate_ir_error
from ..schema import IRSchema
from .canonicalization import IRCanonicalizer
from .diff import IRDiffEngine, IRDiffEnvelope
from .normalization import IRNormalizer
from .optimization import IROptimizer
from .rewrite_rules import IRRewriteRules
from .semantic import IRSemanticTransformer
from .structural import IRStructuralTransformer


@dataclass(frozen=True, slots=True)
class IRTransformReport:
    ir_id: str
    before_hash: str
    after_hash: str
    diff: IRDiffEnvelope
    stage_hashes: dict[str, str]

    def to_dict(self) -> dict[str, Any]:
        return {
            "ir_id": self.ir_id,
            "before_hash": self.before_hash,
            "after_hash": self.after_hash,
            "diff": self.diff.to_dict(),
            "stage_hashes": dict(self.stage_hashes),
        }


@dataclass(slots=True)
class IRTransformRuntime:
    telemetry: Any | None = None
    normalizer: IRNormalizer = field(default_factory=IRNormalizer)
    canonicalizer: IRCanonicalizer = field(default_factory=IRCanonicalizer)
    rewrite_rules: IRRewriteRules = field(default_factory=IRRewriteRules)
    optimizer: IROptimizer = field(default_factory=IROptimizer)
    structural: IRStructuralTransformer = field(default_factory=IRStructuralTransformer)
    semantic: IRSemanticTransformer = field(default_factory=IRSemanticTransformer)
    diff_engine: IRDiffEngine = field(default_factory=IRDiffEngine)

    def __post_init__(self) -> None:
        self.set_telemetry(self.telemetry)

    def set_telemetry(self, telemetry: Any | None) -> None:
        self.telemetry = telemetry
        for component in [
            self.normalizer,
            self.canonicalizer,
            self.rewrite_rules,
            self.optimizer,
            self.structural,
            self.semantic,
            self.diff_engine,
        ]:
            component.telemetry = telemetry

    def apply_to_definition(self, definition: dict[str, Any]) -> tuple[IRSchema, IRTransformReport]:
        try:
            before_contract: IRSchema | None = None
            normalized = self.normalizer.normalize_definition(definition)
            canonical = self.canonicalizer.canonicalize_definition(normalized)
            rewritten = self.rewrite_rules.rewrite(canonical)
            structured = self.structural.transform(rewritten)
            semantic = self.semantic.transform(structured)
            optimized = self.optimizer.optimize(semantic)
            try:
                before_projection = self.canonicalizer.canonicalize_definition(rewritten)
                before_contract = IRSchema.from_definition({k: before_projection[k] for k in before_projection.keys() if k != "ir_hash"})
            except IRContractError:
                before_contract = None
            final_canonical = self.canonicalizer.canonicalize_definition(optimized)
            final_contract = IRSchema.from_definition({k: final_canonical[k] for k in final_canonical.keys() if k != "ir_hash"})
            if before_contract is None:
                before_contract = final_contract.recompute_hash()
            diff = self.diff_engine.diff_contracts(before_contract, final_contract)
            report = IRTransformReport(
                ir_id=final_contract.ir_id,
                before_hash=before_contract.ir_hash,
                after_hash=final_contract.ir_hash,
                diff=diff,
                stage_hashes={
                    "canonical": canonical["ir_hash"],
                    "rewrite": self.canonicalizer.canonicalize_definition(rewritten)["ir_hash"],
                    "optimize": self.canonicalizer.canonicalize_definition(optimized)["ir_hash"],
                    "structural": self.canonicalizer.canonicalize_definition(structured)["ir_hash"],
                    "semantic": self.canonicalizer.canonicalize_definition(semantic)["ir_hash"],
                },
            )
            return final_contract, report
        except (IRContractError, IRMappingError, IRTransformError):
            raise
        except Exception as exc:
            wrapped = propagate_ir_error(exc, ir_id=str(definition.get("ir_id", "")))
            if self.telemetry is not None:
                self.telemetry.emit_ir_event(
                    level="ERROR",
                    message="ir transform failed",
                    operation="ir_transform_error",
                    logical_time=0,
                    metadata={
                        "ir_id": str(definition.get("ir_id", "")),
                        "error": str(exc),
                        "visibility": {"mode": "public", "exported": True},
                    },
                )
            raise IRExecutionError(
                code=wrapped.envelope.code,
                message=wrapped.envelope.message,
                details=dict(wrapped.envelope.details),
            ) from exc

    def apply_to_contract(self, contract: IRSchema) -> tuple[IRSchema, IRTransformReport]:
        return self.apply_to_definition(contract.canonical_projection(include_hash=False))


__all__ = ["IRTransformRuntime", "IRTransformReport"]
