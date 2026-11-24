<script lang="ts">
  import { onMount } from 'svelte';
  import { goto } from '$app/navigation';
  import { page } from '$app/stores';
  import { authStore, checkAuth } from '$lib/stores/auth';
  import Header from '$lib/components/Header.svelte';
  import Sidebar from '$lib/components/Sidebar.svelte';
  import '../tailwind.css';
  import '../styles/main.scss';
    import '@fontsource-variable/inter';
    import '@fontsource-variable/space-grotesk';
    import '@fontsource-variable/jetbrains-mono';
  
  let isInitializing = true;
  let isPublicPage = false;
  
  onMount(async () => {
    // Check auth status
    await checkAuth();
    isInitializing = false;
    
    // Subscribe to page changes
    const unsubscribe = page.subscribe(p => {
      isPublicPage = p.url.pathname === '/login';
      
      // Redirect to login if not authenticated and trying to access protected pages
      if (!isPublicPage && !$authStore.isAuthenticated && !isInitializing) {
        goto('/login');
      }
    });
    
    return unsubscribe;
  });
  
  // Initial auth check
  checkAuth();
</script>

<div id="app">
  <Header />
  
  {#if !isPublicPage}
    <Sidebar />
  {/if}
  
  <main>
    <slot />
  </main>
</div>

<style>
  :global(body) {
    margin: 0;
    padding: 0;
  }
</style>
