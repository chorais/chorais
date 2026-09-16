<script lang="ts">
  import { goto } from '$app/navigation';
  import { authStore } from '$lib/stores/auth';
  
  // Redirect to runtime if already authenticated
  $: if ($authStore.isAuthenticated) {
    goto('/runtime');
  }
</script>

<div class="root-container">
  <p>Redirecting...</p>
</div>

<style lang="scss">
  .root-container {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh;
  }
</style>
