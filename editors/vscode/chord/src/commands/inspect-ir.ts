import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerInspectIrCommand(context: vscode.ExtensionContext, diagnostics: ChordDiagnostics): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.inspectIr", async () => {
      const outcome = await runForActiveDocument("Chord: Inspect IR", (filePath) => ["inspect", "ir", filePath]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}