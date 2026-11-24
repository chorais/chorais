<script lang="ts">
  import { goto } from '$app/navigation';
  import { authStore } from '$lib/stores/auth';
  import { login } from '$lib/api/auth';

  let username = '';
  let password = '';
  let isLoading = false;
  let error: string | null = null;

  async function handleLogin() {
    error = null;
    isLoading = true;

    if (!username || !password) {
      error = 'Username and password are required';
      isLoading = false;
      return;
    }

    try {
      // /auth/login returns { status, user: { user_id, email, roles }, csrf_token }
      const result = await login(username, password);
      const rawUser = result?.user ?? {};
      authStore.update(s => ({
        ...s,
        isAuthenticated: true,
        initialized: true,
        user: {
          email: rawUser.email ?? username,
          roles: Array.isArray(rawUser.roles) ? rawUser.roles : []
        }
      }));
      await goto('/runtime');
    } catch (err) {
      error = err instanceof Error ? err.message : 'Login failed';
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

<div class="login-shell">
  <div class="brand-panel">
    <div class="brand-mark">
      <img src="/logo.png" alt="" class="brand-logo" />
      <p class="brand-wordmark">Chorais</p>
    </div>
    <p class="brand-statement">
      Persistent organisational understanding and governed AI orchestration.
    </p>
  </div>

  <div class="login-card">
    <div class="login-header">
      <h1>Sign in</h1>
    </div>

    <form class="login-form" on:submit|preventDefault={handleLogin}>
      <div class="form-group">
        <label for="username">Email</label>
        <input
          type="text"
          id="username"
          bind:value={username}
          placeholder="user@example.com"
          autocomplete="username"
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
          autocomplete="current-password"
          disabled={isLoading}
          on:keydown={handleKeydown}
        />
      </div>

      {#if error}
        <div class="error-message">{error}</div>
      {/if}

      <button type="submit" disabled={isLoading} class="login-button">
        {isLoading ? 'Signing in…' : 'Sign in'}
      </button>
    </form>

    <!-- OAuth buttons retired from the user-facing surface.
         AD-P7-REVIEW-01 ruling D-A (2026-11-24): the operator origin does
         not possess OAuth login, so the surface must not advertise it.
         Backend OAuth capability is preserved (retirement from surface
         only, not from code); the OAuth client helpers remain in
         $lib/api/auth.ts for future port-to-origin work. -->
  </div>
</div>

<style lang="scss">
  .login-shell {
    display: grid;
    grid-template-columns: 1fr;
    align-items: center;
    justify-items: center;
    gap: $spacing-2xl;
    min-height: 100vh;
    padding: $spacing-2xl $spacing-lg;
    background-color: var(--void-navy);
    background-image: url('/lattice-hero.svg');
    background-size: cover;
    background-position: center;

    @media (min-width: $breakpoint-lg) {
      grid-template-columns: 1.1fr 0.9fr;
      justify-items: end;
      gap: $spacing-2xl;
      padding: $spacing-2xl $spacing-2xl $spacing-2xl $spacing-2xl;

      .brand-panel {
        justify-self: start;
        padding-left: $spacing-xl;
      }
    }
  }

  .brand-panel {
    text-align: center;

    @media (min-width: $breakpoint-lg) {
      text-align: left;
    }
  }

  .brand-mark {
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: $spacing-md;

    @media (min-width: $breakpoint-lg) {
      align-items: flex-start;
    }
  }

  .brand-logo {
    height: 72px;
    width: auto;
    filter: drop-shadow(0 0 16px rgba(85, 216, 255, 0.25));
  }

  .brand-wordmark {
    font-family: $font-family-display;
    font-size: 2.75rem;
    font-weight: 600;
    letter-spacing: -0.02em;
    color: var(--lattice-silver);
    margin: 0;
  }

  .brand-statement {
    max-width: 34ch;
    margin-top: $spacing-md;
    color: $color-text-muted;
    font-size: 1rem;
    line-height: 1.6;

    @media (min-width: $breakpoint-lg) {
      margin-top: $spacing-lg;
    }
  }

  .login-card {
    background: rgba(15, 39, 71, 0.65);
    backdrop-filter: blur(20px);
    border: 1px solid rgba(85, 216, 255, 0.15);
    border-radius: $radius-xl;
    padding: $spacing-2xl;
    width: 100%;
    max-width: 400px;
    box-shadow: $shadow-lg;
  }

  .login-header {
    margin-bottom: $spacing-xl;

    h1 {
      margin: 0;
      font-size: 1.5rem;
    }
  }

  .login-form {
    margin-bottom: $spacing-lg;
  }

  .form-group {
    margin-bottom: $spacing-lg;

    label {
      display: block;
      margin-bottom: $spacing-sm;
      font-family: $font-family-mono;
      font-size: 0.75rem;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: $color-text-muted;
    }

    input {
      width: 100%;

      &:disabled {
        opacity: 0.6;
        cursor: not-allowed;
      }
    }
  }

  .login-button {
    width: 100%;
    padding: $spacing-md;
    background-color: var(--lattice-blue);
    color: var(--lattice-silver);
    border: none;
    border-radius: $radius-md;
    font-size: 1rem;
    font-weight: 600;
    transition: background-color $duration-fast $ease-out-expo, box-shadow $duration-fast $ease-out-expo;

    &:hover:not(:disabled) {
      background-color: $color-primary-light;
      box-shadow: 0 0 10px rgba(59, 130, 246, 0.4), 0 0 20px rgba(59, 130, 246, 0.2);
    }

    &:active:not(:disabled) {
      background-color: $color-primary-dark;
    }

    &:disabled {
      opacity: 0.6;
      cursor: not-allowed;
    }
  }

  .error-message {
    background-color: rgba(255, 91, 110, 0.08);
    border: 1px solid rgba(255, 91, 110, 0.45);
    color: var(--danger);
    padding: $spacing-md;
    border-radius: $radius-md;
    margin-bottom: $spacing-md;
    font-size: 0.875rem;
  }

</style>
