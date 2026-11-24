<script lang="ts">
  // Registry Inspector — the Presence Providers surface now enquires about the
  // registry exactly as `chorais registry inspect` does, against the proxied
  // Sutarti instance. Read-only: this surface inspects, it never mutates.
  //
  // The backend endpoint (`/api/registry/inspect`) replicates the CLI result
  // verbatim (registry_type, total_entries, summary, entries_by_namespace), so
  // what is shown here is the same merged registry view (stdlib + workspace +
  // plugins) the CLI would print from the same workspace root.
  import { onMount } from 'svelte';

  interface RegistryEntry {
    key: string;
    category: string;
    namespace: string;
    type_name: string;
    version: string;
    governance_posture: string;
    provenance_hash: string;
    metadata: Record<string, unknown>;
  }

  interface RegistrySummary {
    total_entries: number;
    by_namespace: Record<string, number>;
    by_category: Record<string, number>;
    by_type: Record<string, number>;
  }

  interface InspectResult {
    registry_type: string;
    total_entries: number;
    summary: RegistrySummary;
    entries_by_namespace: Record<string, RegistryEntry[]>;
    timestamp: string;
  }

  let result: InspectResult | null = null;
  let loading = true;
  let errorMessage: string | null = null;

  const NAMESPACE_ORDER = ['stdlib', 'workspace', 'plugins'] as const;

  onMount(async () => {
    try {
      const response = await fetch('/api/registry/inspect', { credentials: 'include' });
      if (!response.ok) {
        const detail = await response.text();
        throw new Error(`Registry inspect failed (${response.status}): ${detail}`);
      }
      result = (await response.json()) as InspectResult;
    } catch (err) {
      errorMessage = err instanceof Error ? err.message : 'Failed to load registry';
    } finally {
      loading = false;
    }
  });

  $: namespaces = result
    ? NAMESPACE_ORDER.filter((ns) => (result!.entries_by_namespace[ns]?.length ?? 0) > 0).map(
        (ns) => [ns, sortedEntries(result!.entries_by_namespace[ns])] as const
      )
    : [];

  function sortedEntries(entries: RegistryEntry[] | undefined): RegistryEntry[] {
    return [...(entries ?? [])].sort((a, b) => a.key.localeCompare(b.key));
  }

  function summaryEntries(summary: RegistrySummary | undefined): Array<[string, number]> {
    if (!summary) return [];
    return [...Object.entries(summary.by_namespace), ...Object.entries(summary.by_category)];
  }
</script>

<div class="registry-page">
  <div class="page-header">
    <h1>Registry Inspector</h1>
    <p class="tagline">
      Read-only view of the merged Chorais registry — the same inspection
      <code>chorais registry inspect</code> performs against this workspace.
    </p>
  </div>

  {#if loading}
    <div class="inspect-panel">
      <div class="loading">Inspecting registry…</div>
    </div>
  {:else if errorMessage}
    <div class="inspect-panel failure-panel">
      <strong>Registry inspection failed.</strong>
      <span>{errorMessage}</span>
    </div>
  {:else if result}
    <div class="summary-panel">
      <div class="stat-block">
        <span class="stat-label">Entries</span>
        <span class="stat-value">{result.total_entries}</span>
      </div>
      {#each summaryEntries(result.summary) as [label, count] (label)}
        <div class="stat-block">
          <span class="stat-label">{label.replace('_', ' ')}</span>
          <span class="stat-value">{count}</span>
        </div>
      {/each}
      <div class="stat-block">
        <span class="stat-label">Registry type</span>
        <span class="stat-value type-value">{result.registry_type}</span>
      </div>
    </div>

    {#each namespaces as [namespace, entries] (namespace)}
      <div class="inspect-panel">
        <div class="namespace-header">
          <h2>{namespace}</h2>
          <span class="namespace-count">{entries.length} entries</span>
        </div>
        <div class="entries-scroll">
          <table class="entries-table">
            <thead>
              <tr>
                <th>Key</th>
                <th>Category</th>
                <th>Type</th>
                <th>Version</th>
                <th>Governance</th>
                <th>Provenance</th>
              </tr>
            </thead>
            <tbody>
              {#each entries as entry (entry.key)}
                <tr>
                  <td class="entry-key">{entry.key}</td>
                  <td>{entry.category}</td>
                  <td>{entry.type_name}</td>
                  <td class="mono">{entry.version || '—'}</td>
                  <td>
                    <span class="posture-badge" class:canonical={entry.governance_posture === 'canonical'}>
                      {entry.governance_posture}
                    </span>
                  </td>
                  <td class="mono provenance">{entry.provenance_hash || '—'}</td>
                </tr>
              {/each}
            </tbody>
          </table>
        </div>
      </div>
    {/each}
  {/if}
</div>

<style lang="scss">
  .registry-page {
    max-width: 1100px;
    margin: 0 auto;
  }

  .page-header {
    margin-bottom: $spacing-xl;

    h1 {
      font-family: $font-family-display;
      color: $color-heading;
      font-size: 1.75rem;
      margin-bottom: $spacing-sm;
    }

    .tagline {
      color: $color-text-muted;
      font-size: 0.9rem;
      max-width: 60ch;

      code {
        font-family: $font-family-mono;
        font-size: 0.85em;
      }
    }
  }

  .inspect-panel,
  .summary-panel {
    background: $color-surface;
    backdrop-filter: blur(20px);
    border: 1px solid $color-border;
    border-radius: $radius-xl;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
  }

  .loading {
    color: $color-text-muted;
    font-family: $font-family-mono;
    font-size: 0.85rem;
  }

  .failure-panel {
    border-color: rgba(255, 91, 110, 0.4);

    strong {
      display: block;
      color: $color-danger;
      margin-bottom: $spacing-xs;
    }

    span {
      font-family: $font-family-mono;
      font-size: 0.8rem;
      color: $color-text-muted;
      word-break: break-all;
    }
  }

  .summary-panel {
    display: flex;
    flex-wrap: wrap;
    gap: $spacing-lg;
  }

  .stat-block {
    display: flex;
    flex-direction: column;
    gap: $spacing-xs;
    min-width: 6rem;

    .stat-label {
      font-family: $font-family-mono;
      font-size: 0.7rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: $color-text-muted;
    }

    .stat-value {
      font-family: $font-family-display;
      font-size: 1.4rem;
      color: $color-interactive;
    }

    .type-value {
      font-size: 1rem;
      padding-top: 0.35rem;
    }
  }

  .namespace-header {
    display: flex;
    align-items: baseline;
    justify-content: space-between;
    margin-bottom: $spacing-md;

    h2 {
      font-family: $font-family-display;
      color: $color-heading;
      font-size: 1.1rem;
    }

    .namespace-count {
      font-family: $font-family-mono;
      font-size: 0.75rem;
      color: $color-text-muted;
    }
  }

  .entries-scroll {
    max-height: 26rem;
    overflow-y: auto;
    border: 1px solid $color-border;
    border-radius: $radius-md;
  }

  .entries-table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.85rem;

    th {
      position: sticky;
      top: 0;
      background: $color-background-alt;
      font-family: $font-family-mono;
      font-size: 0.7rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: $color-text-muted;
      text-align: left;
      padding: $spacing-sm $spacing-md;
      border-bottom: 1px solid $color-border;
    }

    td {
      padding: $spacing-sm $spacing-md;
      border-bottom: 1px solid rgba(85, 216, 255, 0.06);
      color: $color-text;

      &.mono {
        font-family: $font-family-mono;
        font-size: 0.8rem;
      }

      &.entry-key {
        font-family: $font-family-mono;
        color: $color-interactive;
      }

      &.provenance {
        color: $color-text-muted;
        max-width: 14rem;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }
    }

    tbody tr {
      transition: $transition-fast;

      &:hover {
        background: rgba(85, 216, 255, 0.05);
      }
    }
  }

  .posture-badge {
    font-family: $font-family-mono;
    font-size: 0.7rem;
    padding: 0.15rem 0.5rem;
    border-radius: $radius-sm;
    border: 1px solid $color-border-strong;
    color: $color-text-muted;

    &.canonical {
      color: $color-authority;
      border-color: rgba(245, 200, 90, 0.4);
    }
  }
</style>
