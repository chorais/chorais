import * as cp from "node:child_process";
import * as path from "node:path";
import * as vscode from "vscode";

export interface CommandResult {
  code: number | null;
  stdout: string;
  stderr: string;
}

let outputChannel: vscode.OutputChannel | undefined;

export function getOutputChannel(): vscode.OutputChannel {
  if (!outputChannel) {
    outputChannel = vscode.window.createOutputChannel("Chord CLI");
  }
  return outputChannel;
}

export function resolveActiveFileUri(): vscode.Uri | undefined {
  const editor = vscode.window.activeTextEditor;
  if (!editor) {
    return undefined;
  }
  return editor.document.uri;
}

function workspaceCwd(uri: vscode.Uri | undefined): string | undefined {
  if (uri) {
    const folder = vscode.workspace.getWorkspaceFolder(uri);
    if (folder) {
      return folder.uri.fsPath;
    }
    return path.dirname(uri.fsPath);
  }

  const first = vscode.workspace.workspaceFolders?.[0];
  return first?.uri.fsPath;
}

export async function runChordCli(args: string[], uri?: vscode.Uri): Promise<CommandResult> {
  const cfg = vscode.workspace.getConfiguration("chord");
  const cliPath = cfg.get<string>("cliPath", "chord");
  const cwd = workspaceCwd(uri);

  return new Promise((resolve) => {
    const child = cp.spawn(cliPath, args, {
      cwd,
      stdio: ["ignore", "pipe", "pipe"]
    });

    let stdout = "";
    let stderr = "";

    child.stdout.on("data", (chunk: Buffer | string) => {
      stdout += chunk.toString();
    });

    child.stderr.on("data", (chunk: Buffer | string) => {
      stderr += chunk.toString();
    });

    child.on("close", (code) => {
      resolve({ code, stdout, stderr });
    });

    child.on("error", (err) => {
      resolve({
        code: 1,
        stdout,
        stderr: `${stderr}\n${String(err)}`
      });
    });
  });
}

export function showResult(label: string, args: string[], result: CommandResult): void {
  const out = getOutputChannel();
  out.appendLine(`$ chord ${args.join(" ")}`);
  out.appendLine(`command: ${label}`);
  out.appendLine(`exit code: ${String(result.code)}`);
  if (result.stdout.trim()) {
    out.appendLine("--- stdout ---");
    out.appendLine(result.stdout.trimEnd());
  }
  if (result.stderr.trim()) {
    out.appendLine("--- stderr ---");
    out.appendLine(result.stderr.trimEnd());
  }
  out.appendLine("");
  out.show(true);
}

export async function runForActiveDocument(
  label: string,
  argsFromFile: (filePath: string) => string[]
): Promise<{ uri: vscode.Uri; result: CommandResult } | undefined> {
  const uri = resolveActiveFileUri();
  if (!uri) {
    void vscode.window.showWarningMessage("No active file is open.");
    return undefined;
  }

  const args = argsFromFile(uri.fsPath);
  const result = await runChordCli(args, uri);
  showResult(label, args, result);

  if (result.code !== 0) {
    void vscode.window.showErrorMessage(`${label} failed. See Chord CLI output channel.`);
  }

  return { uri, result };
}