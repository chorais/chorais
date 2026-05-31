import * as vscode from "vscode";
import { ChordDiagnostics } from "../diagnostics/diagnostics";
import { runForActiveDocument } from "./shared";

export function registerInspectScenaCommand(context: vscode.ExtensionContext, diagnostics: ChordDiagnostics): void {
  context.subscriptions.push(
    vscode.commands.registerCommand("chord.inspectScena", async () => {
      const outcome = await runForActiveDocument("Chord: Inspect Scena", (filePath) => [
        "inspect",
        "scena",
        filePath
      ]);
      if (outcome) {
        await diagnostics.refreshForDocument(outcome.uri);
      }
    })
  );
}