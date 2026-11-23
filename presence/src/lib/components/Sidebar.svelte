<script lang="ts">
  import { page } from '$app/stores';
</script>

<nav>
  <ul>
    <li>
      <a href="/congregation" class:active={$page.url.pathname === '/congregation'}>
        Congregation
      </a>
    </li>
    <li>
      <a href="/operator" class:active={$page.url.pathname === '/operator'}>
        Operator
      </a>
    </li>
    <li>
      <a href="/runtime" class:active={$page.url.pathname === '/runtime'}>
        Dashboard
      </a>
    </li>
    <li>
      <a href="/background" class:active={$page.url.pathname === '/background'}>
        Background Jobs
      </a>
    </li>
    <li>
      <a href="/plugins" class:active={$page.url.pathname === '/plugins'}>
        Plugins
      </a>
    </li>
    <li>
      <a href="/settings" class:active={$page.url.pathname === '/settings'}>
        Settings
      </a>
    </li>
  </ul>
</nav>

<style lang="scss">
  
  nav {
    background-color: $color-primary-light;
    border-right: 1px solid $color-border;
    padding: $spacing-lg 0;
    min-width: 200px;
  }
  
  ul {
    list-style: none;
    margin: 0;
    padding: 0;
  }
  
  li {
    margin: 0;
  }
  
  a {
    display: block;
    padding: $spacing-md $spacing-lg;
    color: $color-white;
    text-decoration: none;
    transition: $transition-base;
    border-left: 3px solid transparent;
    
    &:hover {
      background-color: rgba($color-white, 0.1);
      color: $color-white;
    }
    
    &.active {
      background-color: rgba($color-white, 0.15);
      border-left-color: $color-info;
      color: $color-white;
      font-weight: 500;
    }
  }
  
  @media (max-width: 1024px) {
    nav {
      border-right: none;
      border-bottom: 1px solid $color-border;
      padding: $spacing-md 0;
      min-width: 100%;
    }
    
    ul {
      display: flex;
      flex-wrap: wrap;
    }
    
    li {
      flex: 1;
      min-width: 150px;
    }
    
    a {
      padding: $spacing-md;
      border-left: none;
      border-bottom: 2px solid transparent;
      
      &.active {
        border-left: none;
        border-bottom-color: $color-info;
      }
    }
  }
</style>
