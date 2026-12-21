# Generated from /Users/calum.shaw-mackay/dev/chorais/chord/grammar/Chord.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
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


    # Visit a parse tree produced by ChordParser#profileField.
    def visitProfileField(self, ctx:ChordParser.ProfileFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#useProfileField.
    def visitUseProfileField(self, ctx:ChordParser.UseProfileFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#identityField.
    def visitIdentityField(self, ctx:ChordParser.IdentityFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#governanceField.
    def visitGovernanceField(self, ctx:ChordParser.GovernanceFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#behavioralField.
    def visitBehavioralField(self, ctx:ChordParser.BehavioralFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#lifecycleField.
    def visitLifecycleField(self, ctx:ChordParser.LifecycleFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#forensicsField.
    def visitForensicsField(self, ctx:ChordParser.ForensicsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#ethicsField.
    def visitEthicsField(self, ctx:ChordParser.EthicsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#compatibilityField.
    def visitCompatibilityField(self, ctx:ChordParser.CompatibilityFieldContext):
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


    # Visit a parse tree produced by ChordParser#metadataField.
    def visitMetadataField(self, ctx:ChordParser.MetadataFieldContext):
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


    # Visit a parse tree produced by ChordParser#personaDecl.
    def visitPersonaDecl(self, ctx:ChordParser.PersonaDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaBody.
    def visitPersonaBody(self, ctx:ChordParser.PersonaBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaSection.
    def visitPersonaSection(self, ctx:ChordParser.PersonaSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaInheritanceBody.
    def visitPersonaInheritanceBody(self, ctx:ChordParser.PersonaInheritanceBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaVisibilityBody.
    def visitPersonaVisibilityBody(self, ctx:ChordParser.PersonaVisibilityBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaImportsBody.
    def visitPersonaImportsBody(self, ctx:ChordParser.PersonaImportsBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaUsesBody.
    def visitPersonaUsesBody(self, ctx:ChordParser.PersonaUsesBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaOverridesBody.
    def visitPersonaOverridesBody(self, ctx:ChordParser.PersonaOverridesBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#personaCapabilitiesBody.
    def visitPersonaCapabilitiesBody(self, ctx:ChordParser.PersonaCapabilitiesBodyContext):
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


    # Visit a parse tree produced by ChordParser#chorusDecl.
    def visitChorusDecl(self, ctx:ChordParser.ChorusDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusBody.
    def visitChorusBody(self, ctx:ChordParser.ChorusBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusSection.
    def visitChorusSection(self, ctx:ChordParser.ChorusSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusAssembliesBlock.
    def visitChorusAssembliesBlock(self, ctx:ChordParser.ChorusAssembliesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusAssembliesList.
    def visitChorusAssembliesList(self, ctx:ChordParser.ChorusAssembliesListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusAssemblyEntry.
    def visitChorusAssemblyEntry(self, ctx:ChordParser.ChorusAssemblyEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusRoutingBlock.
    def visitChorusRoutingBlock(self, ctx:ChordParser.ChorusRoutingBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusProvidersBlock.
    def visitChorusProvidersBlock(self, ctx:ChordParser.ChorusProvidersBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusMemoryBlock.
    def visitChorusMemoryBlock(self, ctx:ChordParser.ChorusMemoryBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusSafetyBlock.
    def visitChorusSafetyBlock(self, ctx:ChordParser.ChorusSafetyBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusExecutionBlock.
    def visitChorusExecutionBlock(self, ctx:ChordParser.ChorusExecutionBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusUsesField.
    def visitChorusUsesField(self, ctx:ChordParser.ChorusUsesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusUseProfileField.
    def visitChorusUseProfileField(self, ctx:ChordParser.ChorusUseProfileFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusMetadataBlock.
    def visitChorusMetadataBlock(self, ctx:ChordParser.ChorusMetadataBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusGovernanceBlock.
    def visitChorusGovernanceBlock(self, ctx:ChordParser.ChorusGovernanceBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#chorusCompatibilityBlock.
    def visitChorusCompatibilityBlock(self, ctx:ChordParser.ChorusCompatibilityBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaDecl.
    def visitScenaDecl(self, ctx:ChordParser.ScenaDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaBody.
    def visitScenaBody(self, ctx:ChordParser.ScenaBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaSection.
    def visitScenaSection(self, ctx:ChordParser.ScenaSectionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageDecl.
    def visitScenaStageDecl(self, ctx:ChordParser.ScenaStageDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageTypeAnchor.
    def visitScenaStageTypeAnchor(self, ctx:ChordParser.ScenaStageTypeAnchorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaTypeAnchor.
    def visitScenaTypeAnchor(self, ctx:ChordParser.ScenaTypeAnchorContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageGovernance.
    def visitScenaStageGovernance(self, ctx:ChordParser.ScenaStageGovernanceContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#governanceName.
    def visitGovernanceName(self, ctx:ChordParser.GovernanceNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageQualifier.
    def visitScenaStageQualifier(self, ctx:ChordParser.ScenaStageQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaParallelQualifier.
    def visitScenaParallelQualifier(self, ctx:ChordParser.ScenaParallelQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#timeoutClause.
    def visitTimeoutClause(self, ctx:ChordParser.TimeoutClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#timeoutMode.
    def visitTimeoutMode(self, ctx:ChordParser.TimeoutModeContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStrategyQualifier.
    def visitScenaStrategyQualifier(self, ctx:ChordParser.ScenaStrategyQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaBarrierQualifier.
    def visitScenaBarrierQualifier(self, ctx:ChordParser.ScenaBarrierQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaDeterministicQualifier.
    def visitScenaDeterministicQualifier(self, ctx:ChordParser.ScenaDeterministicQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaWaitQualifier.
    def visitScenaWaitQualifier(self, ctx:ChordParser.ScenaWaitQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaAggregateQualifier.
    def visitScenaAggregateQualifier(self, ctx:ChordParser.ScenaAggregateQualifierContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageBody.
    def visitScenaStageBody(self, ctx:ChordParser.ScenaStageBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaStageItem.
    def visitScenaStageItem(self, ctx:ChordParser.ScenaStageItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaBindingStmt.
    def visitScenaBindingStmt(self, ctx:ChordParser.ScenaBindingStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaConditionalStmt.
    def visitScenaConditionalStmt(self, ctx:ChordParser.ScenaConditionalStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaBranchBlock.
    def visitScenaBranchBlock(self, ctx:ChordParser.ScenaBranchBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaBranchStmt.
    def visitScenaBranchStmt(self, ctx:ChordParser.ScenaBranchStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaForEachStmt.
    def visitScenaForEachStmt(self, ctx:ChordParser.ScenaForEachStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaForEachBody.
    def visitScenaForEachBody(self, ctx:ChordParser.ScenaForEachBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaForEachItem.
    def visitScenaForEachItem(self, ctx:ChordParser.ScenaForEachItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaAsBlock.
    def visitScenaAsBlock(self, ctx:ChordParser.ScenaAsBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaAsBody.
    def visitScenaAsBody(self, ctx:ChordParser.ScenaAsBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaWithBlock.
    def visitScenaWithBlock(self, ctx:ChordParser.ScenaWithBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaWithBody.
    def visitScenaWithBody(self, ctx:ChordParser.ScenaWithBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaInvocationStmt.
    def visitScenaInvocationStmt(self, ctx:ChordParser.ScenaInvocationStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaInvocationArgs.
    def visitScenaInvocationArgs(self, ctx:ChordParser.ScenaInvocationArgsContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaInvocationArg.
    def visitScenaInvocationArg(self, ctx:ChordParser.ScenaInvocationArgContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaTransitionStmt.
    def visitScenaTransitionStmt(self, ctx:ChordParser.ScenaTransitionStmtContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaResourcesBlock.
    def visitScenaResourcesBlock(self, ctx:ChordParser.ScenaResourcesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaResourceCategory.
    def visitScenaResourceCategory(self, ctx:ChordParser.ScenaResourceCategoryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaResourceCategoryName.
    def visitScenaResourceCategoryName(self, ctx:ChordParser.ScenaResourceCategoryNameContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaResourceEntry.
    def visitScenaResourceEntry(self, ctx:ChordParser.ScenaResourceEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaProvidersBlock.
    def visitScenaProvidersBlock(self, ctx:ChordParser.ScenaProvidersBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaProviderEntry.
    def visitScenaProviderEntry(self, ctx:ChordParser.ScenaProviderEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaMemoryBlock.
    def visitScenaMemoryBlock(self, ctx:ChordParser.ScenaMemoryBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaMemoryEntry.
    def visitScenaMemoryEntry(self, ctx:ChordParser.ScenaMemoryEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaSafetyBlock.
    def visitScenaSafetyBlock(self, ctx:ChordParser.ScenaSafetyBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaSafetyEntry.
    def visitScenaSafetyEntry(self, ctx:ChordParser.ScenaSafetyEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaIngressBlock.
    def visitScenaIngressBlock(self, ctx:ChordParser.ScenaIngressBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaIngressEntry.
    def visitScenaIngressEntry(self, ctx:ChordParser.ScenaIngressEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaIngressField.
    def visitScenaIngressField(self, ctx:ChordParser.ScenaIngressFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaAllowBlock.
    def visitScenaAllowBlock(self, ctx:ChordParser.ScenaAllowBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaDenyBlock.
    def visitScenaDenyBlock(self, ctx:ChordParser.ScenaDenyBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaArtifactPattern.
    def visitScenaArtifactPattern(self, ctx:ChordParser.ScenaArtifactPatternContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaPatternValue.
    def visitScenaPatternValue(self, ctx:ChordParser.ScenaPatternValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaRegistryBlock.
    def visitScenaRegistryBlock(self, ctx:ChordParser.ScenaRegistryBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaRegistryEntry.
    def visitScenaRegistryEntry(self, ctx:ChordParser.ScenaRegistryEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaRunBlock.
    def visitScenaRunBlock(self, ctx:ChordParser.ScenaRunBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaEntryStageField.
    def visitScenaEntryStageField(self, ctx:ChordParser.ScenaEntryStageFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaUsesField.
    def visitScenaUsesField(self, ctx:ChordParser.ScenaUsesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaMetadataBlock.
    def visitScenaMetadataBlock(self, ctx:ChordParser.ScenaMetadataBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaGovernanceBlock.
    def visitScenaGovernanceBlock(self, ctx:ChordParser.ScenaGovernanceBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaCompatibilityBlock.
    def visitScenaCompatibilityBlock(self, ctx:ChordParser.ScenaCompatibilityBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#scenaOutputsField.
    def visitScenaOutputsField(self, ctx:ChordParser.ScenaOutputsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionDecl.
    def visitExpansionDecl(self, ctx:ChordParser.ExpansionDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionCategory.
    def visitExpansionCategory(self, ctx:ChordParser.ExpansionCategoryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionBody.
    def visitExpansionBody(self, ctx:ChordParser.ExpansionBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionFieldList.
    def visitExpansionFieldList(self, ctx:ChordParser.ExpansionFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionField.
    def visitExpansionField(self, ctx:ChordParser.ExpansionFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionMapField.
    def visitExpansionMapField(self, ctx:ChordParser.ExpansionMapFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionUsesField.
    def visitExpansionUsesField(self, ctx:ChordParser.ExpansionUsesFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionUsesBlock.
    def visitExpansionUsesBlock(self, ctx:ChordParser.ExpansionUsesBlockContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expansionUseEntry.
    def visitExpansionUseEntry(self, ctx:ChordParser.ExpansionUseEntryContext):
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


    # Visit a parse tree produced by ChordParser#profileDecl.
    def visitProfileDecl(self, ctx:ChordParser.ProfileDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#profileBody.
    def visitProfileBody(self, ctx:ChordParser.ProfileBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#profileFieldList.
    def visitProfileFieldList(self, ctx:ChordParser.ProfileFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#profileFieldDecl.
    def visitProfileFieldDecl(self, ctx:ChordParser.ProfileFieldDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#profilePostureField.
    def visitProfilePostureField(self, ctx:ChordParser.ProfilePostureFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureDecl.
    def visitPostureDecl(self, ctx:ChordParser.PostureDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureBody.
    def visitPostureBody(self, ctx:ChordParser.PostureBodyContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureFieldList.
    def visitPostureFieldList(self, ctx:ChordParser.PostureFieldListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureFieldDecl.
    def visitPostureFieldDecl(self, ctx:ChordParser.PostureFieldDeclContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureRequiresField.
    def visitPostureRequiresField(self, ctx:ChordParser.PostureRequiresFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureForbidsField.
    def visitPostureForbidsField(self, ctx:ChordParser.PostureForbidsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureDefaultsField.
    def visitPostureDefaultsField(self, ctx:ChordParser.PostureDefaultsFieldContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#postureCompatibilityField.
    def visitPostureCompatibilityField(self, ctx:ChordParser.PostureCompatibilityFieldContext):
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


    # Visit a parse tree produced by ChordParser#usesEntry.
    def visitUsesEntry(self, ctx:ChordParser.UsesEntryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#predicateClause.
    def visitPredicateClause(self, ctx:ChordParser.PredicateClauseContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#policyClause.
    def visitPolicyClause(self, ctx:ChordParser.PolicyClauseContext):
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


    # Visit a parse tree produced by ChordParser#graphDirective.
    def visitGraphDirective(self, ctx:ChordParser.GraphDirectiveContext):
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


    # Visit a parse tree produced by ChordParser#genericBlockField.
    def visitGenericBlockField(self, ctx:ChordParser.GenericBlockFieldContext):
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


    # Visit a parse tree produced by ChordParser#valueList.
    def visitValueList(self, ctx:ChordParser.ValueListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#mapValue.
    def visitMapValue(self, ctx:ChordParser.MapValueContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#expression.
    def visitExpression(self, ctx:ChordParser.ExpressionContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#orExpr.
    def visitOrExpr(self, ctx:ChordParser.OrExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#andExpr.
    def visitAndExpr(self, ctx:ChordParser.AndExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#notExpr.
    def visitNotExpr(self, ctx:ChordParser.NotExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#comparison.
    def visitComparison(self, ctx:ChordParser.ComparisonContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#additive.
    def visitAdditive(self, ctx:ChordParser.AdditiveContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#primary.
    def visitPrimary(self, ctx:ChordParser.PrimaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#mapKey.
    def visitMapKey(self, ctx:ChordParser.MapKeyContext):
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


    # Visit a parse tree produced by ChordParser#referenceSuffix.
    def visitReferenceSuffix(self, ctx:ChordParser.ReferenceSuffixContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by ChordParser#version.
    def visitVersion(self, ctx:ChordParser.VersionContext):
        return self.visitChildren(ctx)



del ChordParser