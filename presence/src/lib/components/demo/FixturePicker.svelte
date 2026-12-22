<script lang="ts">
  // WS-9 A-1 consumer: the picker offers ONLY the server-allow-listed
  // fixtures returned by GET /api/demo/chord-fixtures. The browser never
  // supplies a filesystem path of its own (BT-02/BT-11).
  import type { DemoFixture } from '$lib/api/demo';

  export let fixtures: DemoFixture[] = [];
  export let selectedPath: string | null = null;
  export let disabled = false;

  function label(fixture: DemoFixture): string {
    return `${fixture.name} — ${fixture.category}`;
  }
</script>

<div class="fixture-picker" data-testid="fixture-picker">
  <label class="picker-label" for="demo-fixture-select">Demonstration chord fixture</label>
  <select
    id="demo-fixture-select"
    data-testid="fixture-select"
    disabled={disabled || fixtures.length === 0}
    value={selectedPath ?? ''}
    on:change={(e) => (selectedPath = e.currentTarget.value || null)}
  >
    <option value="" disabled>Select a chord fixture…</option>
    {#each fixtures as fixture (fixture.id)}
      <option value={fixture.path} data-testid="fixture-option" data-category={fixture.category}>
        {label(fixture)}
      </option>
    {/each}
  </select>
  {#if fixtures.length === 0}
    <p class="picker-empty" data-testid="fixture-picker-empty">
      No demonstration fixtures are published by the server.
    </p>
  {/if}
  {#if selectedPath}
    {#each fixtures.filter((f) => f.path === selectedPath) as fixture}
      <p class="picker-description" data-testid="fixture-description">
        {fixture.description}
      </p>
    {/each}
  {/if}
</div>

<style>
  .fixture-picker {
    display: flex;
    flex-direction: column;
    gap: 0.5rem;
  }

  .picker-label {
    font-size: 0.85rem;
    color: var(--chorais-cyan, #55d8ff);
    text-transform: uppercase;
    letter-spacing: 0.08em;
  }

  select {
    background: rgba(6, 19, 38, 0.6);
    border: 1px solid rgba(85, 216, 255, 0.25);
    border-radius: 6px;
    color: inherit;
    padding: 0.6rem 0.8rem;
    font: inherit;
  }

  select:focus {
    outline: none;
    border-color: rgba(85, 216, 255, 0.6);
  }

  .picker-empty,
  .picker-description {
    margin: 0;
    font-size: 0.85rem;
    color: var(--chorais-muted, #8fa7c4);
  }
</style>
