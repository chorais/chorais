# Generated from Chord.g4 by ANTLR 4.9.2
from antlr4 import *
if __name__ is not None and "." in __name__:
    from .ChordParser import ChordParser
else:
    from ChordParser import ChordParser

# This class defines a complete generic visitor for a parse tree produced by ChordParser.

class ChordVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by ChordParser#chordFile.
    def visitChordFile(self, ctx:ChordParser.ChordFileContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#topLevelDecl.
    def visitTopLevelDecl(self, ctx:ChordParser.TopLevelDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaCognitionDecl.
    def visitPersonaCognitionDecl(self, ctx:ChordParser.PersonaCognitionDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaCognitionBody.
    def visitPersonaCognitionBody(self, ctx:ChordParser.PersonaCognitionBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaCognitionFieldList.
    def visitPersonaCognitionFieldList(self, ctx:ChordParser.PersonaCognitionFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaCognitionField.
    def visitPersonaCognitionField(self, ctx:ChordParser.PersonaCognitionFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#descriptionField.
    def visitDescriptionField(self, ctx:ChordParser.DescriptionFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#reasoningModalityField.
    def visitReasoningModalityField(self, ctx:ChordParser.ReasoningModalityFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#cognitivePrioritiesField.
    def visitCognitivePrioritiesField(self, ctx:ChordParser.CognitivePrioritiesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#weightingPreferencesField.
    def visitWeightingPreferencesField(self, ctx:ChordParser.WeightingPreferencesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#temperamentField.
    def visitTemperamentField(self, ctx:ChordParser.TemperamentFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#signatureHierarchyField.
    def visitSignatureHierarchyField(self, ctx:ChordParser.SignatureHierarchyFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#composabilityField.
    def visitComposabilityField(self, ctx:ChordParser.ComposabilityFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#weightsField.
    def visitWeightsField(self, ctx:ChordParser.WeightsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#inheritanceRulesField.
    def visitInheritanceRulesField(self, ctx:ChordParser.InheritanceRulesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#governanceBoundariesField.
    def visitGovernanceBoundariesField(self, ctx:ChordParser.GovernanceBoundariesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#interactionRightsField.
    def visitInteractionRightsField(self, ctx:ChordParser.InteractionRightsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#epistemicOperationsField.
    def visitEpistemicOperationsField(self, ctx:ChordParser.EpistemicOperationsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#consensusBehaviourField.
    def visitConsensusBehaviourField(self, ctx:ChordParser.ConsensusBehaviourFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#aggregationModesField.
    def visitAggregationModesField(self, ctx:ChordParser.AggregationModesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#quantitativeCapabilitiesField.
    def visitQuantitativeCapabilitiesField(self, ctx:ChordParser.QuantitativeCapabilitiesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#transformationRulesField.
    def visitTransformationRulesField(self, ctx:ChordParser.TransformationRulesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#authorityModelField.
    def visitAuthorityModelField(self, ctx:ChordParser.AuthorityModelFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#behaviourModesField.
    def visitBehaviourModesField(self, ctx:ChordParser.BehaviourModesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#signalsField.
    def visitSignalsField(self, ctx:ChordParser.SignalsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#hooksField.
    def visitHooksField(self, ctx:ChordParser.HooksFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#memoryField.
    def visitMemoryField(self, ctx:ChordParser.MemoryFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#metadataRequirementsField.
    def visitMetadataRequirementsField(self, ctx:ChordParser.MetadataRequirementsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#metadataPropagationField.
    def visitMetadataPropagationField(self, ctx:ChordParser.MetadataPropagationFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#ioSchemaField.
    def visitIoSchemaField(self, ctx:ChordParser.IoSchemaFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#ioMultiplicityField.
    def visitIoMultiplicityField(self, ctx:ChordParser.IoMultiplicityFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaConfigDecl.
    def visitPersonaConfigDecl(self, ctx:ChordParser.PersonaConfigDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaConfigBody.
    def visitPersonaConfigBody(self, ctx:ChordParser.PersonaConfigBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaConfigFieldList.
    def visitPersonaConfigFieldList(self, ctx:ChordParser.PersonaConfigFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaConfigField.
    def visitPersonaConfigField(self, ctx:ChordParser.PersonaConfigFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterCognitionDecl.
    def visitClusterCognitionDecl(self, ctx:ChordParser.ClusterCognitionDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterConfigDecl.
    def visitClusterConfigDecl(self, ctx:ChordParser.ClusterConfigDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterCognitionBody.
    def visitClusterCognitionBody(self, ctx:ChordParser.ClusterCognitionBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterConfigBody.
    def visitClusterConfigBody(self, ctx:ChordParser.ClusterConfigBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterFieldList.
    def visitClusterFieldList(self, ctx:ChordParser.ClusterFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#clusterField.
    def visitClusterField(self, ctx:ChordParser.ClusterFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyDecl.
    def visitAssemblyDecl(self, ctx:ChordParser.AssemblyDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyBody.
    def visitAssemblyBody(self, ctx:ChordParser.AssemblyBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyFieldList.
    def visitAssemblyFieldList(self, ctx:ChordParser.AssemblyFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyField.
    def visitAssemblyField(self, ctx:ChordParser.AssemblyFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyInputsField.
    def visitAssemblyInputsField(self, ctx:ChordParser.AssemblyInputsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyOutputsField.
    def visitAssemblyOutputsField(self, ctx:ChordParser.AssemblyOutputsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyUsesField.
    def visitAssemblyUsesField(self, ctx:ChordParser.AssemblyUsesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#usesBlock.
    def visitUsesBlock(self, ctx:ChordParser.UsesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyGraphField.
    def visitAssemblyGraphField(self, ctx:ChordParser.AssemblyGraphFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#graphBlock.
    def visitGraphBlock(self, ctx:ChordParser.GraphBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#graphEdge.
    def visitGraphEdge(self, ctx:ChordParser.GraphEdgeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyNodesField.
    def visitAssemblyNodesField(self, ctx:ChordParser.AssemblyNodesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodesBlock.
    def visitNodesBlock(self, ctx:ChordParser.NodesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeDecl.
    def visitNodeDecl(self, ctx:ChordParser.NodeDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeBody.
    def visitNodeBody(self, ctx:ChordParser.NodeBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeFieldList.
    def visitNodeFieldList(self, ctx:ChordParser.NodeFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeField.
    def visitNodeField(self, ctx:ChordParser.NodeFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeArgsField.
    def visitNodeArgsField(self, ctx:ChordParser.NodeArgsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeRoutingField.
    def visitNodeRoutingField(self, ctx:ChordParser.NodeRoutingFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeProvidersField.
    def visitNodeProvidersField(self, ctx:ChordParser.NodeProvidersFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeModelsField.
    def visitNodeModelsField(self, ctx:ChordParser.NodeModelsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeExecutionField.
    def visitNodeExecutionField(self, ctx:ChordParser.NodeExecutionFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nodeMemoryField.
    def visitNodeMemoryField(self, ctx:ChordParser.NodeMemoryFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#assemblyOverridesField.
    def visitAssemblyOverridesField(self, ctx:ChordParser.AssemblyOverridesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#overridesBlock.
    def visitOverridesBlock(self, ctx:ChordParser.OverridesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#overrideEntry.
    def visitOverrideEntry(self, ctx:ChordParser.OverrideEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#value.
    def visitValue(self, ctx:ChordParser.ValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#primitiveValue.
    def visitPrimitiveValue(self, ctx:ChordParser.PrimitiveValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#referenceValue.
    def visitReferenceValue(self, ctx:ChordParser.ReferenceValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#stringValue.
    def visitStringValue(self, ctx:ChordParser.StringValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#interpolatedString.
    def visitInterpolatedString(self, ctx:ChordParser.InterpolatedStringContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#interpolationContent.
    def visitInterpolationContent(self, ctx:ChordParser.InterpolationContentContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#interpolation.
    def visitInterpolation(self, ctx:ChordParser.InterpolationContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#formatSpec.
    def visitFormatSpec(self, ctx:ChordParser.FormatSpecContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#valueList.
    def visitValueList(self, ctx:ChordParser.ValueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#mapValue.
    def visitMapValue(self, ctx:ChordParser.MapValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#mapEntry.
    def visitMapEntry(self, ctx:ChordParser.MapEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#heredoc.
    def visitHeredoc(self, ctx:ChordParser.HeredocContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#nameWithVersion.
    def visitNameWithVersion(self, ctx:ChordParser.NameWithVersionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#name.
    def visitName(self, ctx:ChordParser.NameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#reference.
    def visitReference(self, ctx:ChordParser.ReferenceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#version.
    def visitVersion(self, ctx:ChordParser.VersionContext):
        return self.visitChildren(ctx)



del ChordParser