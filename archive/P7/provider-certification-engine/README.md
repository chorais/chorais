# P7 Archive — Provider Certification Engine

**Archive basis:** AD-P7-WP7-REVIEW-01 Ruling R-9 and AD-P7-PHASE4-COMPOSITE-01
§2/§3 (Stage 4A: "Archive creation for … provider certification engine").

**Provenance:** Copies taken from the DEMO-ALIGNMENT / DEMO-AL:1 P7 Phase 4
cutover (2026-11-24). Originals retained in tree at `chorais/providers/`
(`certification.py`, `certification_models.py`, `certification_adapter.py`).

**Status:** The engine is a real, HMAC-signed chain signing/verification
implementation, tested in `tests/test_provider_systems_x286.py`. Only its
HTTP skin (`certification_endpoints.py`) was orphaned and auth-broken; that
skin is retired in Stage 4A. The engine is ARCHIVED FOR FUTURE REFERENCE.

**Recovery gate (R-9):** Evidence-backed certification may become viable
only after successful D7 (Governance & Provenance) delivery — a truthful
evidence source must exist to derive certification from. No simulator-fed
certification capability shall be recovered. Any recovered implementation
must derive "certified" states exclusively from recorded evidence, governed
determinations, and actual runtime results (CAND-0146-D1 D6).
