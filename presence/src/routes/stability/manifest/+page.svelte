<script lang="ts">
import { onMount } from 'svelte';
import { fetchSurfaceState, type SurfaceState } from '$lib/api/surface';
import SurfaceUnknown from '$lib/components/SurfaceUnknown.svelte';

interface ManifestMetadata {
  release_id: string;
  version: string;
  release_type: string;
  description: string;
  authors: string[];
  stability_envelope_version: string;
  certification_level: number;
  status: string;
}

interface ComponentEntry {
  component_id: string;
  component_version: string;
  component_type: string;
  certification_level: number;
  compatibility_matrix: Record<string, string>;
}

interface CertificationStatus {
  certification_level: number;
  validation_state: string;
  trust_score: number;
  chain_integrity_verified: boolean;
  revocation_state: string;
}

interface ProvenanceInfo {
  chain_root: string;
  replay_determinism_verified: boolean;
  chain_completeness: boolean;
  ordering_invariants: string[];
}

interface ManifestData {
  manifest_id: string;
  metadata: ManifestMetadata;
  components: ComponentEntry[];
  certification: CertificationStatus;
  provenance: ProvenanceInfo;
  is_frozen: boolean;
  frameworks: {
    envelope: { profile: Record<string, any>; compliance: Record<string, any> };
    drift: { profile: Record<string, any>; compliance: Record<string, any> };
    consistency: { profile: Record<string, any>; compliance: Record<string, any> };
    slo: { requirements: Record<string, any>; compliance: Record<string, any> };
    governance: { constraints: Record<string, any>; compliance: Record<string, any> };
  };
}

let manifest: ManifestData | null = null;
let loading = true;
let error = '';
// Truthful-unknown (DEMO-AL:1-P6-OPEN-01): a 404 for the release manifest
// renders UNKNOWN — no manifest is invented here.
let unknownReason = '';
let selectedTab = 'overview';
let autoRefresh = true;
let refreshInterval = 5000;

const certificationLevels = {
  0: 'Uncertified',
  1: 'Basic Validation',
  2: 'Schema Compatible',
  3: 'Routing Compatible',
  4: 'Distributed Compatible',
  5: 'Mission Critical'
};

const validationStates = {
  valid: 'text-green-600',
  invalid: 'text-red-600',
  expired: 'text-yellow-600',
  revoked: 'text-red-700'
};

const frameWorkStatusColors = {
  true: 'bg-green-100 text-green-800',
  false: 'bg-red-100 text-red-800'
};

async function loadManifest() {
  try {
    loading = true;
    error = '';
    unknownReason = '';

    const state: SurfaceState<ManifestData> = await fetchSurfaceState<ManifestData>(
      '/api/release/manifest',
      (payload) => payload as ManifestData
    );
    if (state.kind === 'data') {
      manifest = state.data;
    } else if (state.kind === 'unknown') {
      unknownReason = state.reason;
      manifest = null;
    } else {
      error = state.reason;
      manifest = null;
    }
  } catch (err) {
    error = err instanceof Error ? err.message : 'Unknown error';
    manifest = null;
  } finally {
    loading = false;
  }
}

function getCertificationLabel(level: number): string {
  return certificationLevels[level as keyof typeof certificationLevels] || 'Unknown';
}

function getValidationStateColor(state: string): string {
  return validationStates[state as keyof typeof validationStates] || 'text-gray-600';
}

function getFrameworkStatusClass(status: boolean): string {
  return frameWorkStatusColors[String(status) as keyof typeof frameWorkStatusColors];
}

function formatDate(dateString: string): string {
  try {
    return new Date(dateString).toLocaleString();
  } catch {
    return dateString;
  }
}

onMount(() => {
  loadManifest();
  
  if (autoRefresh) {
    const interval = setInterval(loadManifest, refreshInterval);
    return () => clearInterval(interval);
  }
});
</script>

<div class="p-6 bg-gray-50 min-h-screen">
  {#if unknownReason}
    <SurfaceUnknown
      title="Release manifest"
      reason={unknownReason}
      detail="No release manifest evidence source is served by the operator origin. No manifest is invented here."
    />
  {:else if error}
    <div class="mb-6 p-4 bg-red-100 border border-red-400 text-red-700 rounded">
      <p class="font-bold">Error Loading Manifest</p>
      <p>{error}</p>
      <button
        on:click={loadManifest}
        class="mt-2 px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700"
      >
        Retry
      </button>
    </div>
  {/if}

  {#if loading}
    <div class="flex items-center justify-center p-8">
      <p class="text-gray-600">Loading release manifest...</p>
    </div>
  {:else if manifest}
    <!-- Header -->
    <div class="mb-6 bg-white rounded-lg shadow p-6">
      <div class="flex justify-between items-start mb-4">
        <div>
          <h1 class="text-3xl font-bold text-gray-900">{manifest.metadata.release_id}</h1>
          <p class="text-gray-600 mt-1">{manifest.metadata.description}</p>
        </div>
        <div class="text-right">
          <div class="flex items-center gap-2 justify-end mb-2">
            <span class="text-sm font-semibold text-gray-700">v{manifest.metadata.version}</span>
            {#if manifest.is_frozen}
              <span class="px-3 py-1 bg-blue-100 text-blue-800 rounded text-sm font-bold">
                🔒 FROZEN
              </span>
            {/if}
          </div>
          <p class="text-sm text-gray-500">Type: {manifest.metadata.release_type}</p>
        </div>
      </div>
      
      <!-- Certification Badge -->
      <div class="flex items-center gap-2">
        <span class="text-sm font-semibold text-gray-700">Certification Level:</span>
        <span class="px-3 py-1 bg-green-100 text-green-800 rounded font-bold">
          Level {manifest.certification.certification_level}: {getCertificationLabel(manifest.certification.certification_level)}
        </span>
      </div>
    </div>

    <!-- Navigation Tabs -->
    <div class="mb-6 border-b border-gray-200 bg-white rounded-t-lg">
      <div class="flex gap-2 p-4">
        <button
          on:click={() => (selectedTab = 'overview')}
          class={`px-4 py-2 font-semibold ${
            selectedTab === 'overview'
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          Overview
        </button>
        <button
          on:click={() => (selectedTab = 'components')}
          class={`px-4 py-2 font-semibold ${
            selectedTab === 'components'
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          Components ({manifest.components.length})
        </button>
        <button
          on:click={() => (selectedTab = 'certification')}
          class={`px-4 py-2 font-semibold ${
            selectedTab === 'certification'
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          Certification
        </button>
        <button
          on:click={() => (selectedTab = 'provenance')}
          class={`px-4 py-2 font-semibold ${
            selectedTab === 'provenance'
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          Provenance
        </button>
        <button
          on:click={() => (selectedTab = 'frameworks')}
          class={`px-4 py-2 font-semibold ${
            selectedTab === 'frameworks'
              ? 'text-blue-600 border-b-2 border-blue-600'
              : 'text-gray-600 hover:text-gray-900'
          }`}
        >
          Frameworks
        </button>
      </div>
    </div>

    <!-- Content -->
    <div class="bg-white rounded-b-lg shadow">
      <!-- Overview Tab -->
      {#if selectedTab === 'overview'}
        <div class="p-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-6 mb-6">
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Release Information</h3>
              <dl class="space-y-2 text-sm">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Release ID:</dt>
                  <dd class="font-mono text-gray-900">{manifest.metadata.release_id}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Version:</dt>
                  <dd class="font-mono text-gray-900">{manifest.metadata.version}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Type:</dt>
                  <dd class="text-gray-900">{manifest.metadata.release_type}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Status:</dt>
                  <dd class="text-gray-900">{manifest.metadata.status}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Authors:</dt>
                  <dd class="text-gray-900">{manifest.metadata.authors.join(', ')}</dd>
                </div>
              </dl>
            </div>

            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Stability & Compliance</h3>
              <dl class="space-y-2 text-sm">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Certification:</dt>
                  <dd class="font-bold text-green-600">{getCertificationLabel(manifest.certification.certification_level)}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Trust Score:</dt>
                  <dd class="text-gray-900">{(manifest.certification.trust_score * 100).toFixed(1)}%</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Validation State:</dt>
                  <dd class={`font-bold ${getValidationStateColor(manifest.certification.validation_state)}`}>
                    {manifest.certification.validation_state}
                  </dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">RC Freeze:</dt>
                  <dd class={manifest.is_frozen ? 'text-blue-600 font-bold' : 'text-gray-600'}>
                    {manifest.is_frozen ? '🔒 Frozen' : '🔓 Unfrozen'}
                  </dd>
                </div>
              </dl>
            </div>
          </div>

          <!-- Quick Stats -->
          <div class="grid grid-cols-1 md:grid-cols-4 gap-4">
            <div class="bg-blue-50 border border-blue-200 rounded p-4">
              <p class="text-3xl font-bold text-blue-600">{manifest.components.length}</p>
              <p class="text-sm text-gray-600 mt-1">Components</p>
            </div>
            <div class="bg-green-50 border border-green-200 rounded p-4">
              <p class="text-3xl font-bold text-green-600">✓</p>
              <p class="text-sm text-gray-600 mt-1">All Frameworks</p>
            </div>
            <div class="bg-purple-50 border border-purple-200 rounded p-4">
              <p class="text-3xl font-bold text-purple-600">5</p>
              <p class="text-sm text-gray-600 mt-1">Integrations</p>
            </div>
            <div class="bg-orange-50 border border-orange-200 rounded p-4">
              <p class="text-lg font-bold text-orange-600">{manifest.metadata.stability_envelope_version}</p>
              <p class="text-sm text-gray-600 mt-1">Envelope Ver</p>
            </div>
          </div>
        </div>
      {/if}

      <!-- Components Tab -->
      {#if selectedTab === 'components'}
        <div class="p-6">
          <div class="overflow-x-auto">
            <table class="w-full text-sm">
              <thead class="bg-gray-100 border-b">
                <tr>
                  <th class="px-4 py-2 text-left font-bold text-gray-900">Component ID</th>
                  <th class="px-4 py-2 text-left font-bold text-gray-900">Type</th>
                  <th class="px-4 py-2 text-left font-bold text-gray-900">Version</th>
                  <th class="px-4 py-2 text-left font-bold text-gray-900">Cert Level</th>
                </tr>
              </thead>
              <tbody>
                {#each manifest.components as component}
                  <tr class="border-b hover:bg-gray-50">
                    <td class="px-4 py-2 font-mono text-gray-900">{component.component_id}</td>
                    <td class="px-4 py-2 text-gray-600">{component.component_type}</td>
                    <td class="px-4 py-2 text-gray-900">{component.component_version}</td>
                    <td class="px-4 py-2">
                      <span class="px-2 py-1 bg-blue-100 text-blue-800 rounded text-xs font-bold">
                        Level {component.certification_level}
                      </span>
                    </td>
                  </tr>
                {/each}
              </tbody>
            </table>
          </div>
        </div>
      {/if}

      <!-- Certification Tab -->
      {#if selectedTab === 'certification'}
        <div class="p-6">
          <div class="space-y-4">
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Certification Status</h3>
              <dl class="space-y-3 text-sm">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Certification Level:</dt>
                  <dd class="font-bold text-green-600">{getCertificationLabel(manifest.certification.certification_level)}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Validation State:</dt>
                  <dd class={`font-bold ${getValidationStateColor(manifest.certification.validation_state)}`}>
                    {manifest.certification.validation_state}
                  </dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Trust Score:</dt>
                  <dd class="text-gray-900">{(manifest.certification.trust_score * 100).toFixed(1)}%</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Chain Integrity:</dt>
                  <dd class={manifest.certification.chain_integrity_verified ? 'text-green-600 font-bold' : 'text-red-600 font-bold'}>
                    {manifest.certification.chain_integrity_verified ? '✓ Verified' : '✗ Not Verified'}
                  </dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Revocation State:</dt>
                  <dd class="text-gray-900">{manifest.certification.revocation_state}</dd>
                </div>
              </dl>
            </div>
          </div>
        </div>
      {/if}

      <!-- Provenance Tab -->
      {#if selectedTab === 'provenance'}
        <div class="p-6">
          <div class="space-y-4">
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Provenance Chain</h3>
              <dl class="space-y-3 text-sm">
                <div>
                  <dt class="text-gray-600 font-semibold">Chain Root:</dt>
                  <dd class="font-mono text-gray-900 mt-1">{manifest.provenance.chain_root}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Replay Determinism:</dt>
                  <dd class={manifest.provenance.replay_determinism_verified ? 'text-green-600 font-bold' : 'text-red-600 font-bold'}>
                    {manifest.provenance.replay_determinism_verified ? '✓ Verified' : '✗ Not Verified'}
                  </dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Chain Completeness:</dt>
                  <dd class={manifest.provenance.chain_completeness ? 'text-green-600 font-bold' : 'text-red-600 font-bold'}>
                    {manifest.provenance.chain_completeness ? '✓ Complete' : '✗ Incomplete'}
                  </dd>
                </div>
                {#if manifest.provenance.ordering_invariants.length > 0}
                  <div>
                    <dt class="text-gray-600 font-semibold">Ordering Invariants:</dt>
                    <dd class="mt-1">
                      <div class="flex flex-wrap gap-2">
                        {#each manifest.provenance.ordering_invariants as invariant}
                          <span class="px-2 py-1 bg-purple-100 text-purple-800 rounded text-xs">
                            {invariant}
                          </span>
                        {/each}
                      </div>
                    </dd>
                  </div>
                {/if}
              </dl>
            </div>
          </div>
        </div>
      {/if}

      <!-- Frameworks Tab -->
      {#if selectedTab === 'frameworks'}
        <div class="p-6">
          <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
            <!-- Envelope -->
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Stability Envelope</h3>
              <div class={`px-3 py-1 rounded text-sm font-bold inline-block ${getFrameworkStatusClass(manifest.frameworks.envelope.compliance.compliant)}`}>
                {manifest.frameworks.envelope.compliance.compliant ? '✓ Compliant' : '✗ Non-Compliant'}
              </div>
              <dl class="space-y-2 text-sm mt-3">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Profile:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.envelope.profile.profile_name}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Metrics Covered:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.envelope.compliance.metrics_covered}</dd>
                </div>
              </dl>
            </div>

            <!-- Drift Detection -->
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Drift Detection</h3>
              <div class={`px-3 py-1 rounded text-sm font-bold inline-block ${getFrameworkStatusClass(manifest.frameworks.drift.compliance.compliant)}`}>
                {manifest.frameworks.drift.compliance.compliant ? '✓ Compliant' : '✗ Non-Compliant'}
              </div>
              <dl class="space-y-2 text-sm mt-3">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Version:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.drift.compliance.drift_version}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Rules Configured:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.drift.compliance.rules_count}</dd>
                </div>
              </dl>
            </div>

            <!-- Consistency -->
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">Distributed Consistency</h3>
              <div class={`px-3 py-1 rounded text-sm font-bold inline-block ${getFrameworkStatusClass(manifest.frameworks.consistency.compliance.compliant)}`}>
                {manifest.frameworks.consistency.compliance.compliant ? '✓ Compliant' : '✗ Non-Compliant'}
              </div>
              <dl class="space-y-2 text-sm mt-3">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Version:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.consistency.compliance.version}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Subsystems:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.consistency.compliance.subsystems_covered}</dd>
                </div>
              </dl>
            </div>

            <!-- SLO Enforcement -->
            <div class="border border-gray-200 rounded p-4">
              <h3 class="font-bold text-gray-900 mb-3">SLO Enforcement</h3>
              <div class={`px-3 py-1 rounded text-sm font-bold inline-block ${getFrameworkStatusClass(manifest.frameworks.slo.compliance.compliant)}`}>
                {manifest.frameworks.slo.compliance.compliant ? '✓ Compliant' : '✗ Non-Compliant'}
              </div>
              <dl class="space-y-2 text-sm mt-3">
                <div class="flex justify-between">
                  <dt class="text-gray-600">SLOs Defined:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.slo.compliance.slos_defined}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Compliance Required:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.slo.compliance.slo_compliance_required ? 'Yes' : 'No'}</dd>
                </div>
              </dl>
            </div>

            <!-- Governance -->
            <div class="border border-gray-200 rounded p-4 md:col-span-2">
              <h3 class="font-bold text-gray-900 mb-3">Governance</h3>
              <div class={`px-3 py-1 rounded text-sm font-bold inline-block ${getFrameworkStatusClass(manifest.frameworks.governance.compliance.compliant)}`}>
                {manifest.frameworks.governance.compliance.compliant ? '✓ Compliant' : '✗ Non-Compliant'}
              </div>
              <dl class="space-y-2 text-sm mt-3">
                <div class="flex justify-between">
                  <dt class="text-gray-600">Approval Required:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.governance.compliance.approval_required ? 'Yes' : 'No'}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Approvers:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.governance.compliance.approvers_count}</dd>
                </div>
                <div class="flex justify-between">
                  <dt class="text-gray-600">Non-Overrideable:</dt>
                  <dd class="text-gray-900">{manifest.frameworks.governance.compliance.non_overrideable_count} constraints</dd>
                </div>
              </dl>
            </div>
          </div>
        </div>
      {/if}
    </div>

    <!-- Auto-refresh Controls -->
    <div class="mt-6 p-4 bg-white rounded-lg shadow flex items-center gap-4">
      <label class="flex items-center gap-2">
        <input type="checkbox" bind:checked={autoRefresh} class="rounded" />
        <span class="text-sm text-gray-700">Auto-refresh every {refreshInterval / 1000}s</span>
      </label>
      <button
        on:click={loadManifest}
        class="ml-auto px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      >
        Refresh Now
      </button>
    </div>
  {:else if !(error || unknownReason)}
    <div class="text-center p-8">
      <p class="text-gray-600">No manifest data available</p>
      <button
        on:click={loadManifest}
        class="mt-4 px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700"
      >
        Load Manifest
      </button>
    </div>
  {/if}
</div>

<style>
  :global(body) {
  }
</style>
