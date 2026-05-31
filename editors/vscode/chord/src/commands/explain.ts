import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerExplainCommand(context: vscode.ExtensionContext, diagnostics: ChordDiagnostics): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.explain", async () => {
      const outcome = await runForActiveDocument("Chord: Explain", (filePath) => ["explain", filePath]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}