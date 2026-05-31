import * as vscode from "vscode";
import { HOVER_DOCS } from "./hover-data";

export function registerHoverProvider(context: vscode.ExtensionContext): void {
  const selector: vscode.DocumentSelector = [
    { language: "chord", scheme: "file" },
    { language: "chord-ir", scheme: "file" },
    { language: "chord-effective-ir", scheme: "file" }
  ];

  context.subscriptions.push(
    vscode.languages.registerHoverProvider(selector, {
      provideHover(document, position) {
        const range = document.getWordRangeAtPosition(position, /[A-Za-z_][\w-]*/);
        if (!range) {
          return undefined;
        }

        const token = document.getText(range).toLowerCase();
        const entry = HOVER_DOCS[token];
        if (!entry) {
          return undefined;
        }

        const docsBase = vscode.workspace.getConfiguration("chord").get<string>("docsSiteBase", "https://docs.chorais.dev");
        const link = `${docsBase}${entry.docsPath}`;

        const markdown = new vscode.MarkdownString(undefined, true);
        markdown.isTrusted = true;
        markdown.appendMarkdown(`**${token}**\n\n`);
        markdown.appendMarkdown(`${entry.summary}\n\n`);
        markdown.appendMarkdown(`[Open docs](${link})`);

        return new vscode.Hover(markdown, range);
      }
    })
  );
}