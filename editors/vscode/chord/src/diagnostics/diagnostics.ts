import * as vscode from "vscode";
import { runChordCli } from "../commands/shared";

interface ParsedDiagnostic {
  line: number;
  column: number;
  endLine?: number;
  endColumn?: number;
  severity: "error" | "warning" | "information";
  message: string;
  source?: string;
  code?: string;
}

function extractJsonPayload(text: string): unknown | undefined {
  const trimmed = text.trim();
  if (!trimmed) {
    return undefined;
  }

  const direct = tryParseJson(trimmed);
  if (direct !== undefined) {
    return direct;
  }

  const firstBrace = trimmed.indexOf("{");
  const lastBrace = trimmed.lastIndexOf("}");
  if (firstBrace >= 0 && lastBrace > firstBrace) {
    return tryParseJson(trimmed.slice(firstBrace, lastBrace + 1));
  }

  const firstBracket = trimmed.indexOf("[");
  const lastBracket = trimmed.lastIndexOf("]");
  if (firstBracket >= 0 && lastBracket > firstBracket) {
    return tryParseJson(trimmed.slice(firstBracket, lastBracket + 1));
  }

  return undefined;
}

function tryParseJson(text: string): unknown | undefined {
  try {
    return JSON.parse(text);
  } catch {
    return undefined;
  }
}

function parseDiagnosticsFromJson(payload: unknown): ParsedDiagnostic[] {
  if (!payload || typeof payload !== "object") {
    return [];
  }

  const root = payload as Record<string, unknown>;
  const directList = Array.isArray(root.diagnostics) ? root.diagnostics : [];

  const errors = Array.isArray(root.errors)
    ? root.errors.map((item) => ({ ...(item as Record<string, unknown>), severity: "error" }))
    : [];

  const warnings = Array.isArray(root.warnings)
    ? root.warnings.map((item) => ({ ...(item as Record<string, unknown>), severity: "warning" }))
    : [];

  const combined = [...directList, ...errors, ...warnings] as Record<string, unknown>[];

  return combined
    .map((item) => {
      const line = toInt(item.line, 1);
      const column = toInt(item.column, 1);
      const endLine = toInt(item.endLine, line);
      const endColumn = toInt(item.endColumn, column + 1);
      const severity = toSeverity(item.severity);
      const message = String(item.message ?? "Chord diagnostic");
      const source = item.source ? String(item.source) : "chord";
      const code = item.code ? String(item.code) : undefined;

      return {
        line,
        column,
        endLine,
        endColumn,
        severity,
        message,
        source,
        code
      } satisfies ParsedDiagnostic;
    })
    .filter((item) => item.message.trim().length > 0);
}

function toInt(value: unknown, fallback: number): number {
  const parsed = typeof value === "number" ? value : Number(value);
  if (Number.isFinite(parsed)) {
    return Math.max(1, Math.trunc(parsed));
  }
  return fallback;
}

function toSeverity(value: unknown): ParsedDiagnostic["severity"] {
  const raw = String(value ?? "error").toLowerCase();
  if (raw === "warning") {
    return "warning";
  }
  if (raw === "info" || raw === "information") {
    return "information";
  }
  return "error";
}

function parseDiagnosticsFromText(text: string): ParsedDiagnostic[] {
  const lines = text.split(/\r?\n/);
  const diagnostics: ParsedDiagnostic[] = [];

  const pattern = /:(\d+):(\d+):\s*(error|warning|information|info)\s*:?\s*(.+)$/i;

  for (const line of lines) {
    const match = line.match(pattern);
    if (!match) {
      continue;
    }

    diagnostics.push({
      line: Number(match[1]),
      column: Number(match[2]),
      endLine: Number(match[1]),
      endColumn: Number(match[2]) + 1,
      severity: toSeverity(match[3]),
      message: match[4],
      source: "chord"
    });
  }

  return diagnostics;
}

function toVsCodeDiagnostic(doc: vscode.TextDocument, item: ParsedDiagnostic): vscode.Diagnostic {
  const startLine = Math.max(0, item.line - 1);
  const startCol = Math.max(0, item.column - 1);
  const endLine = Math.max(startLine, (item.endLine ?? item.line) - 1);
  const endCol = Math.max(startCol + 1, (item.endColumn ?? item.column + 1) - 1);

  const range = new vscode.Range(startLine, startCol, endLine, endCol);

  const severity =
    item.severity === "warning"
      ? vscode.DiagnosticSeverity.Warning
      : item.severity === "information"
        ? vscode.DiagnosticSeverity.Information
        : vscode.DiagnosticSeverity.Error;

  const diagnostic = new vscode.Diagnostic(range, item.message, severity);
  diagnostic.source = item.source ?? "chord";
  diagnostic.code = item.code;
  return diagnostic;
}

export class ChordDiagnostics {
  private readonly collection: vscode.DiagnosticCollection;

  public constructor() {
    this.collection = vscode.languages.createDiagnosticCollection("chord");
  }

  public dispose(): void {
    this.collection.dispose();
  }

  public async refreshForDocument(uri: vscode.Uri): Promise<void> {
    const enabled = vscode.workspace.getConfiguration("chord").get<boolean>("enableDiagnostics", true);
    if (!enabled) {
      this.collection.delete(uri);
      return;
    }

    const doc = await vscode.workspace.openTextDocument(uri);
    const filePath = uri.fsPath;

    const explain = await runChordCli(["explain", filePath, "--json"], uri);
    const inspect = await runChordCli(["inspect", "ir", filePath, "--json"], uri);

    const jsonPayload = extractJsonPayload(explain.stdout) ?? extractJsonPayload(inspect.stdout);
    let parsed = parseDiagnosticsFromJson(jsonPayload);

    if (parsed.length === 0) {
      parsed = parseDiagnosticsFromText(`${explain.stderr}\n${explain.stdout}\n${inspect.stderr}`);
    }

    const vscDiagnostics = parsed.map((item) => toVsCodeDiagnostic(doc, item));
    this.collection.set(uri, vscDiagnostics);
  }
}