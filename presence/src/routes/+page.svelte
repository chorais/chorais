<script lang="ts">
  import { goto } from '$app/navigation';
  import { authStore } from '$lib/stores/auth';

  // Redirect to runtime once authenticated; if the auth check has settled
  // unauthenticated (401, backend down, expired session), go to login
  // instead of hanging here forever.
  $: if ($authStore.isAuthenticated) {
    goto('/runtime');
  } else if ($authStore.initialized) {
    goto('/login');
  }
</script>

<div class="root-container">
  <div class="boot-node" aria-hidden="true"></div>
  <p class="boot-message">Establishing session</p>
</div>

<style lang="scss">
  .root-container {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: $spacing-lg;
    height: 100vh;
  }

  .boot-node {
    width: 14px;
    height: 14px;
    border-radius: 50%;
    background: $color-interactive;
    box-shadow: 0 0 10px rgba($color-interactive, 0.6),
                0 0 24px rgba($color-interactive, 0.3);
    animation: node-pulse 1.8s $ease-out-expo infinite;
  }

  .boot-message {
    margin: 0;
    font-family: $font-family-mono;
    font-size: 0.8125rem;
    text-transform: uppercase;
    letter-spacing: 0.14em;
    color: $color-text-muted;
  }

  @keyframes node-pulse {
    0%, 100% {
      opacity: 1;
      box-shadow: 0 0 10px rgba($color-interactive, 0.6),
                  0 0 24px rgba($color-interactive, 0.3);
    }
    50% {
      opacity: 0.55;
      box-shadow: 0 0 4px rgba($color-interactive, 0.3),
                  0 0 12px rgba($color-interactive, 0.15);
    }
  }

  @media (prefers-reduced-motion: reduce) {
    .boot-node {
      animation: none;
    }
  }
</style>
