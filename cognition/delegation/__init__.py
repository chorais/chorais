"""
Delegation Boundary Package — Chorais ↔ Cognition (ADR-0092)

D-3 CAVEAT (tech-lead ruling, 2026-09-29):
    Although physically resident in Cognition, this package is conceptually a
    **Boundary Contract**, not a Cognition internal type.

Import direction (binding):

    Chorais runtime  -->  cognition.delegation                 # sanctioned
    Cognition        -->  chorais.* / chord.* (this package)   # prohibited

Re-exports the boundary-owned delegation contract family (see
``cognition/delegation/contracts.py`` for the authoritative module
docstring, ruling carriage and canonical-transport rules).
"""

from cognition.delegation.contracts import (
    ActorType,
    DelegationRequest,
    DelegationResponse,
)

__all__ = ["ActorType", "DelegationRequest", "DelegationResponse"]