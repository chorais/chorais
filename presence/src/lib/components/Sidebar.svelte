<script lang="ts">
  import { page } from '$app/stores';

  interface NavLink {
    href: string;
    label: string;
  }

  interface NavSection {
    label: string;
    links: NavLink[];
  }

  // Mission Control index: grouped sections. Every route with no other
  // inbound link is surfaced here so no page is orphaned.
  const sections: NavSection[] = [
    {
      label: 'Operate',
      links: [
        { href: '/demo', label: 'MVP Demo' },
        { href: '/personas', label: 'Personas' },
        { href: '/operator', label: 'Operator' },
        { href: '/runtime', label: 'Dashboard' },
        { href: '/telemetry', label: 'Telemetry' },
        { href: '/background', label: 'Background Jobs' }
      ]
    },
    {
      label: 'Mesh',
      links: [
        { href: '/mesh', label: 'Topology' },
        { href: '/mesh/live', label: 'Live Feed' }
      ]
    },
    {
      label: 'Chaos',
      links: [{ href: '/chaos', label: 'Chaos Overview' }]
    },
    {
      label: 'Performance',
      links: [
        { href: '/performance', label: 'Overview' },
        { href: '/performance/certification', label: 'Certification' }
      ]
    },
    {
      label: 'Registry',
      links: [{ href: '/providers', label: 'Registry Inspector' }]
    },
    {
      label: 'Stability',
      links: [
        { href: '/stability/envelope', label: 'Envelope' },
        { href: '/stability/consistency', label: 'Consistency' },
        { href: '/stability/drift', label: 'Drift' },
        { href: '/stability/slo', label: 'SLO' },
        { href: '/stability/manifest', label: 'Manifest' }
      ]
    },
    {
      label: 'System',
      links: [
        { href: '/plugins', label: 'Plugins' },
        { href: '/darkmode', label: 'Appearance' },
        { href: '/settings', label: 'Settings' }
      ]
    }
  ];

  // Longest-prefix match so /mesh/live highlights "Live Feed" and not
  // "Topology", while /performance/node/x highlights "Overview".
  $: activeHref = (() => {
    const path = $page.url.pathname;
    let best = '';
    for (const section of sections) {
      for (const link of section.links) {
        if (path === link.href || path.startsWith(link.href + '/')) {
          if (link.href.length > best.length) best = link.href;
        }
      }
    }
    return best;
  })();

  $: isSectionActive = (section: NavSection) =>
    section.links.some((link) => link.href === activeHref);
</script>

<nav aria-label="Primary">
  {#each sections as section (section.label)}
    <div class="section" class:live={isSectionActive(section)}>
      <p class="section-label">{section.label}</p>
      <ul>
        {#each section.links as link (link.href)}
          <li>
            <a
              href={link.href}
              class:active={link.href === activeHref}
              aria-current={link.href === activeHref ? 'page' : undefined}
            >
              {link.label}
            </a>
          </li>
        {/each}
      </ul>
    </div>
  {/each}
</nav>

<style lang="scss">
  nav {
    background-color: rgba($color-background, 0.6);
    border-right: 1px solid $color-border;
    padding: $spacing-lg 0;
    min-width: 220px;
  }

  .section {
    padding: 0 $spacing-lg $spacing-md;

    & + .section {
      padding-top: $spacing-md;
      border-top: 1px solid $color-border;
    }

    /* the group itself is live when one of its routes is active */
    &.live .section-label {
      color: $color-interactive;
      text-shadow: 0 0 10px rgba($color-interactive, 0.4);
    }
  }

  .section-label {
    margin: 0 0 $spacing-xs;
    font-family: $font-family-mono;
    font-size: 0.625rem;
    font-weight: 500;
    text-transform: uppercase;
    letter-spacing: 0.18em;
    color: $color-text-muted;
    opacity: 0.85;
    transition: color $duration-fast $ease-out-expo,
                text-shadow $duration-fast $ease-out-expo;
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
    position: relative;
    display: block;
    padding: 0.4375rem $spacing-md;
    color: $color-text-muted;
    font-size: 0.875rem;
    letter-spacing: 0.02em;
    text-decoration: none;
    transition: color $duration-fast $ease-out-expo,
                background-color $duration-fast $ease-out-expo;

    &:hover {
      background-color: rgba($color-interactive, 0.05);
      color: $color-text;
    }

    &.active {
      color: $color-interactive;

      &::before {
        content: '';
        position: absolute;
        left: $spacing-sm;
        top: 50%;
        width: 5px;
        height: 5px;
        border-radius: 50%;
        transform: translateY(-50%);
        background: $color-interactive;
        box-shadow: 0 0 6px rgba($color-interactive, 0.6);
      }

      /* shift label so the node-dot doesn't overlap it */
      padding-left: calc(#{$spacing-sm} + 14px);
    }
  }

  @media (max-width: 1024px) {
    nav {
      border-right: none;
      border-bottom: 1px solid $color-border;
      padding: $spacing-md 0;
      min-width: 100%;
    }

    .section {
      padding: 0 $spacing-md $spacing-sm;

      & + .section {
        padding-top: $spacing-sm;
      }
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
      padding: $spacing-sm $spacing-md;

      &.active {
        padding-left: calc(#{$spacing-sm} + 14px);
      }
    }
  }
</style>
