import * as vscode from "vscode";
import { registerExplainCommand } from "./commands/explain";
import { registerInspectEffectiveIrCommand } from "./commands/inspect-effective-ir";
import { registerInspectIrCommand } from "./commands/inspect-ir";
import { registerInspectScenaCommand } from "./commands/inspect-scena";
import { registerRunCommand } from "./commands/run";
import { registerTestCommand } from "./commands/test";
import { ChordDiagnostics } from "./diagnostics/diagnostics";
import { registerHoverProvider } from "./hover/hoverProvider";

export function activate(context: vscode.ExtensionContext): void {
  const diagnostics = new ChordDiagnostics();
  context.subscriptions.push({ dispose: () => diagnostics.dispose() });

  registerHoverProvider(context);

  registerRunCommand(context, diagnostics);
  registerTestCommand(context, diagnostics);
  registerExplainCommand(context, diagnostics);
  registerInspectScenaCommand(context, diagnostics);
  registerInspectIrCommand(context, diagnostics);
  registerInspectEffectiveIrCommand(context, diagnostics);

  context.subscriptions.push(
    vscode.workspace.onDidSaveTextDocument(async (document) => {
      if (!["chord", "chord-ir", "chord-effective-ir"].includes(document.languageId)) {
        return;
      }
      await diagnostics.refreshForDocument(document.uri);
    })
  );
}

export function deactivate(): void {
  // No background processes to stop in this scaffold.
}