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
        <span class="user-roles">({$authStore.user.roles.join(', ')})</span>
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
    background-color: $color-white;
    border-bottom: 1px solid $color-border;
    padding: $spacing-md $spacing-lg;
    box-shadow: $shadow-sm;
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
      height: 40px;
      width: auto;
    }
    
    h1 {
      margin: 0;
      font-size: 1.5rem;
      color: $color-primary;
    }
  }
  
  .user-section {
    display: flex;
    align-items: center;
    gap: $spacing-md;
    
    .user-email {
      font-weight: 500;
      color: $color-text;
    }
    
    .user-roles {
      font-size: 0.875rem;
      color: $color-text-muted;
    }
  }
  
  .logout-btn {
    background-color: $color-primary;
    color: $color-white;
    border: none;
    padding: $spacing-sm $spacing-md;
    border-radius: $radius-md;
    font-size: 0.875rem;
    cursor: pointer;
    transition: $transition-base;
    
    &:hover:not(:disabled) {
      background-color: $color-primary-dark;
    }
    
    &:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }
  }
</style>
