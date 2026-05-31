/**
 * Placeholder client bootstrap for a future Chord language server.
 * This file intentionally does not start an LSP client yet.
 */

export interface PlaceholderClientConfig {
  serverModule: string;
  transport: "ipc" | "stdio";
}

export function getPlaceholderClientConfig(): PlaceholderClientConfig {
  return {
    serverModule: "./server",
    transport: "stdio"
  };
}