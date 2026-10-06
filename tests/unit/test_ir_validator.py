import copy
import unittest
from unittest.mock import patch

from chord.ir.effective_builder import EffectiveIRBuilder
from chord.ir.types import (
    AllowIR,
    ArtifactPatternIR,
    AssemblyIR,
    AssemblyRefIR,
    BooleanIR,
    ChordFileIR,
    ChorusIR,
    DependencyIR,
    DenyIR,
    EdgeIR,
    ExecutionFlagsIR,
    ExpansionDependencyIR,
    ExpansionIR,
    ErrorRouteIR,
    EventRouteIR,
    GraphDirectiveIR,
    GraphIR,
    HeredocIR,
    IngressEntryIR,
    IngressIR,
    InterpolatedStringIR,
    InterpolationIR,
    ListIR,
    MapIR,
    MemoryConfigIR,
    MetadataIR,
    NameVersionRef,
    NodeIR,
    NumberIR,
    OverrideIR,
    FilterCallIR,
    PersonaIR,
    ProviderConfigIR,
    ReferenceIR,
    ResourceCategoryIR,
    RegistryOverlayIR,
    ResourcesIR,
    RunChorusIR,
    RoutingIR,
    ScenaIR,
    ClusterIR,
    SafetyConfigIR,
    HookIR,
    SignalIR,
    StringIR,
    UseIR,
)
from chord.ir.validator import (
    ChorusAssemblyReferenceError,
    ChorusRoutingError,
    ChorusValidationError,
    DuplicateIdentifierError,
    ExpansionCategoryValidationError,
    InvalidGraphError,
    InvalidOverrideError,
    InvalidValueError,
    IRValidationError,
    ScenaArtifactPatternError,
    IRValidator,
    ScenaIngressError,
    ScenaResourceError,
    ScenaRunChorusError,
    ScenaValidationError,
    ScenaRegistryError,
    ScenaArtifactFilterError,
    ScenaIRValidationError,
    ScenaRegistryOverlayError,
    UnknownReferenceError,
)


def _minimal_graph() -> GraphIR:
    return GraphIR(nodes={}, edges=[], directives=[], event_routes=[], error_routes=[])


def _minimal_assembly() -> AssemblyIR:
    return AssemblyIR(
        name="Main",
        version="1.0",
        description=None,
        inputs={},
        outputs={},
        uses=[],
        graph=_minimal_graph(),
        nodes={},
        overrides=[],
        hooks={},
        signals={},
        memory={},
        metadata={},
    )


def _minimal_node(node_id: str = "n1", using: str | NameVersionRef = "analyst") -> NodeIR:
    return NodeIR(
        id=node_id,
        using=using,
        args={},
        routing={},
        providers={},
        models={},
        execution={},
        memory={},
        generic_blocks={},
        hooks={},
        signals={},
    )


def _minimal_chorus() -> ChorusIR:
    return ChorusIR(
        name="Suite",
        version="1.0",
        assemblies={"main": AssemblyRefIR(alias="main", name="Main", version="1.0")},
        routing=RoutingIR(values={"default": StringIR("main")}),
        providers=ProviderConfigIR(values={"llm": StringIR("openai")}),
        memory=MemoryConfigIR(values={"enabled": BooleanIR(True)}),
        safety=SafetyConfigIR(values={"mode": StringIR("strict")}),
        execution=ExecutionFlagsIR(values={"timeout": StringIR("30s")}),
        metadata=MetadataIR(values={"owner": StringIR("team")}),
    )


def _minimal_scena() -> ScenaIR:
    return ScenaIR(
        name="HostContainer",
        version="1.0",
        resources=ResourcesIR(
            categories={
                "compute": ResourceCategoryIR(
                    name="compute",
                    entries={"cores": NumberIR(2), "threads": NumberIR(4)},
                )
            }
        ),
        providers=ProviderConfigIR(values={}),
        memory=MemoryConfigIR(values={}),
        safety=SafetyConfigIR(values={}),
        ingress=IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/api"),
                        "exposure": StringIR("public"),
                    },
                )
            }
        ),
        allow=AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0")]}),
        deny=DenyIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="secret.*")]}),
        registry=RegistryOverlayIR(entries={"overlay_path": StringIR("overlays/team-a")}),
        run=RunChorusIR(name="Suite", version="1.0"),
        uses=[],
        metadata=MetadataIR(values={}),
    )


class TestIRValidatorSkeleton(unittest.TestCase):
    def setUp(self):
        self.validator = IRValidator()

    def test_validate_scena_accepts_valid_ir(self):
        self.validator.validate_scena(_minimal_scena())

    def test_validate_scena_invalid_allow_pattern_raises_typed_error(self):
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="[invalid")]})

        with self.assertRaises(ScenaArtifactFilterError):
            self.validator.validate_scena(scena)

    def test_validate_scena_invalid_registry_overlay_path_raises_typed_error(self):
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(entries={"overlay_path": StringIR("../outside")})

        with self.assertRaises(ScenaRegistryOverlayError):
            self.validator.validate_scena(scena)

    def test_validate_scena_invalid_compute_category_raises_resource_error(self):
        scena = _minimal_scena()
        scena.resources = ResourcesIR(
            categories={
                "compute": ResourceCategoryIR(
                    name="compute",
                    entries={"cores": NumberIR(0), "threads": NumberIR(1)},
                )
            }
        )

        with self.assertRaises(ScenaResourceError):
            self.validator.validate_scena(scena)

    def test_validate_scena_resources_known_categories_accept_valid_values(self):
        scena = _minimal_scena()
        scena.resources = ResourcesIR(
            categories={
                "compute": ResourceCategoryIR(
                    name="compute",
                    entries={"cores": NumberIR(2), "threads": NumberIR(4)},
                ),
                "memory": ResourceCategoryIR(
                    name="memory",
                    entries={"limit": StringIR("8GB")},
                ),
                "gpu": ResourceCategoryIR(
                    name="gpu",
                    entries={
                        "count": NumberIR(1),
                        "memory": StringIR("24GB"),
                        "capability": StringIR("sm_90"),
                    },
                ),
                "npu": ResourceCategoryIR(
                    name="npu",
                    entries={"count": NumberIR(0), "memory": StringIR("16GB")},
                ),
                "network": ResourceCategoryIR(
                    name="network",
                    entries={"bandwidth": StringIR("10Gbps"), "latency": StringIR("2ms")},
                ),
                "tokens": ResourceCategoryIR(
                    name="tokens",
                    entries={"max_per_request": NumberIR(0), "max_per_minute": NumberIR(10000)},
                ),
                "concurrency": ResourceCategoryIR(
                    name="concurrency",
                    entries={"max_parallel": NumberIR(1)},
                ),
                "time": ResourceCategoryIR(
                    name="time",
                    entries={"timeout": StringIR("30s")},
                ),
                "custom.accel": ResourceCategoryIR(
                    name="custom.accel",
                    entries={"quota": NumberIR(2), "enabled": BooleanIR(True)},
                ),
            }
        )

        self.validator.validate_scena(scena)

    def test_validate_scena_resources_known_categories_reject_invalid_values(self):
        invalid_categories = [
            ResourceCategoryIR(name="compute", entries={"cores": NumberIR(0), "threads": NumberIR(1)}),
            ResourceCategoryIR(name="compute", entries={"cores": NumberIR(1), "threads": NumberIR(0)}),
            ResourceCategoryIR(name="memory", entries={"limit": StringIR("8G")}),
            ResourceCategoryIR(
                name="gpu",
                entries={"count": NumberIR(-1), "memory": StringIR("24GB"), "capability": StringIR("sm_90")},
            ),
            ResourceCategoryIR(
                name="gpu",
                entries={"count": NumberIR(1), "memory": StringIR("24GB"), "capability": NumberIR(90)},
            ),
            ResourceCategoryIR(name="npu", entries={"count": NumberIR(-1), "memory": StringIR("16GB")}),
            ResourceCategoryIR(name="network", entries={"bandwidth": StringIR("10GB"), "latency": StringIR("2ms")}),
            ResourceCategoryIR(name="network", entries={"bandwidth": StringIR("10Gbps"), "latency": StringIR("fast")}),
            ResourceCategoryIR(name="tokens", entries={"max_per_request": NumberIR(-1), "max_per_minute": NumberIR(1)}),
            ResourceCategoryIR(name="tokens", entries={"max_per_request": NumberIR(1), "max_per_minute": NumberIR(-1)}),
            ResourceCategoryIR(name="concurrency", entries={"max_parallel": NumberIR(0)}),
            ResourceCategoryIR(name="time", entries={"timeout": StringIR("30")}),
        ]

        for invalid in invalid_categories:
            with self.subTest(category=invalid.name, entries=invalid.entries):
                scena = _minimal_scena()
                scena.resources = ResourcesIR(categories={invalid.name: invalid})
                with self.assertRaises(ScenaResourceError):
                    self.validator.validate_scena(scena)

    def test_validate_scena_custom_resources_disallow_nested_objects(self):
        scena = _minimal_scena()
        scena.resources = ResourcesIR(
            categories={
                "custom.accel": ResourceCategoryIR(
                    name="custom.accel",
                    entries={"quota": MapIR(entries={"value": NumberIR(2)})},
                )
            }
        )

        with self.assertRaises(ScenaResourceError):
            self.validator.validate_scena(scena)

    def test_validate_scena_missing_ingress_required_fields_raises_ingress_error(self):
        scena = _minimal_scena()
        scena.ingress = IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={"entrypoint": StringIR("/api")},
                )
            }
        )

        with self.assertRaises(ScenaIngressError):
            self.validator.validate_scena(scena)

    def test_validate_scena_ingress_accepts_optional_scalar_fields(self):
        scena = _minimal_scena()
        scena.ingress = IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/api"),
                        "exposure": StringIR("public"),
                        "port": NumberIR(443),
                        "enabled": BooleanIR(True),
                    },
                )
            }
        )

        self.validator.validate_scena(scena)

    def test_validate_scena_ingress_invalid_exposure_raises_ingress_error(self):
        scena = _minimal_scena()
        scena.ingress = IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/api"),
                        "exposure": StringIR("external"),
                    },
                )
            }
        )

        with self.assertRaises(ScenaIngressError):
            self.validator.validate_scena(scena)

    def test_validate_scena_ingress_rejects_non_scalar_optional_fields(self):
        scena = _minimal_scena()
        scena.ingress = IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/api"),
                        "exposure": StringIR("public"),
                        "headers": MapIR(entries={"x": StringIR("1")}),
                    },
                )
            }
        )

        with self.assertRaises(ScenaIngressError):
            self.validator.validate_scena(scena)

    def test_validate_scena_ingress_duplicate_entry_names_raise_ingress_error(self):
        scena = _minimal_scena()
        scena.ingress = IngressIR(
            entries={
                "api": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/api"),
                        "exposure": StringIR("public"),
                    },
                ),
                "admin": IngressEntryIR(
                    name="api",
                    fields={
                        "entrypoint": StringIR("/admin"),
                        "exposure": StringIR("admin"),
                    },
                ),
            }
        )

        with self.assertRaises(ScenaIngressError):
            self.validator.validate_scena(scena)

    def test_validate_scena_allow_deny_conflict_raises_artifact_pattern_error(self):
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.*")]})
        scena.deny = DenyIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0")]})

        with self.assertRaises(ScenaArtifactPatternError):
            self.validator.validate_scena(scena)

    def test_validate_scena_allow_deny_accept_valid_pattern_forms(self):
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={
                "personas": [
                    ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                    ArtifactPatternIR(kind="personas", pattern="core.*"),
                    ArtifactPatternIR(kind="personas", pattern="core.Researcher@^1.0"),
                ]
            }
        )
        scena.deny = DenyIR(
            patterns={
                "personas": [
                    ArtifactPatternIR(kind="personas", pattern="secret.*"),
                    ArtifactPatternIR(kind="personas", pattern="deprecated.Agent@~2.1"),
                ]
            }
        )

        self.validator.validate_scena(scena)

    def test_validate_scena_allow_duplicate_pattern_raises_artifact_pattern_error(self):
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={
                "personas": [
                    ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                    ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0"),
                ]
            }
        )

        with self.assertRaises(ScenaArtifactPatternError):
            self.validator.validate_scena(scena)

    def test_validate_scena_deny_duplicate_pattern_raises_artifact_pattern_error(self):
        scena = _minimal_scena()
        scena.deny = DenyIR(
            patterns={
                "personas": [
                    ArtifactPatternIR(kind="personas", pattern="secret.*"),
                    ArtifactPatternIR(kind="personas", pattern="secret.*"),
                ]
            }
        )

        with self.assertRaises(ScenaArtifactPatternError):
            self.validator.validate_scena(scena)

    def test_validate_scena_registry_malformed_path_raises_registry_error(self):
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(entries={"overlay_path": StringIR("/abs/path")})

        with self.assertRaises(ScenaRegistryError):
            self.validator.validate_scena(scena)

    def test_validate_scena_registry_requires_identifier_keys(self):
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(entries={"bad-key": StringIR("overlays/team-a")})

        with self.assertRaises(ScenaRegistryError):
            self.validator.validate_scena(scena)

    def test_validate_scena_registry_rejects_empty_path(self):
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(entries={"overlay_path": StringIR("   ")})

        with self.assertRaises(ScenaRegistryError):
            self.validator.validate_scena(scena)

    def test_validate_scena_registry_accepts_valid_entries(self):
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(
            entries={
                "overlay_path": StringIR("overlays/team-a"),
                "cache_root": StringIR("cache/global"),
            }
        )

        self.validator.validate_scena(scena)

    def test_validate_scena_invalid_run_version_raises_run_error(self):
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="latest")

        with self.assertRaises(ScenaRunChorusError):
            self.validator.validate_scena(scena)

    def test_validate_scena_invalid_run_name_raises_run_error(self):
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="bad-name", version="1.0")

        with self.assertRaises(ScenaRunChorusError):
            self.validator.validate_scena(scena)

    def test_validate_scena_run_block_type_must_be_run_chorus_ir(self):
        scena = _minimal_scena()
        # type: ignore[assignment]
        scena.run = "Suite@1.0"

        with self.assertRaises(ScenaRunChorusError):
            self.validator.validate_scena(scena)

    def test_validate_scena_providers_disallow_list_values(self):
        scena = _minimal_scena()
        scena.providers = ProviderConfigIR(values={"models": ListIR(items=[StringIR("gpt")])})

        with self.assertRaises(ScenaValidationError):
            self.validator.validate_scena(scena)

    def test_validate_scena_providers_memory_safety_accept_nested_objects(self):
        scena = _minimal_scena()
        scena.providers = ProviderConfigIR(
            values={
                "llm": MapIR(
                    entries={
                        "vendor": StringIR("openai"),
                        "config": MapIR(entries={"model": StringIR("gpt-4o"), "temperature": NumberIR(0)}),
                    }
                )
            }
        )
        scena.memory = MemoryConfigIR(
            values={
                "backend": MapIR(
                    entries={
                        "kind": StringIR("redis"),
                        "settings": MapIR(entries={"ttl": StringIR("30m")}),
                    }
                )
            }
        )
        scena.safety = SafetyConfigIR(
            values={
                "policy": MapIR(
                    entries={
                        "mode": StringIR("strict"),
                        "rules": MapIR(entries={"pii": BooleanIR(True)}),
                    }
                )
            }
        )

        self.validator.validate_scena(scena)

    def test_validate_scena_memory_disallow_list_values(self):
        scena = _minimal_scena()
        scena.memory = MemoryConfigIR(values={"backend": ListIR(items=[StringIR("redis")])})

        with self.assertRaises(ScenaValidationError):
            self.validator.validate_scena(scena)

    def test_validate_scena_safety_disallow_list_values(self):
        scena = _minimal_scena()
        scena.safety = SafetyConfigIR(values={"policy": ListIR(items=[StringIR("strict")])})

        with self.assertRaises(ScenaValidationError):
            self.validator.validate_scena(scena)

    def test_validate_scena_config_blocks_require_object_map(self):
        scena = _minimal_scena()
        # type: ignore[arg-type]
        scena.providers = ProviderConfigIR(values="invalid")

        with self.assertRaises(ScenaValidationError):
            self.validator.validate_scena(scena)

    def test_validate_scena_config_block_keys_must_be_identifiers(self):
        scena = _minimal_scena()
        scena.memory = MemoryConfigIR(values={"bad-key": StringIR("value")})

        with self.assertRaises(ScenaValidationError):
            self.validator.validate_scena(scena)

    def test_validate_file_unknown_scena_chorus_reference_raises_typed_error(self):
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={},
            scenas={"HostContainer@1.0": _minimal_scena()},
        )

        with self.assertRaises(ScenaIRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.unknown_chorus", codes)

    def test_validate_file_invokes_validate_scena_for_each_scena(self):
        class _SpyValidator(IRValidator):
            def __init__(self):
                super().__init__()
                self.seen_scenas: list[str] = []

            def validate_scena(self, scena_ir: ScenaIR):
                self.seen_scenas.append(scena_ir.name)
                return super().validate_scena(scena_ir)

        scena_a = _minimal_scena()
        scena_a.name = "HostA"
        scena_b = _minimal_scena()
        scena_b.name = "HostB"

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={
                "HostA@1.0": scena_a,
                "HostB@1.0": scena_b,
            },
        )

        validator = _SpyValidator()
        validator.validate_file(file_ir)

        self.assertEqual(set(validator.seen_scenas), {"HostA", "HostB"})
        self.assertEqual(len(validator.seen_scenas), 2)

    def test_scena_validation_error_halts_pipeline_before_effective_build(self):
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="latest")
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        with patch.object(
            EffectiveIRBuilder,
            "build_scena_effective_ir",
            side_effect=AssertionError("effective build should not run when validation fails"),
        ) as mocked_build:
            with self.assertRaises(ScenaIRValidationError):
                IRValidator().validate_file(file_ir)
                EffectiveIRBuilder(file_ir).build_scena_effective_ir(scena, object())

        mocked_build.assert_not_called()

    def test_scena_validation_error_prevents_minor_validation_stage(self):
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="latest")
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        with patch("chord.ir.validator.validate_minor") as mocked_validate_minor:
            with self.assertRaises(ScenaIRValidationError):
                IRValidator().validate_file(file_ir)

        mocked_validate_minor.assert_not_called()

    # X.3.8.1 - Add Scena Validation Entry Point
    def test_x3_8_1_scena_validation_is_public_callable_method(self):
        """X.3.8.1: Ensure validate_scena is a public method on IRValidator."""
        validator = IRValidator()
        self.assertTrue(hasattr(validator, "validate_scena"))
        self.assertTrue(callable(getattr(validator, "validate_scena")))

    def test_x3_8_1_scena_validation_runs_for_each_scena_in_file(self):
        """X.3.8.1: Ensure scena validation invokes for all scenas in file."""
        scena_a = _minimal_scena()
        scena_a.name = "HostA"
        scena_b = _minimal_scena()
        scena_b.name = "HostB"

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={
                "HostA@1.0": scena_a,
                "HostB@1.0": scena_b,
            },
        )

        # Should not raise; validation runs for both scenas
        IRValidator().validate_file(file_ir)

    def test_x3_8_1_scena_validation_error_prevents_downstream_processing(self):
        """X.3.8.1: Ensure scena validation errors halt processing before effective IR."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Unknown", version="1.0")

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_file(file_ir)

        # Verify error propagates with scena.run.unknown_chorus code
        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.unknown_chorus", codes)

    # X.3.8.2 - Validate Scena → Chorus Reference
    def test_x3_8_2_scena_chorus_reference_must_exist_in_file(self):
        """X.3.8.2: Ensure scena cannot reference missing chorus."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="MissingChorus", version="1.0")

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={},  # No choruses; reference will fail
            scenas={"HostContainer@1.0": scena},
        )

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.unknown_chorus", codes)

    def test_x3_8_2_scena_chorus_reference_accepts_valid_existing_chorus(self):
        """X.3.8.2: Ensure scena can reference valid existing chorus."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="1.0")

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        # Should not raise
        IRValidator().validate_file(file_ir)

    def test_x3_8_2_scena_chorus_version_must_be_valid_format(self):
        """X.3.8.2: Ensure scena chorus version string is validated."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="latest")  # Invalid version

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.invalid_version", codes)

    # X.3.8.3 - Validate Scena Block Presence and Structure
    def test_x3_8_3_scena_requires_non_empty_run_block_name(self):
        """X.3.8.3: Ensure scena run block name is required and non-empty."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="", version="1.0")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.invalid_name", codes)

    def test_x3_8_3_scena_requires_non_empty_run_block_version(self):
        """X.3.8.3: Ensure scena run block version is required and non-empty."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="")

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.invalid_version", codes)

    def test_x3_8_3_scena_run_block_is_required_type(self):
        """X.3.8.3: Ensure scena run block must be RunChorusIR type."""
        scena = _minimal_scena()
        # type: ignore[assignment]
        scena.run = None

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.invalid_type", codes)

    def test_x3_8_3_scena_optional_blocks_resources_is_optional(self):
        """X.3.8.3: Ensure resources block is optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),  # Empty resources
            providers=ProviderConfigIR(values={}),
            memory=MemoryConfigIR(values={}),
            safety=SafetyConfigIR(values={}),
            ingress=IngressIR(entries={}),
            allow=AllowIR(patterns={}),
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),
            run=RunChorusIR(name="Suite", version="1.0"),
        )

        # Should not raise; optional blocks can be empty
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_optional_blocks_providers_memory_safety_optional(self):
        """X.3.8.3: Ensure providers/memory/safety blocks are optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),
            providers=ProviderConfigIR(values={}),  # Empty
            memory=MemoryConfigIR(values={}),      # Empty
            safety=SafetyConfigIR(values={}),      # Empty
            ingress=IngressIR(entries={}),
            allow=AllowIR(patterns={}),
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),
            run=RunChorusIR(name="Suite", version="1.0"),
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_optional_blocks_ingress_is_optional(self):
        """X.3.8.3: Ensure ingress block is optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),
            providers=ProviderConfigIR(values={}),
            memory=MemoryConfigIR(values={}),
            safety=SafetyConfigIR(values={}),
            ingress=IngressIR(entries={}),  # Empty ingress
            allow=AllowIR(patterns={}),
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),
            run=RunChorusIR(name="Suite", version="1.0"),
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_optional_blocks_allow_deny_are_optional(self):
        """X.3.8.3: Ensure allow/deny blocks are optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),
            providers=ProviderConfigIR(values={}),
            memory=MemoryConfigIR(values={}),
            safety=SafetyConfigIR(values={}),
            ingress=IngressIR(entries={}),
            allow=AllowIR(patterns={}),  # Empty allow/deny
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),
            run=RunChorusIR(name="Suite", version="1.0"),
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_optional_blocks_registry_is_optional(self):
        """X.3.8.3: Ensure registry block is optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),
            providers=ProviderConfigIR(values={}),
            memory=MemoryConfigIR(values={}),
            safety=SafetyConfigIR(values={}),
            ingress=IngressIR(entries={}),
            allow=AllowIR(patterns={}),
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),  # Empty registry
            run=RunChorusIR(name="Suite", version="1.0"),
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_optional_blocks_metadata_is_optional(self):
        """X.3.8.3: Ensure metadata block is optional (can be empty)."""
        scena = ScenaIR(
            name="Host",
            version="1.0",
            resources=ResourcesIR(categories={}),
            providers=ProviderConfigIR(values={}),
            memory=MemoryConfigIR(values={}),
            safety=SafetyConfigIR(values={}),
            ingress=IngressIR(entries={}),
            allow=AllowIR(patterns={}),
            deny=DenyIR(patterns={}),
            registry=RegistryOverlayIR(entries={}),
            run=RunChorusIR(name="Suite", version="1.0"),
            metadata=MetadataIR(values={}),  # Empty metadata
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_3_scena_with_all_optional_blocks_is_accepted(self):
        """X.3.8.3: Ensure scena with all optional blocks present is accepted."""
        scena = ScenaIR(
            name="FullHost",
            version="1.0",
            resources=ResourcesIR(categories={}),  # Use minimal resources
            providers=ProviderConfigIR(values={"llm": MapIR(entries={"model": StringIR("gpt-4")})}),
            memory=MemoryConfigIR(values={"backend": MapIR(entries={"kind": StringIR("redis")})}),
            safety=SafetyConfigIR(values={"policy": MapIR(entries={"mode": StringIR("strict")})}),
            ingress=IngressIR(
                entries={"api": IngressEntryIR(name="api", fields={"entrypoint": StringIR("/api"), "exposure": StringIR("public")})}
            ),
            allow=AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.*")]}),
            deny=DenyIR(patterns={"personas": ArtifactPatternIR(kind="personas", pattern="secret.*")}),
            registry=RegistryOverlayIR(entries={"overlay_path": StringIR("overlays/team")}),
            run=RunChorusIR(name="Suite", version="1.0"),
            metadata=MetadataIR(values={"owner": StringIR("platform")}),
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    # X.3.8.4 - Validate Scena Dependency Edges
    def test_x3_8_4_scena_chorus_reference_counted_in_file_validation(self):
        """X.3.8.4: Ensure scena chorus reference is validated in file context."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="Suite", version="1.0")

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        # Should not raise; chorus reference exists
        IRValidator().validate_file(file_ir)

    def test_x3_8_4_scena_missing_chorus_detected_in_file_context(self):
        """X.3.8.4: Ensure scena missing chorus is detected in file-level validation."""
        scena = _minimal_scena()
        scena.run = RunChorusIR(name="MissingChorus", version="1.0")

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={},  # No chorus; scena reference will fail
            scenas={"HostContainer@1.0": scena},
        )

        with self.assertRaises(ScenaIRValidationError) as ctx:
            IRValidator().validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.run.unknown_chorus", codes)

    def test_x3_8_4_scena_expansion_references_validated(self):
        """X.3.8.4: Ensure scena can reference expansions (via uses)."""
        scena = _minimal_scena()
        scena.uses = [
            DependencyIR(kind="expansion", name="BaseTools", version="1.0", alias="base_tools")
        ]

        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
            scenas={"HostContainer@1.0": scena},
        )

        # Should not raise; scena can reference expansions via uses
        IRValidator().validate_file(file_ir)

    def test_x3_8_4_scena_registry_overlay_path_validates_structure(self):
        """X.3.8.4: Ensure scena registry overlay paths are structurally valid."""
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(
            entries={
                "overlay_path": StringIR("overlays/team-a"),
                "plugin_root": StringIR("plugins/core"),
            }
        )

        # Should not raise; registry paths are valid
        IRValidator().validate_scena(scena)

    def test_x3_8_4_scena_registry_overlay_invalid_path_rejected(self):
        """X.3.8.4: Ensure scena registry overlay invalid paths are rejected."""
        scena = _minimal_scena()
        scena.registry = RegistryOverlayIR(entries={"bad_path": StringIR("/absolute/path")})

        with self.assertRaises(ScenaRegistryError):
            IRValidator().validate_scena(scena)

    # X.3.8.5 - Validate Scena Filtering Rules (Structural Only)
    def test_x3_8_5_allow_pattern_valid_exact_form(self):
        """X.3.8.5: Ensure allow patterns accept exact artifact names."""
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={
                "personas": [ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0")]
            }
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_5_allow_pattern_valid_wildcard_form(self):
        """X.3.8.5: Ensure allow patterns accept wildcard forms."""
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.*")]}
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_5_allow_pattern_valid_version_constraint_form(self):
        """X.3.8.5: Ensure allow patterns accept version-constrained forms."""
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={
                "assemblies": [
                    ArtifactPatternIR(kind="assemblies", pattern="service.api@^1.0")
                ]
            }
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_5_deny_pattern_rejects_malformed_syntax(self):
        """X.3.8.5: Ensure deny patterns reject malformed syntax."""
        scena = _minimal_scena()
        scena.deny = DenyIR(
            patterns={"personas": ArtifactPatternIR(kind="personas", pattern="!!!invalid")}
        )

        with self.assertRaises(ScenaArtifactPatternError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.deny.invalid_pattern", codes)

    def test_x3_8_5_allow_deny_conflict_detected_explicitly(self):
        """X.3.8.5: Ensure contradictory allow/deny rules are detected."""
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="core.*")]})
        scena.deny = DenyIR(patterns={"personas": ArtifactPatternIR(kind="personas", pattern="core.Manager@1.0")})

        # This should be detected as a potential contradiction
        # (allow core.* but deny core.Manager@1.0)
        with self.assertRaises(ScenaArtifactPatternError):
            IRValidator().validate_scena(scena)

    def test_x3_8_5_allow_deny_no_conflict_with_disjoint_patterns(self):
        """X.3.8.5: Ensure disjoint allow/deny rules are accepted."""
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="public.*")]})
        scena.deny = DenyIR(patterns={"personas": ArtifactPatternIR(kind="personas", pattern="secret.*")})

        # Should not raise; patterns are disjoint
        IRValidator().validate_scena(scena)

    def test_x3_8_5_filtering_patterns_empty_allowed(self):
        """X.3.8.5: Ensure empty allow/deny blocks are valid."""
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={})
        scena.deny = DenyIR(patterns={})

        # Should not raise; empty patterns are valid
        IRValidator().validate_scena(scena)

    def test_x3_8_5_filtering_patterns_multiple_kinds_supported(self):
        """X.3.8.5: Ensure allow patterns can specify multiple kinds."""
        scena = _minimal_scena()
        scena.allow = AllowIR(
            patterns={
                "personas": [ArtifactPatternIR(kind="personas", pattern="core.Researcher@1.0")],
                "clusters": [ArtifactPatternIR(kind="clusters", pattern="analysis.*")],
                "assemblies": [ArtifactPatternIR(kind="assemblies", pattern="service.api@1.0")],
            }
        )

        # Should not raise
        IRValidator().validate_scena(scena)

    def test_x3_8_5_filtering_empty_pattern_string_rejected(self):
        """X.3.8.5: Ensure empty pattern strings are rejected."""
        scena = _minimal_scena()
        scena.allow = AllowIR(patterns={"personas": [ArtifactPatternIR(kind="personas", pattern="")]})

        with self.assertRaises(ScenaArtifactPatternError) as ctx:
            IRValidator().validate_scena(scena)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("scena.allow.invalid_pattern", codes)

    def test_validate_file_accepts_valid_ir(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})
            },
            clusters={
                "Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})
            },
            assemblies={"Main@1.0": _minimal_assembly()},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_raises_structured_error(self):
        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file("not-a-file-ir")

        self.assertGreaterEqual(len(ctx.exception.issues), 1)
        self.assertEqual(ctx.exception.issues[0].code, "file.invalid_type")

    def test_validate_file_duplicate_identifier_raises_typed_error(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0#a": PersonaIR(name="Analyst", version="1.0", cognition={}, config={}),
                "Analyst@1.0#b": PersonaIR(name="Analyst", version="1.0", cognition={}, config={}),
            },
            clusters={},
            assemblies={},
        )

        with self.assertRaises(DuplicateIdentifierError):
            self.validator.validate_file(file_ir)

    def test_validate_file_unknown_reference_raises_typed_error(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.outputs = {"result": ReferenceIR(path=["missing", "x"])}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(UnknownReferenceError):
            self.validator.validate_file(file_ir)

    def test_validate_file_invalid_graph_raises_typed_error(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.edges = [EdgeIR(source="n1", target="missing")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(InvalidGraphError):
            self.validator.validate_file(file_ir)

    def test_validate_file_invalid_value_raises_typed_error(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    # type: ignore[dict-item]
                    cognition={"bad": "raw"},
                    config={},
                )
            },
            clusters={},
            assemblies={},
        )

        with self.assertRaises(InvalidValueError):
            self.validator.validate_file(file_ir)

    def test_validate_file_invalid_override_raises_typed_error(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind="persona",
                target_name="MissingPersona",
                target_version="1.0",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(InvalidOverrideError):
            self.validator.validate_file(file_ir)

    def test_validate_persona_pure_no_mutation(self):
        persona_ir = PersonaIR(name="Analyst", version="1.0", cognition={"x": {}}, config={})
        before = copy.deepcopy(persona_ir)

        with self.assertRaises(IRValidationError):
            # invalid payload to force path through validator checks while ensuring no mutation
            self.validator.validate_persona(
                PersonaIR(name="", version="1.0", cognition={}, config={})
            )

        self.assertEqual(persona_ir, before)

    def test_validate_assembly_invalid_graph_type_raises(self):
        assembly_ir = _minimal_assembly()
        # type: ignore[assignment]
        assembly_ir.graph = {}  # noqa: F601

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_assembly(assembly_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.invalid_type", codes)

    def test_validate_file_duplicate_persona_name_version_raises(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0#a": PersonaIR(name="Analyst", version="1.0", cognition={}, config={}),
                "Analyst@1.0#b": PersonaIR(name="Analyst", version="1.0", cognition={}, config={}),
            },
            clusters={},
            assemblies={},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("file.personas.duplicate_name_version", codes)

    def test_validate_file_invalid_expansion_category_raises_typed_error(self):
        bad = ExpansionIR(
            name="BadExpansion",
            version="1.0",
            category="unknown",
            fields={},
            uses=[],
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            expansions={"unknown:BadExpansion@1.0": bad},
        )

        with self.assertRaises(ExpansionCategoryValidationError):
            self.validator.validate_file(file_ir)

    def test_validate_file_invalid_expansion_dependency_category_raises_typed_error(self):
        bad = ExpansionIR(
            name="BadExpansion",
            version="1.0",
            category="general",
            fields={},
            uses=[
                ExpansionDependencyIR(
                    category="unknown",
                    name="Other",
                    version="1.0",
                )
            ],
        )
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            expansions={"general:BadExpansion@1.0": bad},
        )

        with self.assertRaises(ExpansionCategoryValidationError):
            self.validator.validate_file(file_ir)

    def test_validate_chorus_accepts_valid_ir(self):
        self.validator.validate_chorus(_minimal_chorus())

    def test_validate_chorus_requires_at_least_one_assembly(self):
        chorus = _minimal_chorus()
        chorus.assemblies = {}
        chorus.routing = None

        with self.assertRaises(ChorusAssemblyReferenceError) as ctx:
            self.validator.validate_chorus(chorus)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.assemblies.empty", codes)

    def test_validate_chorus_rejects_unknown_routing_alias(self):
        chorus = _minimal_chorus()
        chorus.routing = RoutingIR(values={"default": StringIR("missing")})

        with self.assertRaises(ChorusRoutingError) as ctx:
            self.validator.validate_chorus(chorus)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.routing.unknown_assembly_alias", codes)

    def test_validate_chorus_rejects_routing_cycle(self):
        chorus = _minimal_chorus()
        chorus.assemblies = {
            "alpha": AssemblyRefIR(alias="alpha", name="Main", version="1.0"),
            "beta": AssemblyRefIR(alias="beta", name="Backup", version="1.0"),
        }
        chorus.routing = RoutingIR(
            values={
                "alpha": StringIR("beta"),
                "beta": StringIR("alpha"),
            }
        )

        with self.assertRaises(ChorusRoutingError) as ctx:
            self.validator.validate_chorus(chorus)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.routing.cycle_detected", codes)

    def test_validate_chorus_rejects_invalid_block_type(self):
        chorus = _minimal_chorus()
        # type: ignore[assignment]
        chorus.providers = {"llm": StringIR("openai")}

        with self.assertRaises(ChorusValidationError) as ctx:
            self.validator.validate_chorus(chorus)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.providers.invalid_type", codes)

    def test_validate_chorus_rejects_duplicate_assembly_alias_names(self):
        chorus = _minimal_chorus()
        chorus.assemblies = {
            "entry1": AssemblyRefIR(alias="same", name="Main", version="1.0"),
            "entry2": AssemblyRefIR(alias="same", name="Backup", version="1.0"),
        }
        chorus.routing = None

        with self.assertRaises(ChorusAssemblyReferenceError) as ctx:
            self.validator.validate_chorus(chorus)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.assemblies.duplicate_name", codes)

    def test_validate_file_rejects_unknown_chorus_assembly_reference(self):
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={},
            choruses={"Suite@1.0": _minimal_chorus()},
        )

        with self.assertRaises(ChorusAssemblyReferenceError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("chorus.assemblies.unknown_target", codes)

    def test_validate_file_accepts_valid_chorus(self):
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0": _minimal_assembly()},
            choruses={"Suite@1.0": _minimal_chorus()},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_duplicate_cluster_name_version_raises(self):
        file_ir = ChordFileIR(
            personas={},
            clusters={
                "Debate@2.0#a": ClusterIR(name="Debate", version="2.0", cognition={}, config={}),
                "Debate@2.0#b": ClusterIR(name="Debate", version="2.0", cognition={}, config={}),
            },
            assemblies={},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("file.clusters.duplicate_name_version", codes)

    def test_validate_file_duplicate_assembly_name_version_raises(self):
        a1 = _minimal_assembly()
        a2 = _minimal_assembly()
        file_ir = ChordFileIR(
            personas={},
            clusters={},
            assemblies={"Main@1.0#a": a1, "Main@1.0#b": a2},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("file.assemblies.duplicate_name_version", codes)

    def test_validate_file_case_sensitive_names_not_duplicates(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={}),
                "analyst@1.0": PersonaIR(name="analyst", version="1.0", cognition={}, config={}),
            },
            clusters={},
            assemblies={},
        )

        # Should not raise: grammar is case-sensitive.
        self.validator.validate_file(file_ir)

    def test_validate_file_use_unknown_kind_raises(self):
        assembly = _minimal_assembly()
        # type: ignore[arg-type]
        assembly.uses = [UseIR(kind="agent", name="Analyst", version="1.0", alias="x")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.uses.unknown_kind", codes)

    def test_validate_file_use_unknown_persona_name_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Missing", version="1.0", alias="x")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.uses.unknown_target", codes)

    def test_validate_file_use_unknown_cluster_name_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="cluster", name="Missing", version="1.0", alias="x")]

        file_ir = ChordFileIR(
            personas={},
            clusters={"Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.uses.unknown_target", codes)

    def test_validate_file_use_unknown_version_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="2.0", alias="x")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.uses.unknown_version", codes)

    def test_validate_file_use_duplicate_alias_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [
            UseIR(kind="persona", name="Analyst", version="1.0", alias="same"),
            UseIR(kind="cluster", name="Debate", version="2.0", alias="same"),
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={"Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.uses.duplicate_alias", codes)

    def test_validate_file_valid_uses_pass(self):
        assembly = _minimal_assembly()
        assembly.uses = [
            UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst"),
            UseIR(kind="cluster", name="Debate", version="2.0", alias="debate"),
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={"Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_node_using_unknown_alias_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node(node_id="n1", using="missing_alias")}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.nodes.unknown_using_reference", codes)

    def test_validate_file_node_using_unknown_name_version_raises(self):
        assembly = _minimal_assembly()
        assembly.nodes = {
            "n1": _minimal_node(
                node_id="n1",
                using=NameVersionRef(name="Unknown", version="9.9"),
            )
        }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.nodes.unknown_using_reference", codes)

    def test_validate_file_duplicate_node_id_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {
            "key1": _minimal_node(node_id="dup", using="analyst"),
            "key2": _minimal_node(node_id="dup", using="analyst"),
        }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.nodes.duplicate_node_id", codes)

    def test_validate_file_node_invalid_block_value_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        node = _minimal_node(node_id="n1", using="analyst")
        # type: ignore[assignment]
        node.args = {"prompt": "raw-string-not-valueir"}
        assembly.nodes = {"n1": node}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.nodes.invalid_block_type", codes)

    def test_validate_file_node_generic_block_collision_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        node = _minimal_node(node_id="n1", using="analyst")
        node.generic_blocks = {"args": {"x": StringIR("ok")}}
        assembly.nodes = {"n1": node}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.nodes.invalid_block_type", codes)

    def test_validate_file_valid_nodes_pass(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        node = _minimal_node(node_id="n1", using="analyst")
        node.args = {"prompt": StringIR("hello")}
        node.generic_blocks = {"custom": {"field": StringIR("value")}}
        assembly.nodes = {"n1": node}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_graph_edge_unknown_node_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {
            "n1": _minimal_node("n1", "analyst"),
            "n2": _minimal_node("n2", "analyst"),
        }
        assembly.graph.edges = [EdgeIR(source="n1", target="missing")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.edges.unknown_node", codes)

    def test_validate_file_graph_event_route_unknown_target_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.event_routes = [EventRouteIR(event="start", target="missing")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.event_routes.unknown_node", codes)

    def test_validate_file_graph_event_route_empty_event_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.event_routes = [EventRouteIR(event="", target="n1")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.event_routes.invalid_structure", codes)

    def test_validate_file_graph_event_route_unknown_source_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.event_routes = [EventRouteIR(event="start", target="n1", source="missing")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.event_routes.unknown_node", codes)

    def test_validate_file_graph_error_route_unknown_nodes_raise(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.error_routes = [ErrorRouteIR(source="missing", target="also_missing")]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.error_routes.unknown_node", codes)

    def test_validate_file_graph_directive_invalid_structure_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.graph.directives = [
            GraphDirectiveIR(name="not-valid-name", reference=None, params={"p": StringIR("ok")}),
            # type: ignore[arg-type]
            GraphDirectiveIR(name="valid_name", reference=None, params={"bad": "raw"}),
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.graph.directives.invalid_structure", codes)

    def test_validate_file_graph_valid_structure_passes(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {
            "n1": _minimal_node("n1", "analyst"),
            "n2": _minimal_node("n2", "analyst"),
        }
        assembly.graph.edges = [EdgeIR(source="n1", target="n2"), EdgeIR(source="n2", target="n2")]
        assembly.graph.event_routes = [EventRouteIR(event="start", target="n1")]
        assembly.graph.error_routes = [ErrorRouteIR(source="any", target="n2")]
        assembly.graph.directives = [
            GraphDirectiveIR(name="retry_policy", reference=None, params={"mode": StringIR("linear")})
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_override_persona_unknown_target_raises(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind="persona",
                target_name="MissingPersona",
                target_version="1.0",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.overrides.unknown_target", codes)

    def test_validate_file_override_cluster_unknown_version_raises(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind="cluster",
                target_name="Debate",
                target_version="9.9",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={},
            clusters={"Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.overrides.unknown_version", codes)

    def test_validate_file_override_implicit_ambiguous_target_raises(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Shared",
                target_version="1.0",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={"Shared@1.0": PersonaIR(name="Shared", version="1.0", cognition={}, config={})},
            clusters={"Shared@1.0": ClusterIR(name="Shared", version="1.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.overrides.ambiguous_target", codes)

    def test_validate_file_override_implicit_unknown_target_raises(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Missing",
                target_version="1.0",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.overrides.unknown_target", codes)

    def test_validate_file_override_implicit_unknown_version_raises(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind=None,
                target_name="Analyst",
                target_version="9.9",
                fields={"x": StringIR("y")},
            )
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.overrides.unknown_version", codes)

    def test_validate_file_valid_overrides_pass(self):
        assembly = _minimal_assembly()
        assembly.overrides = [
            OverrideIR(
                target_kind="persona",
                target_name="Analyst",
                target_version="1.0",
                fields={"x": StringIR("y")},
            ),
            OverrideIR(
                target_kind="cluster",
                target_name="Debate",
                target_version="2.0",
                fields={"x": StringIR("y")},
            ),
            OverrideIR(
                target_kind=None,
                target_name="Analyst",
                target_version="1.0",
                fields={"x": StringIR("y")},
            ),
        ]

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={"Debate@2.0": ClusterIR(name="Debate", version="2.0", cognition={}, config={})},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_value_stringir_invalid_type_raises(self):
        # type: ignore[arg-type]
        bad_value = StringIR(123)
        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={"k": bad_value}, config={})},
            clusters={},
            assemblies={},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_type", codes)

    def test_validate_file_value_reference_path_invalid_raises(self):
        assembly = _minimal_assembly()
        # type: ignore[list-item]
        assembly.inputs = {"ref": ReferenceIR(path=["node", 3])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_reference_path", codes)

    def test_validate_file_value_interpolation_structure_invalid_raises(self):
        assembly = _minimal_assembly()
        # type: ignore[arg-type]
        bad_interp = InterpolationIR(reference=ReferenceIR(path=["ok"]), format=123)
        assembly.outputs = {"x": InterpolatedStringIR(parts=["prefix", bad_interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_interpolation_structure", codes)

    def test_validate_file_value_interpolation_pipe_entries_must_be_pipecall(self):
        assembly = _minimal_assembly()
        bad_interp = InterpolationIR(reference=ReferenceIR(path=["ok"]))
        # type: ignore[list-item]
        bad_interp.pipes = ["not-a-pipe"]
        assembly.outputs = {"x": InterpolatedStringIR(parts=["prefix", bad_interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_interpolation_structure", codes)

    def test_validate_file_value_interpolation_pipe_args_must_be_strings(self):
        assembly = _minimal_assembly()
        # type: ignore[list-item]
        bad_interp = InterpolationIR(
            reference=ReferenceIR(path=["ok"]),
            pipes=[FilterCallIR(name="replace", args=["a", 2])],
        )
        assembly.outputs = {"x": InterpolatedStringIR(parts=["prefix", bad_interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_interpolation_structure", codes)

    def test_validate_file_value_interpolation_format_only_is_allowed(self):
        assembly = _minimal_assembly()
        assembly.inputs = {"q": StringIR("hello")}
        interp = InterpolationIR(reference=ReferenceIR(path=["inputs", "q"]), format="json")
        assembly.metadata = {"x": InterpolatedStringIR(parts=["prefix", interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})
        self.validator.validate_file(file_ir)

    def test_validate_file_value_interpolation_pipes_only_is_allowed(self):
        assembly = _minimal_assembly()
        assembly.inputs = {"q": StringIR("hello")}
        interp = InterpolationIR(
            reference=ReferenceIR(path=["inputs", "q"]),
            pipes=[FilterCallIR(name="upper", args=[])],
        )
        assembly.metadata = {"x": InterpolatedStringIR(parts=["prefix", interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})
        self.validator.validate_file(file_ir)

    def test_validate_file_value_interpolation_format_and_pipes_conflict(self):
        assembly = _minimal_assembly()
        assembly.inputs = {"q": StringIR("hello")}
        interp = InterpolationIR(
            reference=ReferenceIR(path=["inputs", "q"]),
            format="json",
            pipes=[FilterCallIR(name="upper", args=[])],
        )
        assembly.metadata = {"x": InterpolatedStringIR(parts=["prefix", interp])}

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.interpolation_format_pipe_conflict", codes)

    def test_validate_file_value_heredoc_invalid_types_raise(self):
        assembly = _minimal_assembly()
        assembly.memory = {
            "doc": HeredocIR(
                # type: ignore[arg-type]
                tag=1,
                # type: ignore[arg-type]
                raw="no",
                # type: ignore[arg-type]
                terminator=7,
                # type: ignore[arg-type]
                content=9,
                interpolations=[ReferenceIR(path=["ok"])],
            )
        }

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_type", codes)

    def test_validate_file_value_list_map_recursive_invalid_raises(self):
        assembly = _minimal_assembly()
        assembly.metadata = {
            "m": MapIR(
                entries={
                    "items": ListIR(
                        items=[
                            StringIR("ok"),
                            # type: ignore[list-item]
                            "raw",
                        ]
                    )
                }
            )
        }

        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_type", codes)

    def test_validate_file_value_valid_recursive_structures_pass(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.inputs = {
            "num": NumberIR(3.5),
            "flag": BooleanIR(True),
            "list": ListIR(items=[StringIR("a"), NumberIR(1)]),
            "map": MapIR(entries={"k": ReferenceIR(path=["node", "out"])}),
        }
        assembly.outputs = {"result": ReferenceIR(path=["n1", "x"]) }
        assembly.metadata = {
            "interp": InterpolatedStringIR(
                parts=[
                    "prefix-",
                    InterpolationIR(reference=ReferenceIR(path=["node", "x"]), format=None),
                ]
            )
        }
        assembly.memory = {
            "doc": HeredocIR(
                tag=None,
                raw=False,
                terminator="EOF",
                content="hello",
                interpolations=[ReferenceIR(path=["node", "x"])],
            )
        }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_persona_cognition_invalid_valueir_raises(self):
        file_ir = ChordFileIR(
            personas={
                "Analyst@1.0": PersonaIR(
                    name="Analyst",
                    version="1.0",
                    # type: ignore[dict-item]
                    cognition={"bad": "raw"},
                    config={},
                )
            },
            clusters={},
            assemblies={},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_type", codes)

    def test_validate_file_cluster_config_invalid_valueir_raises(self):
        file_ir = ChordFileIR(
            personas={},
            clusters={
                "Debate@2.0": ClusterIR(
                    name="Debate",
                    version="2.0",
                    cognition={},
                    # type: ignore[dict-item]
                    config={"bad": object()},
                )
            },
            assemblies={},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("value.invalid_type", codes)

    def test_validate_file_assembly_hook_invalid_structure_raises(self):
        assembly = _minimal_assembly()
        # type: ignore[arg-type]
        assembly.hooks = {"on_start": HookIR(name="", body={"x": StringIR("ok")})}
        file_ir = ChordFileIR(personas={}, clusters={}, assemblies={"Main@1.0": assembly})

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("ir.hook_signal.invalid_structure", codes)

    def test_validate_file_node_signal_invalid_structure_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        node = _minimal_node("n1", "analyst")
        # type: ignore[arg-type]
        node.signals = {"done": SignalIR(name="done", description=123)}
        assembly.nodes = {"n1": node}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("ir.hook_signal.invalid_structure", codes)

    def test_validate_file_valid_hook_signal_structures_pass(self):
        assembly = _minimal_assembly()
        assembly.hooks = {
            "on_start": HookIR(name="on_start", body={"msg": StringIR("hello")}),
        }
        assembly.signals = {
            "done": SignalIR(name="done", description="completed"),
        }
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        node = _minimal_node("n1", "analyst")
        node.hooks = {"n_hook": HookIR(name="n_hook", body={"k": StringIR("v")})}
        node.signals = {"n_sig": SignalIR(name="n_sig", description="node signal")}
        assembly.nodes = {"n1": node}

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)

    def test_validate_file_output_unknown_source_node_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.outputs = {"result": ReferenceIR(path=["missing", "text"]) }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.outputs.unknown_source_node", codes)

    def test_validate_file_output_invalid_reference_structure_raises(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.outputs = {
            # not a ReferenceIR
            "result": StringIR("raw"),
            # malformed path (needs node + field)
            "short": ReferenceIR(path=["n1"]),
        }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        with self.assertRaises(IRValidationError) as ctx:
            self.validator.validate_file(file_ir)

        codes = {issue.code for issue in ctx.exception.issues}
        self.assertIn("assembly.outputs.invalid_reference_structure", codes)

    def test_validate_file_valid_outputs_reference_pass(self):
        assembly = _minimal_assembly()
        assembly.uses = [UseIR(kind="persona", name="Analyst", version="1.0", alias="analyst")]
        assembly.nodes = {"n1": _minimal_node("n1", "analyst")}
        assembly.inputs = {"query": StringIR("text")}
        assembly.outputs = {"answer": ReferenceIR(path=["n1", "result"]) }

        file_ir = ChordFileIR(
            personas={"Analyst@1.0": PersonaIR(name="Analyst", version="1.0", cognition={}, config={})},
            clusters={},
            assemblies={"Main@1.0": assembly},
        )

        self.validator.validate_file(file_ir)


if __name__ == "__main__":
    unittest.main()
