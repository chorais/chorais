<script lang="ts">
  import { onMount, onDestroy } from 'svelte';
  import { getArtifacts, getArtifactContent } from '$lib/api/runtime';
  import { getLiveClient, type LiveEvent } from '$lib/api/live';

  export let isLive = false;

  interface Artifact {
    id: string;
    name: string;
    created_at: string;
    size: number;
  }

  let artifacts: Artifact[] = [];
  let loading = true;
  let error: string | null = null;

  // Artifact drill-down modal state.
  let selected: Artifact | null = null;
  let modalContent: string | null = null;
  let modalLoading = false;
  let modalError: string | null = null;

  // Latest first on first load (and after every live update).
  let sortBy: 'newest' | 'oldest' | 'name' | 'size' = 'newest';

  function timestamp(artifact: Artifact): number {
    const t = Date.parse(artifact.created_at);
    return Number.isNaN(t) ? 0 : t;
  }

  function sortArtifacts(list: Artifact[], order: typeof sortBy): Artifact[] {
    const sorted = [...(Array.isArray(list) ? list : [])];
    switch (order) {
      case 'oldest':
        sorted.sort((a, b) => timestamp(a) - timestamp(b));
        break;
      case 'name':
        sorted.sort((a, b) => a.name.localeCompare(b.name));
        break;
      case 'size':
        sorted.sort((a, b) => b.size - a.size);
        break;
      default:
        sorted.sort((a, b) => timestamp(b) - timestamp(a));
    }
    return sorted;
  }

  $: sortedArtifacts = sortArtifacts(artifacts, sortBy);

  onMount(async () => {
    try {
      artifacts = await getArtifacts();
    } catch (err) {
      error = err instanceof Error ? err.message : 'Failed to load artifacts';
    } finally {
      loading = false;
    }

    // Subscribe to live updates if enabled
    if (isLive) {
      const client = getLiveClient();
      const handleLiveUpdate = (event: LiveEvent) => {
        if (event.type === 'artifacts') {
          artifacts = event.data.artifacts || [];
          error = null;
        }
      };

      await client.subscribe('artifacts', handleLiveUpdate);

      return () => {
        client.unsubscribe('artifacts', handleLiveUpdate);
      };
    }
  });

  function formatSize(bytes: number): string {
    const units = ['B', 'KB', 'MB', 'GB'];
    let size = bytes;
    let unitIndex = 0;

    while (size >= 1024 && unitIndex < units.length - 1) {
      size /= 1024;
      unitIndex++;
    }

    return `${size.toFixed(1)} ${units[unitIndex]}`;
  }

  function formatDate(dateStr: string): string {
    if (!dateStr) return '—';
    return new Date(dateStr).toLocaleString();
  }

  async function openArtifact(artifact: Artifact): Promise<void> {
    selected = artifact;
    modalContent = null;
    modalError = null;
    modalLoading = true;
    try {
      const full = await getArtifactContent(artifact.name);
      modalContent = JSON.stringify(full.content, null, 2);
    } catch (err) {
      modalError = err instanceof Error ? err.message : 'Failed to load artifact';
    } finally {
      modalLoading = false;
    }
  }

  function closeModal(): void {
    selected = null;
    modalContent = null;
    modalError = null;
    modalLoading = false;
  }

  function handleKeydown(event: KeyboardEvent): void {
    if (event.key === 'Escape' && selected) {
      closeModal();
    }
  }
</script>

<div class="panel">
  <div class="panel-header">
    <h2>Artifacts</h2>
    <label class="sort-control">
      <span class="sort-label">Sort</span>
      <select bind:value={sortBy} aria-label="Sort artifacts">
        <option value="newest">Newest first</option>
        <option value="oldest">Oldest first</option>
        <option value="name">Name A–Z</option>
        <option value="size">Largest first</option>
      </select>
    </label>
  </div>

  <div class="panel-body" class:loading class:error={!!error} class:empty={artifacts.length === 0 && !loading}>
    {#if loading}
      <div class="spinner"></div>
    {:else if error}
      <div class="error-message">{error}</div>
    {:else if artifacts.length > 0}
      <ul class="artifact-list">
        {#each sortedArtifacts as artifact}
          <li>
            <button
              class="artifact-row"
              type="button"
              on:click={() => openArtifact(artifact)}
              title="View artifact content"
            >
              <span class="artifact-info">
                <span class="artifact-name">{artifact.name}</span>
                <span class="artifact-size">{formatSize(artifact.size)}</span>
                <span class="artifact-date">{formatDate(artifact.created_at)}</span>
              </span>
            </button>
          </li>
        {/each}
      </ul>
    {:else}
      <div class="empty">No artifacts available</div>
    {/if}
  </div>
</div>

<svelte:window on:keydown={handleKeydown} />

{#if selected}
  <!-- svelte-ignore a11y-click-events-have-key-events a11y-no-static-element-interactions -->
  <div
    class="modal-backdrop"
    role="presentation"
    on:click={closeModal}
  >
    <!-- svelte-ignore a11y-no-static-element-interactions -->
    <div
      class="modal"
      role="dialog"
      aria-modal="true"
      aria-label="Artifact content: {selected.name}"
      on:click|stopPropagation
    >
      <div class="modal-header">
        <h3 class="modal-title">{selected.name}</h3>
        <button
          class="modal-close"
          type="button"
          on:click={closeModal}
          aria-label="Close artifact view"
        >
          ✕
        </button>
      </div>
      <div class="modal-meta">
        <span>{formatDate(selected.created_at)}</span>
        <span>{selected.size ? formatSize(selected.size) : ''}</span>
      </div>
      <div class="modal-body">
        {#if modalLoading}
          <div class="modal-loading">
            <div class="spinner"></div>
          </div>
        {:else if modalError}
          <div class="modal-error">{modalError}</div>
        {:else}

          <pre class="modal-content">{modalContent}</pre>
        {/if}
      </div>
    </div>
  </div>
{/if}

<style lang="scss">

  .panel {
    background: $color-surface;
    backdrop-filter: blur(20px);
    border: 1px solid $color-border;
    border-radius: $radius-xl;
    padding: $spacing-lg;
    margin-bottom: $spacing-lg;
  }

  .panel-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: $spacing-md;
    padding-bottom: $spacing-md;
    border-bottom: 1px solid $color-border;

    h2 {
      margin: 0;
    }
  }

  .panel-body {
    &.loading {
      display: flex;
      justify-content: center;
      align-items: center;
      min-height: 200px;
    }

    &.error {
      background: rgba($color-danger, 0.06);
      border: 1px solid rgba($color-danger, 0.4);
      padding: $spacing-md;
      border-radius: $radius-md;
      color: $color-danger;
    }

    &.empty {
      text-align: center;
      padding: $spacing-2xl $spacing-lg;
      color: $color-text-muted;
    }
  }

  .spinner {
    width: 32px;
    height: 32px;
    border: 2px solid $color-border;
    border-top-color: $color-interactive;
    border-radius: 50%;
    animation: spin 0.8s linear infinite;
  }

  @keyframes spin {
    to {
      transform: rotate(360deg);
    }
  }

  .sort-control {
    display: inline-flex;
    align-items: center;
    gap: $spacing-sm;

    .sort-label {
      font-family: $font-family-mono;
      font-size: 0.6875rem;
      text-transform: uppercase;
      letter-spacing: 0.1em;
      color: $color-text-muted;
    }

    select {
      padding: $spacing-xs $spacing-sm;
      border: 1px solid $color-border;
      border-radius: $radius-sm;
      background-color: rgba($color-background, 0.6);
      color: $color-text;
      font-size: 0.875rem;

      &:focus-visible {
        outline: 2px solid $color-primary;
        outline-offset: 1px;
      }
    }
  }

  .artifact-list {
    list-style: none;
    margin: 0;
    padding: 0;
    max-height: min(60vh, 480px);
    overflow-y: auto;
  }

  li {
    display: flex;
    border-bottom: 1px solid $color-border;

    &:last-child {
      border-bottom: none;
    }
  }

  .artifact-row {
    display: flex;
    align-items: center;
    width: 100%;
    padding: $spacing-md;
    margin: 0;
    background: none;
    border: none;
    border-radius: $radius-md;
    text-align: left;
    cursor: pointer;
    transition: $transition-base;

    &:hover,
    &:focus-visible {
      background: rgba($color-interactive, 0.06);
      box-shadow: $glow-cyan;

      .artifact-name {
        color: $color-interactive;
      }
    }

    &:focus-visible {
      outline: 2px solid $color-primary;
      outline-offset: -2px;
    }
  }

  .artifact-info {
    display: flex;
    flex-direction: column;
    gap: $spacing-xs;
    width: 100%;
  }

  .artifact-name {
    font-family: $font-family-mono;
    font-size: 0.875rem;
    font-weight: 500;
    color: $color-text;
    transition: $transition-base;
  }

  .artifact-size {
    font-family: $font-family-mono;
    font-size: 0.75rem;
    color: $color-text-muted;
  }

  .artifact-date {
    font-family: $font-family-mono;
    font-size: 0.6875rem;
    color: $color-text-muted;
  }

  // --- Artifact drill-down modal -------------------------------------------

  .modal-backdrop {
    position: fixed;
    inset: 0;
    z-index: 1000;
    display: flex;
    justify-content: center;
    align-items: center;
    padding: $spacing-xl;
    background: rgba($color-background, 0.8);
    backdrop-filter: blur(8px);
  }

  .modal {
    display: flex;
    flex-direction: column;
    width: min(860px, 100%);
    max-height: min(80vh, 720px);
    background: $color-surface;
    backdrop-filter: blur(20px);
    border: 1px solid $color-border;
    border-radius: $radius-xl;
    box-shadow: $glow-cyan;
    animation: modal-in $duration-base $ease-out-expo;
  }

  @keyframes modal-in {
    from {
      opacity: 0;
      transform: translateY(12px) scale(0.98);
    }
    to {
      opacity: 1;
      transform: translateY(0) scale(1);
    }
  }

  .modal-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: $spacing-md;
    padding: $spacing-lg;
    border-bottom: 1px solid $color-border;
  }

  .modal-title {
    margin: 0;
    font-family: $font-family-mono;
    font-size: 0.875rem;
    font-weight: 500;
    color: $color-text;
    word-break: break-all;
  }

  .modal-close {
    flex-shrink: 0;
    width: 2rem;
    height: 2rem;
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0;
    background: none;
    border: 1px solid $color-border;
    border-radius: $radius-sm;
    color: $color-text-muted;
    cursor: pointer;
    transition: $transition-base;

    &:hover,
    &:focus-visible {
      color: $color-interactive;
      border-color: $color-interactive;
      box-shadow: $glow-cyan;
    }

    &:focus-visible {
      outline: 2px solid $color-primary;
      outline-offset: 1px;
    }
  }

  .modal-meta {
    display: flex;
    gap: $spacing-lg;
    padding: $spacing-sm $spacing-lg;
    font-family: $font-family-mono;
    font-size: 0.6875rem;
    color: $color-text-muted;
    border-bottom: 1px solid $color-border;
  }

  .modal-body {
    flex: 1;
    min-height: 0;
    padding: $spacing-lg;
    overflow: auto;
  }

  .modal-loading {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100%;
  }

  .modal-content {
    height: 100%;
    margin: 0;
    padding: $spacing-md;
    overflow: auto;
    background: rgba($color-background, 0.6);
    border: 1px solid $color-border;
    border-radius: $radius-md;
    font-family: $font-family-mono;
    font-size: 0.75rem;
    line-height: 1.5;
    color: $color-text;
    white-space: pre;
    overflow-y: auto;
  }

  .modal-error {
    padding: $spacing-md;
    background: rgba($color-danger, 0.06);
    border: 1px solid rgba($color-danger, 0.4);
    border-radius: $radius-md;
    color: $color-danger;
    font-size: 0.875rem;
  }
</style>
