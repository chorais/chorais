import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerRunCommand(context: vscode.ExtensionContext, diagnostics: ChordDiagnostics): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.run", async () => {
      const outcome = await runForActiveDocument("Chord: Run", (filePath) => ["run", filePath]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}