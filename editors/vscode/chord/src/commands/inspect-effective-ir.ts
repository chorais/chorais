import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerInspectEffectiveIrCommand(
  context: vscode.ExtensionContext,
  diagnostics: ChordDiagnostics
): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.inspectEffectiveIr", async () => {
      const outcome = await runForActiveDocument("Chord: Inspect EffectiveIR", (filePath) => [
        "inspect",
        "effective-ir",
        filePath
      ]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}