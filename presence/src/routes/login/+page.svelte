<script lang="ts">
  import { goto } from '$app/navigation';
  import { authStore } from '$lib/stores/auth';
  import { login, startOAuthFlow } from '$lib/api/auth';
  
  let username = '';
  let password = '';
  let isLoading = false;
  let error: string | null = null;
  let oauthError: string | null = null;
  
  async function handleLogin() {
    error = null;
    isLoading = true;
    
    if (!username || !password) {
      error = 'Username and password are required';
      isLoading = false;
      return;
    }
    
    try {
      await login(username, password);
      authStore.update(s => ({
        ...s,
        isAuthenticated: true,
        user: { email: username, roles: ['user'] }
      }));
      await goto('/runtime');
    } catch (err) {
      error = err instanceof Error ? err.message : 'Login failed';
    } finally {
      isLoading = false;
    }
  }
  
  async function handleOAuthLogin(provider: 'microsoft' | 'google') {
    oauthError = null;
    isLoading = true;
    
    try {
      const redirectUrl = await startOAuthFlow(provider);
      if (redirectUrl) {
        window.location.href = redirectUrl;
      }
    } catch (err) {
      oauthError = err instanceof Error ? err.message : `${provider} login failed`;
    } finally {
      isLoading = false;
    }
  }
  
  function handleKeydown(e: KeyboardEvent) {
    if (e.key === 'Enter' && !isLoading) {
      handleLogin();
    }
  }
</script>

<div class="login-container">
  <div class="login-card">
    <div class="login-header">
      <img src="/logo.png" alt="Chorais" class="login-logo" />
      <h1>Chorais</h1>
    </div>
    
    <form class="login-form" on:submit|preventDefault={handleLogin}>
      <div class="form-group">
        <label for="username">Email</label>
        <input
          type="text"
          id="username"
          bind:value={username}
          placeholder="user@example.com"
          disabled={isLoading}
          on:keydown={handleKeydown}
        />
      </div>
      
      <div class="form-group">
        <label for="password">Password</label>
        <input
          type="password"
          id="password"
          bind:value={password}
          placeholder="••••••••"
          disabled={isLoading}
          on:keydown={handleKeydown}
        />
      </div>
      
      {#if error}
        <div class="error-message">{error}</div>
      {/if}
      
      <button type="submit" disabled={isLoading} class="login-button">
        {isLoading ? 'Logging in...' : 'Login'}
      </button>
    </form>
    
    <div class="oauth-divider">
      <span>or</span>
    </div>
    
    <div class="oauth-buttons">
      <button
        type="button"
        class="oauth-button microsoft"
        on:click={() => handleOAuthLogin('microsoft')}
        disabled={isLoading}
      >
        <img src="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 21 21'%3E%3Crect fill='%23F25022' width='9' height='9'/%3E%3Crect x='12' fill='%237FBA00' width='9' height='9'/%3E%3Crect y='12' fill='%3300A4EF' width='9' height='9'/%3E%3Crect x='12' y='12' fill='%23FFB900' width='9' height='9'/%3E%3C/svg%3E" alt="Microsoft" />
        Login with Microsoft
      </button>
      
      <button
        type="button"
        class="oauth-button google"
        on:click={() => handleOAuthLogin('google')}
        disabled={isLoading}
      >
        <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
          <path fill="#4285F4" d="M22.56 12.25c0-.78-.07-1.53-.2-2.25H12v4.26h5.92c-.26 1.37-1.04 2.53-2.21 3.31v2.77h3.57c2.08-1.92 3.28-4.74 3.28-8.09z"/>
          <path fill="#34A853" d="M12 23c2.97 0 5.46-.98 7.28-2.66l-3.57-2.77c-.98.66-2.23 1.06-3.71 1.06-2.86 0-5.29-1.93-6.16-4.53H2.18v2.84C3.99 20.53 7.7 23 12 23z"/>
          <path fill="#FBBC05" d="M5.84 14.09c-.22-.66-.35-1.36-.35-2.09s.13-1.43.35-2.09V7.07H2.18C1.43 8.55 1 10.22 1 12s.43 3.45 1.18 4.93l2.85-2.22.81-.62z"/>
          <path fill="#EA4335" d="M12 5.38c1.62 0 3.06.56 4.21 1.64l3.15-3.15C17.45 2.09 14.97 1 12 1 7.7 1 3.99 3.47 2.18 7.07l3.66 2.84c.87-2.6 3.3-4.53 6.16-4.53z"/>
        </svg>
        Login with Google
      </button>
    </div>
    
    {#if oauthError}
      <div class="error-message">{oauthError}</div>
    {/if}
  </div>
</div>

<style lang="scss">
  
  .login-container {
    display: flex;
    justify-content: center;
    align-items: center;
    min-height: 100vh;
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    padding: $spacing-md;
  }
  
  .login-card {
    background-color: $color-white;
    border-radius: $radius-lg;
    padding: $spacing-2xl;
    width: 100%;
    max-width: 400px;
    box-shadow: $shadow-xl;
  }
  
  .login-header {
    text-align: center;
    margin-bottom: $spacing-2xl;
    
    .login-logo {
      height: 60px;
      width: auto;
      margin-bottom: $spacing-md;
    }
    
    h1 {
      margin: 0;
      color: $color-primary;
      font-size: 2rem;
    }
  }
  
  .login-form {
    margin-bottom: $spacing-xl;
  }
  
  .form-group {
    margin-bottom: $spacing-lg;
    
    label {
      display: block;
      margin-bottom: $spacing-sm;
      font-weight: 500;
      color: $color-text;
    }
    
    input {
      width: 100%;
      padding: $spacing-md;
      border: 1px solid $color-border;
      border-radius: $radius-md;
      font-size: 1rem;
      transition: $transition-base;
      
      &:focus {
        outline: none;
        border-color: $color-primary;
        box-shadow: 0 0 0 3px rgba($color-primary, 0.1);
      }
      
      &:disabled {
        background-color: $color-background;
        cursor: not-allowed;
      }
    }
  }
  
  .login-button {
    width: 100%;
    padding: $spacing-md;
    background-color: $color-primary;
    color: $color-white;
    border: none;
    border-radius: $radius-md;
    font-size: 1rem;
    font-weight: 600;
    cursor: pointer;
    transition: $transition-base;
    
    &:hover:not(:disabled) {
      background-color: $color-primary-dark;
      transform: translateY(-2px);
      box-shadow: $shadow-md;
    }
    
    &:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }
  }
  
  .error-message {
    background-color: rgba($color-error, 0.1);
    border-left: 4px solid $color-error;
    color: $color-error;
    padding: $spacing-md;
    border-radius: $radius-md;
    margin-bottom: $spacing-md;
    font-size: 0.875rem;
  }
  
  .oauth-divider {
    display: flex;
    align-items: center;
    margin: $spacing-xl 0;
    color: $color-text-muted;
    
    span {
      background-color: $color-white;
      padding: 0 $spacing-md;
      flex: 0;
    }
    
    &::before,
    &::after {
      content: '';
      flex: 1;
      height: 1px;
      background-color: $color-border;
    }
  }
  
  .oauth-buttons {
    display: flex;
    flex-direction: column;
    gap: $spacing-md;
  }
  
  .oauth-button {
    display: flex;
    align-items: center;
    justify-content: center;
    gap: $spacing-md;
    padding: $spacing-md;
    border: 1px solid $color-border;
    border-radius: $radius-md;
    background-color: $color-white;
    color: $color-text;
    font-weight: 500;
    cursor: pointer;
    transition: $transition-base;
    
    img, svg {
      width: 20px;
      height: 20px;
    }
    
    &:hover:not(:disabled) {
      background-color: $color-background;
      border-color: $color-primary;
    }
    
    &:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }
  }
</style>
