from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any
import re

from ...communication.serializer import CanonicalSerializer
from ..errors import TelemetryError
from ..governance.privacy import TelemetryPrivacyGovernance


class DashboardGovernanceError(TelemetryError):
    """Raised when telemetry dashboard governance validation fails."""


@dataclass(slots=True)
class DashboardGovernance:
    serializer: CanonicalSerializer = field(default_factory=CanonicalSerializer)
    privacy_governance: TelemetryPrivacyGovernance = field(default_factory=TelemetryPrivacyGovernance)
    dashboard_name_pattern: re.Pattern[str] = re.compile(r"^sutarti_[a-z0-9_]+$")
    panel_name_pattern: re.Pattern[str] = re.compile(r"^[a-z][a-z0-9_]*$")
    forbidden_private_tokens: tuple[str, ...] = (
        "private",
        "secret",
        "password",
        "token",
        "claim_hash",
        "signature",
        "raw_payload",
    )
    forbidden_nondeterministic_tokens: tuple[str, ...] = (
        "now()",
        "__unixepochnow",
        "rand(",
        "random(",
        "uuid",
        "time()",
        "date()",
    )

    def canonicalize_grafana_dashboard(self, dashboard: dict[str, Any]) -> dict[str, Any]:
        self._sanitize_dashboard(dashboard)
        self._verify_dashboard_base(dashboard)
        panels = dashboard.get("panels")
        if not isinstance(panels, list) or not panels:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-LAYOUT",
                message="grafana dashboard must define non-empty panels list",
            )

        seen_panel_ids: set[int] = set()
        canonical_panels: list[dict[str, Any]] = []
        for panel in panels:
            canonical_panel = self._canonicalize_panel(panel)
            panel_id = int(canonical_panel["panel_id"])
            if panel_id in seen_panel_ids:
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-LAYOUT",
                    message="panel_id values must be unique",
                    details={"panel_id": panel_id},
                )
            seen_panel_ids.add(panel_id)
            canonical_panels.append(canonical_panel)

        ordered_panels = sorted(canonical_panels, key=lambda item: (int(item["panel_id"]), int(item["layout"]["y"]), int(item["layout"]["x"])))
        canonical = {
            "dashboard_name": str(dashboard["dashboard_name"]),
            "schema_version": str(dashboard.get("schema_version", "1.0")),
            "datasources": self._canonicalize_mapping(dashboard.get("datasources", {})),
            "panels": ordered_panels,
            "privacy": self._canonicalize_privacy(dashboard.get("privacy", {})),
        }
        self._reject_nondeterminism(canonical)
        self._reject_private_leakage(canonical)
        return self.serializer.canonical_projection(canonical)

    def canonicalize_prometheus_template(self, template: dict[str, Any]) -> dict[str, Any]:
        self._sanitize_dashboard(template)
        if not isinstance(template, dict):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-METADATA",
                message="prometheus template must be a mapping",
            )
        name = str(template.get("panel_set", ""))
        if not self.panel_name_pattern.match(name):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-NAMING",
                message="prometheus panel_set name is invalid",
                details={"panel_set": name},
            )
        panels = template.get("panels", [])
        if not isinstance(panels, list) or not panels:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-LAYOUT",
                message="prometheus template must include panels",
            )
        canonical_panels: list[dict[str, Any]] = []
        for panel in panels:
            if not isinstance(panel, dict):
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-METADATA",
                    message="prometheus panel must be a mapping",
                )
            metric_name = str(panel.get("metric", ""))
            query = str(panel.get("query", ""))
            if not self.panel_name_pattern.match(metric_name):
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-NAMING",
                    message="prometheus metric name is invalid",
                    details={"metric": metric_name},
                )
            self._validate_query(query)
            canonical_panels.append(
                self.serializer.canonical_projection(
                    {
                        "metric": metric_name,
                        "query": query,
                        "kind": str(panel.get("kind", "counter")),
                        "labels": self._canonicalize_mapping(panel.get("labels", {})),
                    }
                )
            )
        canonical = self.serializer.canonical_projection(
            {
                "panel_set": name,
                "panels": sorted(canonical_panels, key=lambda item: (str(item["metric"]), str(item["query"]))),
                "privacy": self._canonicalize_privacy(template.get("privacy", {})),
            }
        )
        self._reject_nondeterminism(canonical)
        self._reject_private_leakage(canonical)
        return canonical

    def canonicalize_trace_template(self, template: dict[str, Any]) -> dict[str, Any]:
        return self._canonicalize_generic_template(template, required=("template_name", "span_groups", "correlation"))

    def canonicalize_log_template(self, template: dict[str, Any]) -> dict[str, Any]:
        return self._canonicalize_generic_template(template, required=("template_name", "filters", "fields"))

    def canonicalize_correlation_template(self, template: dict[str, Any]) -> dict[str, Any]:
        canonical = self._canonicalize_generic_template(template, required=("template_name", "nodes", "edges"))
        nodes = canonical.get("nodes", [])
        edges = canonical.get("edges", [])
        node_ids = {str(node.get("node_id", "")) for node in nodes if isinstance(node, dict)}
        for edge in edges:
            if not isinstance(edge, dict):
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-CORRELATION",
                    message="correlation edge must be a mapping",
                )
            source = str(edge.get("source", ""))
            target = str(edge.get("target", ""))
            if source not in node_ids or target not in node_ids:
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-CORRELATION",
                    message="correlation edge references unknown node",
                    details={"source": source, "target": target},
                )
        return canonical

    def _verify_dashboard_base(self, dashboard: dict[str, Any]) -> None:
        if not isinstance(dashboard, dict):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-METADATA",
                message="dashboard definition must be a mapping",
            )
        name = str(dashboard.get("dashboard_name", ""))
        if not self.dashboard_name_pattern.match(name):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-NAMING",
                message="dashboard_name is invalid",
                details={"dashboard_name": name},
            )

    def _canonicalize_panel(self, panel: Any) -> dict[str, Any]:
        if not isinstance(panel, dict):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-METADATA",
                message="panel must be a mapping",
            )
        panel_id = panel.get("panel_id")
        if not isinstance(panel_id, int) or panel_id <= 0:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-LAYOUT",
                message="panel_id must be positive integer",
                details={"panel_id": panel_id},
            )
        query_templates = panel.get("query_templates", [])
        if not isinstance(query_templates, list) or not query_templates:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-QUERY",
                message="panel query_templates must be non-empty list",
            )
        for query in query_templates:
            self._validate_query(str(query))

        layout = panel.get("layout", {})
        if not isinstance(layout, dict):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-LAYOUT",
                message="panel layout must be a mapping",
            )
        for key in ("x", "y", "w", "h"):
            value = layout.get(key)
            if not isinstance(value, int) or value < 0:
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-LAYOUT",
                    message="panel layout values must be non-negative integers",
                    details={"key": key, "value": value},
                )

        return self.serializer.canonical_projection(
            {
                "panel_id": panel_id,
                "title": str(panel.get("title", "")),
                "type": str(panel.get("type", "timeseries")),
                "query_templates": sorted(str(query) for query in query_templates),
                "layout": {"x": int(layout["x"]), "y": int(layout["y"]), "w": int(layout["w"]), "h": int(layout["h"])},
                "privacy": self._canonicalize_privacy(panel.get("privacy", {})),
            }
        )

    def _canonicalize_generic_template(self, template: dict[str, Any], *, required: tuple[str, ...]) -> dict[str, Any]:
        self._sanitize_dashboard(template)
        if not isinstance(template, dict):
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-METADATA",
                message="template must be a mapping",
            )
        missing = [key for key in required if key not in template]
        if missing:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-METADATA",
                message="template missing required fields",
                details={"missing": missing},
            )
        canonical = self.serializer.canonical_projection(template)
        self._reject_nondeterminism(canonical)
        self._reject_private_leakage(canonical)
        return canonical

    def _sanitize_dashboard(self, payload: Any) -> None:
        try:
            self.privacy_governance.sanitize_dashboard(payload)
        except TelemetryError as exc:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-PRIVACY",
                message=exc.envelope.message,
                details={
                    "cause_code": exc.envelope.code,
                    **dict(exc.envelope.details),
                },
            ) from exc

    def _canonicalize_privacy(self, privacy: Any) -> dict[str, Any]:
        data = dict(privacy) if isinstance(privacy, dict) else {}
        mode = str(data.get("mode", "public"))
        exported = bool(data.get("exported", True))
        if mode not in {"public", "explicit_export"} or not exported:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-PRIVACY",
                message="dashboard privacy mode must be public or explicit_export and exported",
                details={"mode": mode, "exported": exported},
            )
        return {"mode": mode, "exported": exported}

    def _canonicalize_mapping(self, value: Any) -> dict[str, Any]:
        if not isinstance(value, dict):
            return {}
        return {str(key): value[key] for key in sorted(value.keys(), key=lambda item: str(item))}

    def _validate_query(self, query: str) -> None:
        if not isinstance(query, str) or not query:
            raise DashboardGovernanceError(
                code="E-SUT-TEL-DB-GOV-QUERY",
                message="dashboard query must be non-empty string",
            )
        lowered = query.lower()
        for token in self.forbidden_nondeterministic_tokens:
            if token in lowered:
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-QUERY",
                    message="dashboard query contains nondeterministic token",
                    details={"token": token, "query": query},
                )
        for token in ("timestamp=", "nonce=", "uuid="):
            if token in lowered:
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-QUERY",
                    message="dashboard query contains nondeterministic label",
                    details={"token": token, "query": query},
                )

    def _reject_nondeterminism(self, value: Any) -> None:
        if isinstance(value, dict):
            for item in value.values():
                self._reject_nondeterminism(item)
            return
        if isinstance(value, list):
            for item in value:
                self._reject_nondeterminism(item)
            return
        if isinstance(value, str):
            lowered = value.lower()
            for token in self.forbidden_nondeterministic_tokens:
                if token in lowered:
                    raise DashboardGovernanceError(
                        code="E-SUT-TEL-DB-GOV-DETERMINISM",
                        message="dashboard contains nondeterministic token",
                        details={"token": token},
                    )

    def _reject_private_leakage(self, value: Any) -> None:
        if isinstance(value, dict):
            for key, item in value.items():
                lowered_key = str(key).lower()
                if any(token in lowered_key for token in self.forbidden_private_tokens):
                    raise DashboardGovernanceError(
                        code="E-SUT-TEL-DB-GOV-PRIVACY",
                        message="dashboard includes private/sensitive field",
                        details={"field": key},
                    )
                self._reject_private_leakage(item)
            return
        if isinstance(value, list):
            for item in value:
                self._reject_private_leakage(item)
            return
        if isinstance(value, str):
            lowered_value = value.lower()
            if any(token in lowered_value for token in self.forbidden_private_tokens):
                raise DashboardGovernanceError(
                    code="E-SUT-TEL-DB-GOV-PRIVACY",
                    message="dashboard includes private/sensitive field value",
                    details={"value": value},
                )


__all__ = ["DashboardGovernance", "DashboardGovernanceError"]
