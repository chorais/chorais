<script lang="ts">
  // Shared UNKNOWN surface state (DEMO-AL:1-P6-OPEN-01; P6-AC-3).
  //
  // Visually distinct from:
  //   error       — danger-red banner
  //   unavailable — warning-amber banner
  //   loading     — spinner
  //   empty       — plain muted "no data" text
  //
  // UNKNOWN is the structural-steel dashed surface: a capability that is
  // not served by the operator origin, rendered truthfully. It asserts
  // nothing (no synthetic status, no estimated state, no placeholder data).
  export let title: string = 'Unknown';
  export let reason: string = '';
  export let detail: string = 'This capability is not served by the operator origin. No data exists here — none is invented.';
</script>

<div class="surface-unknown" role="status" data-surface-state="unknown">
  <div class="unknown-header">
    <span class="unknown-badge">UNKNOWN</span>
    <span class="unknown-title">{title}</span>
  </div>
  {#if reason}
    <div class="unknown-reason">{reason}</div>
  {/if}
  <div class="unknown-detail">{detail}</div>
</div>

<style lang="scss">
  .surface-unknown {
    border: 1px dashed $color-border;
    background: rgba($color-text-muted, 0.04);
    border-radius: $radius-md;
    padding: $spacing-md $spacing-lg;
    color: $color-text-muted;
  }

  .unknown-header {
    display: flex;
    align-items: center;
    gap: $spacing-sm;
  }

  // Mono uppercase badge on structural steel — deliberately NOT danger red
  // (error), NOT amber (unavailable), NOT a spinner (loading), NOT plain
  // muted text (empty).
  .unknown-badge {
    display: inline-block;
    padding: 0.125rem $spacing-sm;
    border: 1px solid $color-border;
    border-radius: 999px;
    background: rgba($color-text-muted, 0.08);
    font-family: $font-family-mono;
    font-size: 0.6875rem;
    font-weight: 500;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: $color-text-muted;
  }

  .unknown-title {
    font-family: $font-family-mono;
    font-size: 0.875rem;
    color: $color-text-muted;
  }

  .unknown-reason {
    margin-top: $spacing-xs;
    font-family: $font-family-mono;
    font-size: 0.75rem;
    color: $color-text-muted;
    opacity: 0.85;
    word-break: break-all;
  }

  .unknown-detail {
    margin-top: $spacing-xs;
    font-size: 0.8125rem;
    line-height: 1.5;
    opacity: 0.75;
  }
</style>
