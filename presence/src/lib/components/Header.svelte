<script lang="ts">
  import { authStore, logout as doLogout } from '$lib/stores/auth';
  import { logout } from '$lib/api/auth';
  import { goto } from '$app/navigation';
  
  let isLoggingOut = false;
  
  async function handleLogout() {
    isLoggingOut = true;
    try {
      await logout();
      doLogout();
      await goto('/login');
    } catch (err) {
      console.error('Logout failed:', err);
      isLoggingOut = false;
    }
  }
</script>

<header>
  <div class="header-container">
    <div class="logo-section">
      <img src="/logo.png" alt="Chorais" class="logo" />
      <h1>Chorais</h1>
    </div>

    <div class="user-section">
      {#if $authStore.isAuthenticated && $authStore.user}
        <span class="user-email">{$authStore.user.email}</span>
        {#each $authStore.user.roles ?? [] as role}
          <span class="role-chip" class:authority={role === 'admin'}>{role}</span>
        {/each}
        <button 
          class="logout-btn"
          on:click={handleLogout}
          disabled={isLoggingOut}
        >
          {isLoggingOut ? 'Logging out...' : 'Logout'}
        </button>
      {:else}
        <span>Not authenticated</span>
      {/if}
    </div>
  </div>
</header>

<style lang="scss">
  header {
    background-color: rgba($color-background, 0.85);
    border-bottom: 1px solid $color-border;
    padding: $spacing-sm $spacing-lg;
    backdrop-filter: blur(20px);
  }

  .header-container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    max-width: 100%;
    margin: 0 auto;
  }

  .logo-section {
    display: flex;
    align-items: center;
    gap: $spacing-md;

    .logo {
      height: 32px;
      width: auto;
    }

    h1 {
      margin: 0;
      font-family: $font-family-display;
      font-size: 1.25rem;
      font-weight: 500;
      letter-spacing: 0.04em;
      color: $color-heading;
    }
  }

  .user-section {
    display: flex;
    align-items: center;
    gap: $spacing-md;

    .user-email {
      font-family: $font-family-mono;
      font-size: 0.8125rem;
      color: $color-text-muted;
    }

    .role-chip {
      font-family: $font-family-mono;
      font-size: 0.6875rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: $color-interactive;
      padding: 0.125rem $spacing-sm;
      border: 1px solid rgba($color-interactive, 0.25);
      border-radius: 999px;
      background: rgba($color-interactive, 0.06);

      &.authority {
        color: $color-authority;
        border-color: rgba($color-authority, 0.35);
        background: rgba($color-authority, 0.08);
      }
    }
  }

  .logout-btn {
    background: transparent;
    color: $color-text-muted;
    border: 1px solid $color-border;
    padding: $spacing-xs $spacing-md;
    border-radius: $radius-md;
    font-size: 0.8125rem;
    font-family: $font-family-base;
    cursor: pointer;
    transition: color $duration-fast $ease-out-expo,
                border-color $duration-fast $ease-out-expo,
                box-shadow $duration-fast $ease-out-expo;

    &:hover:not(:disabled) {
      color: $color-interactive;
      border-color: rgba($color-interactive, 0.4);
      box-shadow: $glow-cyan;
    }

    &:disabled {
      opacity: 0.5;
      cursor: not-allowed;
    }
  }
</style>
