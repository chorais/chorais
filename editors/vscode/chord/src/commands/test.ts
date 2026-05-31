import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerTestCommand(context: vscode.ExtensionContext, diagnostics: ChordDiagnostics): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.test", async () => {
      const outcome = await runForActiveDocument("Chord: Test", (filePath) => ["test", filePath]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}