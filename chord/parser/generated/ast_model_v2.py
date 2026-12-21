"""Generated AST model from spec/chord.ebnf. Do not edit manually."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

SPEC_SHA256 = "6361000fbdb8bd7fc7c0ba50ca83f75ba0e4fdff2d3045eaf75665e154d7a366"

@dataclass(frozen=True, slots=True)
class ProductionNode:
    production: str
    value: Any

@dataclass(frozen=True, slots=True)
class ChordFileAstNode(ProductionNode):
    production: str = "ChordFile"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TopLevelDeclAstNode(ProductionNode):
    production: str = "TopLevelDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class IdentifierAstNode(ProductionNode):
    production: str = "Identifier"
    value: Any = None

@dataclass(frozen=True, slots=True)
class LetterAstNode(ProductionNode):
    production: str = "Letter"
    value: Any = None

@dataclass(frozen=True, slots=True)
class DigitAstNode(ProductionNode):
    production: str = "Digit"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NameAstNode(ProductionNode):
    production: str = "Name"
    value: Any = None

@dataclass(frozen=True, slots=True)
class VersionAstNode(ProductionNode):
    production: str = "Version"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NameWithVersionAstNode(ProductionNode):
    production: str = "NameWithVersion"
    value: Any = None

@dataclass(frozen=True, slots=True)
class KeyWordAstNode(ProductionNode):
    production: str = "KeyWord"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ReferencePartAstNode(ProductionNode):
    production: str = "ReferencePart"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ReferenceAstNode(ProductionNode):
    production: str = "Reference"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ReferenceSuffixAstNode(ProductionNode):
    production: str = "ReferenceSuffix"
    value: Any = None

@dataclass(frozen=True, slots=True)
class IndexLiteralAstNode(ProductionNode):
    production: str = "IndexLiteral"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExpressionAstNode(ProductionNode):
    production: str = "Expression"
    value: Any = None

@dataclass(frozen=True, slots=True)
class OrExprAstNode(ProductionNode):
    production: str = "OrExpr"
    value: Any = None

@dataclass(frozen=True, slots=True)
class AndExprAstNode(ProductionNode):
    production: str = "AndExpr"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NotExprAstNode(ProductionNode):
    production: str = "NotExpr"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ComparisonExprAstNode(ProductionNode):
    production: str = "ComparisonExpr"
    value: Any = None

@dataclass(frozen=True, slots=True)
class StringLiteralAstNode(ProductionNode):
    production: str = "StringLiteral"
    value: Any = None

@dataclass(frozen=True, slots=True)
class StringCharAstNode(ProductionNode):
    production: str = "StringChar"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NumberLiteralAstNode(ProductionNode):
    production: str = "NumberLiteral"
    value: Any = None

@dataclass(frozen=True, slots=True)
class SignAstNode(ProductionNode):
    production: str = "Sign"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExponentAstNode(ProductionNode):
    production: str = "Exponent"
    value: Any = None

@dataclass(frozen=True, slots=True)
class BooleanLiteralAstNode(ProductionNode):
    production: str = "BooleanLiteral"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NullLiteralAstNode(ProductionNode):
    production: str = "NullLiteral"
    value: Any = None

@dataclass(frozen=True, slots=True)
class CommentAstNode(ProductionNode):
    production: str = "Comment"
    value: Any = None

@dataclass(frozen=True, slots=True)
class WhitespaceAstNode(ProductionNode):
    production: str = "Whitespace"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NewlineAstNode(ProductionNode):
    production: str = "Newline"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ANY_CHARAstNode(ProductionNode):
    production: str = "ANY_CHAR"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ValueAstNode(ProductionNode):
    production: str = "Value"
    value: Any = None

@dataclass(frozen=True, slots=True)
class PrimitiveValueAstNode(ProductionNode):
    production: str = "PrimitiveValue"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ReferenceValueAstNode(ProductionNode):
    production: str = "ReferenceValue"
    value: Any = None

@dataclass(frozen=True, slots=True)
class StringValueAstNode(ProductionNode):
    production: str = "StringValue"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ListAstNode(ProductionNode):
    production: str = "List"
    value: Any = None

@dataclass(frozen=True, slots=True)
class MapAstNode(ProductionNode):
    production: str = "Map"
    value: Any = None

@dataclass(frozen=True, slots=True)
class MapEntryAstNode(ProductionNode):
    production: str = "MapEntry"
    value: Any = None

@dataclass(frozen=True, slots=True)
class HeredocAstNode(ProductionNode):
    production: str = "Heredoc"
    value: Any = None

@dataclass(frozen=True, slots=True)
class HeredocHeaderAstNode(ProductionNode):
    production: str = "HeredocHeader"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TerminatorIdAstNode(ProductionNode):
    production: str = "TerminatorId"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TagStartAstNode(ProductionNode):
    production: str = "TagStart"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TagCharAstNode(ProductionNode):
    production: str = "TagChar"
    value: Any = None

@dataclass(frozen=True, slots=True)
class UpperLetterAstNode(ProductionNode):
    production: str = "UpperLetter"
    value: Any = None

@dataclass(frozen=True, slots=True)
class HeredocBodyAstNode(ProductionNode):
    production: str = "HeredocBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class HeredocLineAstNode(ProductionNode):
    production: str = "HeredocLine"
    value: Any = None

@dataclass(frozen=True, slots=True)
class DescriptionFieldAstNode(ProductionNode):
    production: str = "DescriptionField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ProfileFieldAstNode(ProductionNode):
    production: str = "ProfileField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class UseProfileFieldAstNode(ProductionNode):
    production: str = "UseProfileField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class IdentityFieldAstNode(ProductionNode):
    production: str = "IdentityField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class GovernanceFieldAstNode(ProductionNode):
    production: str = "GovernanceField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class BehavioralFieldAstNode(ProductionNode):
    production: str = "BehavioralField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class LifecycleFieldAstNode(ProductionNode):
    production: str = "LifecycleField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ForensicsFieldAstNode(ProductionNode):
    production: str = "ForensicsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class EthicsFieldAstNode(ProductionNode):
    production: str = "EthicsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TemperamentFieldAstNode(ProductionNode):
    production: str = "TemperamentField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class WeightsFieldAstNode(ProductionNode):
    production: str = "WeightsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class SignalsFieldAstNode(ProductionNode):
    production: str = "SignalsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class HooksFieldAstNode(ProductionNode):
    production: str = "HooksField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class MemoryFieldAstNode(ProductionNode):
    production: str = "MemoryField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class IoSchemaFieldAstNode(ProductionNode):
    production: str = "IoSchemaField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class MetadataFieldAstNode(ProductionNode):
    production: str = "MetadataField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ClusterFieldListAstNode(ProductionNode):
    production: str = "ClusterFieldList"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ClusterFieldAstNode(ProductionNode):
    production: str = "ClusterField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ChorusDeclAstNode(ProductionNode):
    production: str = "ChorusDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ChorusBodyAstNode(ProductionNode):
    production: str = "ChorusBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ChorusSectionAstNode(ProductionNode):
    production: str = "ChorusSection"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ChorusUsesFieldAstNode(ProductionNode):
    production: str = "ChorusUsesField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaDeclAstNode(ProductionNode):
    production: str = "ScenaDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaBodyAstNode(ProductionNode):
    production: str = "ScenaBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaSectionAstNode(ProductionNode):
    production: str = "ScenaSection"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaStageDeclAstNode(ProductionNode):
    production: str = "ScenaStageDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaTypeAnchorAstNode(ProductionNode):
    production: str = "ScenaTypeAnchor"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaStageTypeAnchorAstNode(ProductionNode):
    production: str = "ScenaStageTypeAnchor"
    value: Any = None

@dataclass(frozen=True, slots=True)
class GovernanceNameAstNode(ProductionNode):
    production: str = "GovernanceName"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TimeoutClauseAstNode(ProductionNode):
    production: str = "TimeoutClause"
    value: Any = None

@dataclass(frozen=True, slots=True)
class DurationAstNode(ProductionNode):
    production: str = "Duration"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TimeUnitAstNode(ProductionNode):
    production: str = "TimeUnit"
    value: Any = None

@dataclass(frozen=True, slots=True)
class TimeoutModeAstNode(ProductionNode):
    production: str = "TimeoutMode"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaStageBodyAstNode(ProductionNode):
    production: str = "ScenaStageBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaStageItemAstNode(ProductionNode):
    production: str = "ScenaStageItem"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaForEachStmtAstNode(ProductionNode):
    production: str = "ScenaForEachStmt"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaForEachBodyAstNode(ProductionNode):
    production: str = "ScenaForEachBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaForEachItemAstNode(ProductionNode):
    production: str = "ScenaForEachItem"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaBindingStmtAstNode(ProductionNode):
    production: str = "ScenaBindingStmt"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaBranchBlockAstNode(ProductionNode):
    production: str = "ScenaBranchBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaBranchStmtAstNode(ProductionNode):
    production: str = "ScenaBranchStmt"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaAsBlockAstNode(ProductionNode):
    production: str = "ScenaAsBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaAsBodyAstNode(ProductionNode):
    production: str = "ScenaAsBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaWithBlockAstNode(ProductionNode):
    production: str = "ScenaWithBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaWithBodyAstNode(ProductionNode):
    production: str = "ScenaWithBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaMemoryBlockAstNode(ProductionNode):
    production: str = "ScenaMemoryBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaMemoryEntryAstNode(ProductionNode):
    production: str = "ScenaMemoryEntry"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaSafetyBlockAstNode(ProductionNode):
    production: str = "ScenaSafetyBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaSafetyEntryAstNode(ProductionNode):
    production: str = "ScenaSafetyEntry"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaAllowBlockAstNode(ProductionNode):
    production: str = "ScenaAllowBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaDenyBlockAstNode(ProductionNode):
    production: str = "ScenaDenyBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaRunBlockAstNode(ProductionNode):
    production: str = "ScenaRunBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ScenaUsesFieldAstNode(ProductionNode):
    production: str = "ScenaUsesField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExpansionDeclAstNode(ProductionNode):
    production: str = "ExpansionDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExpansionCategoryAstNode(ProductionNode):
    production: str = "ExpansionCategory"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExpansionBodyAstNode(ProductionNode):
    production: str = "ExpansionBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ExpansionFieldAstNode(ProductionNode):
    production: str = "ExpansionField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class AssemblyDeclAstNode(ProductionNode):
    production: str = "AssemblyDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class AssemblyBodyAstNode(ProductionNode):
    production: str = "AssemblyBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class AssemblyFieldAstNode(ProductionNode):
    production: str = "AssemblyField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ProfileDeclAstNode(ProductionNode):
    production: str = "ProfileDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ProfileBodyAstNode(ProductionNode):
    production: str = "ProfileBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ProfileFieldListAstNode(ProductionNode):
    production: str = "ProfileFieldList"
    value: Any = None

@dataclass(frozen=True, slots=True)
class ProfileFieldDeclAstNode(ProductionNode):
    production: str = "ProfileFieldDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class PostureDeclAstNode(ProductionNode):
    production: str = "PostureDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class PostureBodyAstNode(ProductionNode):
    production: str = "PostureBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class PostureFieldListAstNode(ProductionNode):
    production: str = "PostureFieldList"
    value: Any = None

@dataclass(frozen=True, slots=True)
class PostureFieldDeclAstNode(ProductionNode):
    production: str = "PostureFieldDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class UsesBlockAstNode(ProductionNode):
    production: str = "UsesBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class UsesEntryAstNode(ProductionNode):
    production: str = "UsesEntry"
    value: Any = None

@dataclass(frozen=True, slots=True)
class UsesPolicyClauseAstNode(ProductionNode):
    production: str = "UsesPolicyClause"
    value: Any = None

@dataclass(frozen=True, slots=True)
class GraphBlockAstNode(ProductionNode):
    production: str = "GraphBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class EdgeEndpointAstNode(ProductionNode):
    production: str = "EdgeEndpoint"
    value: Any = None

@dataclass(frozen=True, slots=True)
class GraphEdgeAstNode(ProductionNode):
    production: str = "GraphEdge"
    value: Any = None

@dataclass(frozen=True, slots=True)
class GraphDirectiveAstNode(ProductionNode):
    production: str = "GraphDirective"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodesBlockAstNode(ProductionNode):
    production: str = "NodesBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeDeclAstNode(ProductionNode):
    production: str = "NodeDecl"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeBodyAstNode(ProductionNode):
    production: str = "NodeBody"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeFieldListAstNode(ProductionNode):
    production: str = "NodeFieldList"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeFieldAstNode(ProductionNode):
    production: str = "NodeField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeArgsFieldAstNode(ProductionNode):
    production: str = "NodeArgsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeRoutingFieldAstNode(ProductionNode):
    production: str = "NodeRoutingField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeModelsFieldAstNode(ProductionNode):
    production: str = "NodeModelsField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class NodeMemoryFieldAstNode(ProductionNode):
    production: str = "NodeMemoryField"
    value: Any = None

@dataclass(frozen=True, slots=True)
class OverridesBlockAstNode(ProductionNode):
    production: str = "OverridesBlock"
    value: Any = None

@dataclass(frozen=True, slots=True)
class OverrideEntryAstNode(ProductionNode):
    production: str = "OverrideEntry"
    value: Any = None

PRODUCTION_INDEX = {
    "ChordFile": ChordFileAstNode,
    "TopLevelDecl": TopLevelDeclAstNode,
    "Identifier": IdentifierAstNode,
    "Letter": LetterAstNode,
    "Digit": DigitAstNode,
    "Name": NameAstNode,
    "Version": VersionAstNode,
    "NameWithVersion": NameWithVersionAstNode,
    "KeyWord": KeyWordAstNode,
    "ReferencePart": ReferencePartAstNode,
    "Reference": ReferenceAstNode,
    "ReferenceSuffix": ReferenceSuffixAstNode,
    "IndexLiteral": IndexLiteralAstNode,
    "Expression": ExpressionAstNode,
    "OrExpr": OrExprAstNode,
    "AndExpr": AndExprAstNode,
    "NotExpr": NotExprAstNode,
    "ComparisonExpr": ComparisonExprAstNode,
    "StringLiteral": StringLiteralAstNode,
    "StringChar": StringCharAstNode,
    "NumberLiteral": NumberLiteralAstNode,
    "Sign": SignAstNode,
    "Exponent": ExponentAstNode,
    "BooleanLiteral": BooleanLiteralAstNode,
    "NullLiteral": NullLiteralAstNode,
    "Comment": CommentAstNode,
    "Whitespace": WhitespaceAstNode,
    "Newline": NewlineAstNode,
    "ANY_CHAR": ANY_CHARAstNode,
    "Value": ValueAstNode,
    "PrimitiveValue": PrimitiveValueAstNode,
    "ReferenceValue": ReferenceValueAstNode,
    "StringValue": StringValueAstNode,
    "List": ListAstNode,
    "Map": MapAstNode,
    "MapEntry": MapEntryAstNode,
    "Heredoc": HeredocAstNode,
    "HeredocHeader": HeredocHeaderAstNode,
    "TerminatorId": TerminatorIdAstNode,
    "TagStart": TagStartAstNode,
    "TagChar": TagCharAstNode,
    "UpperLetter": UpperLetterAstNode,
    "HeredocBody": HeredocBodyAstNode,
    "HeredocLine": HeredocLineAstNode,
    "DescriptionField": DescriptionFieldAstNode,
    "ProfileField": ProfileFieldAstNode,
    "UseProfileField": UseProfileFieldAstNode,
    "IdentityField": IdentityFieldAstNode,
    "GovernanceField": GovernanceFieldAstNode,
    "BehavioralField": BehavioralFieldAstNode,
    "LifecycleField": LifecycleFieldAstNode,
    "ForensicsField": ForensicsFieldAstNode,
    "EthicsField": EthicsFieldAstNode,
    "TemperamentField": TemperamentFieldAstNode,
    "WeightsField": WeightsFieldAstNode,
    "SignalsField": SignalsFieldAstNode,
    "HooksField": HooksFieldAstNode,
    "MemoryField": MemoryFieldAstNode,
    "IoSchemaField": IoSchemaFieldAstNode,
    "MetadataField": MetadataFieldAstNode,
    "ClusterFieldList": ClusterFieldListAstNode,
    "ClusterField": ClusterFieldAstNode,
    "ChorusDecl": ChorusDeclAstNode,
    "ChorusBody": ChorusBodyAstNode,
    "ChorusSection": ChorusSectionAstNode,
    "ChorusUsesField": ChorusUsesFieldAstNode,
    "ScenaDecl": ScenaDeclAstNode,
    "ScenaBody": ScenaBodyAstNode,
    "ScenaSection": ScenaSectionAstNode,
    "ScenaStageDecl": ScenaStageDeclAstNode,
    "ScenaTypeAnchor": ScenaTypeAnchorAstNode,
    "ScenaStageTypeAnchor": ScenaStageTypeAnchorAstNode,
    "GovernanceName": GovernanceNameAstNode,
    "TimeoutClause": TimeoutClauseAstNode,
    "Duration": DurationAstNode,
    "TimeUnit": TimeUnitAstNode,
    "TimeoutMode": TimeoutModeAstNode,
    "ScenaStageBody": ScenaStageBodyAstNode,
    "ScenaStageItem": ScenaStageItemAstNode,
    "ScenaForEachStmt": ScenaForEachStmtAstNode,
    "ScenaForEachBody": ScenaForEachBodyAstNode,
    "ScenaForEachItem": ScenaForEachItemAstNode,
    "ScenaBindingStmt": ScenaBindingStmtAstNode,
    "ScenaBranchBlock": ScenaBranchBlockAstNode,
    "ScenaBranchStmt": ScenaBranchStmtAstNode,
    "ScenaAsBlock": ScenaAsBlockAstNode,
    "ScenaAsBody": ScenaAsBodyAstNode,
    "ScenaWithBlock": ScenaWithBlockAstNode,
    "ScenaWithBody": ScenaWithBodyAstNode,
    "ScenaMemoryBlock": ScenaMemoryBlockAstNode,
    "ScenaMemoryEntry": ScenaMemoryEntryAstNode,
    "ScenaSafetyBlock": ScenaSafetyBlockAstNode,
    "ScenaSafetyEntry": ScenaSafetyEntryAstNode,
    "ScenaAllowBlock": ScenaAllowBlockAstNode,
    "ScenaDenyBlock": ScenaDenyBlockAstNode,
    "ScenaRunBlock": ScenaRunBlockAstNode,
    "ScenaUsesField": ScenaUsesFieldAstNode,
    "ExpansionDecl": ExpansionDeclAstNode,
    "ExpansionCategory": ExpansionCategoryAstNode,
    "ExpansionBody": ExpansionBodyAstNode,
    "ExpansionField": ExpansionFieldAstNode,
    "AssemblyDecl": AssemblyDeclAstNode,
    "AssemblyBody": AssemblyBodyAstNode,
    "AssemblyField": AssemblyFieldAstNode,
    "ProfileDecl": ProfileDeclAstNode,
    "ProfileBody": ProfileBodyAstNode,
    "ProfileFieldList": ProfileFieldListAstNode,
    "ProfileFieldDecl": ProfileFieldDeclAstNode,
    "PostureDecl": PostureDeclAstNode,
    "PostureBody": PostureBodyAstNode,
    "PostureFieldList": PostureFieldListAstNode,
    "PostureFieldDecl": PostureFieldDeclAstNode,
    "UsesBlock": UsesBlockAstNode,
    "UsesEntry": UsesEntryAstNode,
    "UsesPolicyClause": UsesPolicyClauseAstNode,
    "GraphBlock": GraphBlockAstNode,
    "EdgeEndpoint": EdgeEndpointAstNode,
    "GraphEdge": GraphEdgeAstNode,
    "GraphDirective": GraphDirectiveAstNode,
    "NodesBlock": NodesBlockAstNode,
    "NodeDecl": NodeDeclAstNode,
    "NodeBody": NodeBodyAstNode,
    "NodeFieldList": NodeFieldListAstNode,
    "NodeField": NodeFieldAstNode,
    "NodeArgsField": NodeArgsFieldAstNode,
    "NodeRoutingField": NodeRoutingFieldAstNode,
    "NodeModelsField": NodeModelsFieldAstNode,
    "NodeMemoryField": NodeMemoryFieldAstNode,
    "OverridesBlock": OverridesBlockAstNode,
    "OverrideEntry": OverrideEntryAstNode,
}

def make_node(production: str, value: Any = None) -> ProductionNode:
    cls = PRODUCTION_INDEX[production]
    return cls(value=value)

