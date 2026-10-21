"""Unified scena semantic pipeline typing (X.5.0.8)."""

from __future__ import annotations

from typing import Any, NamedTuple, Optional


class ScenaSemanticPipeline(NamedTuple):
    """
    Unified semantic pipeline container representing the full scena lifecycle.

    Attributes:
        ast: Abstract syntax tree from parsing
        validated: Post-validation scena with errors tracked
        expanded: Expanded scena with macros resolved
        canonical: Canonical internal representation (semantic normal form)
        compiled: Final execution plan for runtime consumption

    This type ensures all X.5.x modules operate on a consistent, typed structure
    with deterministic progression through semantic stages.
    """

    ast: Any  # ScenaAST
    validated: Any  # ValidatedScena
    expanded: Any  # ExpandedScena
    canonical: Any  # CanonicalScena
    compiled: Any  # executable plan produced by the authoritative lowering path

    @classmethod
    def from_ast(cls, ast: Any) -> ScenaSemanticPipeline:
        """
        Create a pipeline with only the AST populated.

        Args:
            ast: The abstract syntax tree stage

        Returns:
            New ScenaSemanticPipeline with AST and None for other stages
        """
        return cls(ast=ast, validated=None, expanded=None, canonical=None, compiled=None)

    def with_validated(self, validated: Any) -> ScenaSemanticPipeline:
        """
        Return a new pipeline with the validated scena attached.

        Enforces stage ordering: validated cannot be added before ast exists.

        Args:
            validated: The validated scena stage

        Returns:
            New ScenaSemanticPipeline with validated scena attached

        Raises:
            ValueError: If AST is not yet populated
        """
        if self.ast is None:
            raise ValueError("Cannot add validated stage before AST stage")
        return self._replace(validated=validated)

    def with_expanded(self, expanded: Any) -> ScenaSemanticPipeline:
        """
        Return a new pipeline with the expanded scena attached.

        Enforces stage ordering: expanded cannot be added before validated exists.

        Args:
            expanded: The expanded scena stage

        Returns:
            New ScenaSemanticPipeline with expanded scena attached

        Raises:
            ValueError: If validated is not yet populated
        """
        if self.validated is None:
            raise ValueError("Cannot add expanded stage before validated stage")
        return self._replace(expanded=expanded)

    def with_canonical(self, canonical: Any) -> ScenaSemanticPipeline:
        """
        Return a new pipeline with the canonical scena attached.

        Enforces stage ordering: canonical cannot be added before expanded exists.

        Args:
            canonical: The canonical scena stage

        Returns:
            New ScenaSemanticPipeline with canonical scena attached

        Raises:
            ValueError: If expanded is not yet populated
        """
        if self.expanded is None:
            raise ValueError("Cannot add canonical stage before expanded stage")
        return self._replace(canonical=canonical)

    def with_compiled(self, compiled: Any) -> ScenaSemanticPipeline:
        """
        Return a new pipeline with the compiled scena attached.

        Enforces stage ordering: compiled cannot be added before canonical exists.

        Args:
            compiled: The execution plan stage

        Returns:
            New ScenaSemanticPipeline with compiled scena attached

        Raises:
            ValueError: If canonical is not yet populated
        """
        if self.canonical is None:
            raise ValueError("Cannot add compiled stage before canonical stage")
        return self._replace(compiled=compiled)

    @property
    def has_errors(self) -> bool:
        """
        Check if any stage in the pipeline contains errors.

        Returns:
            True if any stage has errors, False otherwise
        """
        stages = [self.ast, self.validated, self.expanded, self.canonical, self.compiled]
        for stage in stages:
            if stage is None:
                continue
            if hasattr(stage, "errors") and stage.errors:
                return True
            if hasattr(stage, "has_errors") and stage.has_errors:
                return True
        return False

    def stage(self, name: str) -> Any:
        """
        Retrieve a stage from the pipeline by name.

        Args:
            name: Stage name ('ast', 'validated', 'expanded', 'canonical', 'compiled')

        Returns:
            The requested stage, or None if not populated

        Raises:
            KeyError: If stage name is not recognized
        """
        stages = {
            "ast": self.ast,
            "validated": self.validated,
            "expanded": self.expanded,
            "canonical": self.canonical,
            "compiled": self.compiled,
        }
        if name not in stages:
            raise KeyError(f"Unknown stage: {name}")
        return stages[name]

    def to_dict(self) -> dict[str, Any]:
        """
        Convert the pipeline to a dictionary for debugging/serialization.

        Returns:
            Dictionary representation of the pipeline
        """
        return {
            "ast": self.ast.to_dict() if self.ast and hasattr(self.ast, "to_dict") else self.ast,
            "validated": (
                self.validated.to_dict()
                if self.validated and hasattr(self.validated, "to_dict")
                else self.validated
            ),
            "expanded": (
                self.expanded.to_dict()
                if self.expanded and hasattr(self.expanded, "to_dict")
                else self.expanded
            ),
            "canonical": (
                self.canonical.to_dict()
                if self.canonical and hasattr(self.canonical, "to_dict")
                else self.canonical
            ),
            "compiled": (
                self.compiled.to_dict()
                if self.compiled and hasattr(self.compiled, "to_dict")
                else self.compiled
            ),
        }

    def summary(self) -> str:
        """
        Return a developer-friendly pipeline introspection summary.

        Returns:
            String describing which stages are populated and any errors
        """
        lines = ["ScenaSemanticPipeline:"]
        stages_info = [
            ("ast", self.ast),
            ("validated", self.validated),
            ("expanded", self.expanded),
            ("canonical", self.canonical),
            ("compiled", self.compiled),
        ]
        for stage_name, stage in stages_info:
            if stage is None:
                lines.append(f"  {stage_name}: <not populated>")
            else:
                stage_type = type(stage).__name__
                has_errors = False
                if hasattr(stage, "errors") and stage.errors:
                    has_errors = True
                elif hasattr(stage, "has_errors") and stage.has_errors:
                    has_errors = True
                error_status = " [HAS ERRORS]" if has_errors else ""
                lines.append(f"  {stage_name}: {stage_type}{error_status}")
        return "\n".join(lines)


__all__ = ["ScenaSemanticPipeline"]
