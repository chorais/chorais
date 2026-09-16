/**
 * Stability Envelope Adapter
 *
 * Provides API integration and state management for stability envelope monitoring
 * in Presence UI. Handles:
 * - Envelope status queries
 * - Breach history
 * - SLO compliance tracking
 * - Drift detection results
 * - Distributed consistency status
 */

class StabilityEnvelopeAdapter {
  /**
   * Get overall envelope status across all subsystems
   * @returns {Promise<Object>} Envelope status with breaches and metrics
   */
  async getEnvelopeStatus() {
    const response = await fetch('/api/stability/envelope/status');
    if (!response.ok) {
      throw new Error(`Failed to get envelope status: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get detailed envelope status for a specific subsystem
   * @param {string} subsystem - Subsystem name (routing, schema, certification, etc.)
   * @returns {Promise<Object>} Subsystem envelope details
   */
  async getSubsystemEnvelope(subsystem) {
    const response = await fetch(`/api/stability/envelope/subsystem/${subsystem}`);
    if (!response.ok) {
      throw new Error(`Failed to get subsystem envelope: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get recent envelope breaches
   * @param {number} limit - Number of recent breaches to return
   * @returns {Promise<Array>} List of breach records
   */
  async getRecentBreaches(limit = 20) {
    const response = await fetch(`/api/stability/envelope/breaches?limit=${limit}`);
    if (!response.ok) {
      throw new Error(`Failed to get breaches: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get SLO compliance status
   * @param {string} subsystem - Optional subsystem filter
   * @returns {Promise<Object>} SLO compliance metrics
   */
  async getSLOCompliance(subsystem = null) {
    const url = subsystem
      ? `/api/stability/slo/compliance?subsystem=${subsystem}`
      : '/api/stability/slo/compliance';
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Failed to get SLO compliance: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get SLO violations
   * @param {number} limit - Number of violations to return
   * @returns {Promise<Array>} List of SLO violations
   */
  async getSLOViolations(limit = 20) {
    const response = await fetch(`/api/stability/slo/violations?limit=${limit}`);
    if (!response.ok) {
      throw new Error(`Failed to get SLO violations: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get drift detection results
   * @param {string} subsystem - Optional subsystem filter
   * @returns {Promise<Array>} List of drift detections
   */
  async getDriftDetections(subsystem = null) {
    const url = subsystem
      ? `/api/stability/drift?subsystem=${subsystem}`
      : '/api/stability/drift';
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Failed to get drift detections: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get distributed consistency status
   * @param {string} partitionId - Optional partition filter
   * @returns {Promise<Object>} Consistency status
   */
  async getDistributedConsistency(partitionId = null) {
    const url = partitionId
      ? `/api/stability/distributed/consistency?partition=${partitionId}`
      : '/api/stability/distributed/consistency';
    const response = await fetch(url);
    if (!response.ok) {
      throw new Error(`Failed to get consistency status: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get envelope breach statistics
   * @returns {Promise<Object>} Breach statistics by severity
   */
  async getBreachStatistics() {
    const response = await fetch('/api/stability/envelope/stats');
    if (!response.ok) {
      throw new Error(`Failed to get breach statistics: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Get historical envelope status over time
   * @param {number} hoursBack - Number of hours to look back
   * @returns {Promise<Array>} Historical status points
   */
  async getHistoricalStatus(hoursBack = 24) {
    const response = await fetch(`/api/stability/envelope/history?hours=${hoursBack}`);
    if (!response.ok) {
      throw new Error(`Failed to get historical status: ${response.statusText}`);
    }
    return response.json();
  }

  /**
   * Format breach severity for display
   * @param {string} severity - Severity level
   * @returns {string} Formatted severity label
   */
  formatSeverity(severity) {
    const severityMap = {
      'OK': '✓ OK',
      'INFO': 'ℹ Info',
      'WARN': '⚠ Warning',
      'ERROR': '✗ Error',
      'CRITICAL': '❌ Critical',
    };
    return severityMap[severity] || severity;
  }

  /**
   * Get color for severity level
   * @param {string} severity - Severity level
   * @returns {string} CSS color value
   */
  getSeverityColor(severity) {
    const colorMap = {
      'OK': '#4caf50',
      'INFO': '#2196f3',
      'WARN': '#ff9800',
      'ERROR': '#f57c00',
      'CRITICAL': '#d32f2f',
    };
    return colorMap[severity] || '#999';
  }

  /**
   * Format metric value with appropriate unit
   * @param {number} value - Metric value
   * @param {string} unit - Unit of measurement
   * @returns {string} Formatted value
   */
  formatMetricValue(value, unit) {
    if (unit === 'ms') {
      if (value < 1) return `${(value * 1000).toFixed(0)}µs`;
      if (value < 1000) return `${value.toFixed(1)}ms`;
      return `${(value / 1000).toFixed(2)}s`;
    }

    if (unit === 'ops/sec') {
      if (value < 1000) return `${value.toFixed(0)} ops/s`;
      if (value < 1000000) return `${(value / 1000).toFixed(1)}K ops/s`;
      return `${(value / 1000000).toFixed(1)}M ops/s`;
    }

    if (unit === '%') {
      return `${value.toFixed(1)}%`;
    }

    if (unit === 'sec') {
      if (value < 0.001) return `${(value * 1000000).toFixed(0)}µs`;
      if (value < 1) return `${(value * 1000).toFixed(0)}ms`;
      return `${value.toFixed(2)}s`;
    }

    return `${value.toFixed(2)}${unit}`;
  }

  /**
   * Format timestamp for display
   * @param {string} timestamp - ISO timestamp
   * @returns {string} Formatted timestamp
   */
  formatTimestamp(timestamp) {
    const date = new Date(timestamp);
    return date.toLocaleString();
  }

  /**
   * Format timestamp as relative time (e.g., "5 minutes ago")
   * @param {string} timestamp - ISO timestamp
   * @returns {string} Relative time
   */
  formatRelativeTime(timestamp) {
    const date = new Date(timestamp);
    const now = new Date();
    const diffMs = now - date;
    const diffMins = Math.floor(diffMs / 60000);
    const diffHours = Math.floor(diffMs / 3600000);
    const diffDays = Math.floor(diffMs / 86400000);

    if (diffMins < 1) return 'just now';
    if (diffMins < 60) return `${diffMins} minute${diffMins > 1 ? 's' : ''} ago`;
    if (diffHours < 24) return `${diffHours} hour${diffHours > 1 ? 's' : ''} ago`;
    if (diffDays < 7) return `${diffDays} day${diffDays > 1 ? 's' : ''} ago`;
    return this.formatTimestamp(timestamp);
  }

  /**
   * Get subsystem display name
   * @param {string} subsystemId - Subsystem identifier
   * @returns {string} Display name
   */
  getSubsystemDisplayName(subsystemId) {
    const nameMap = {
      'routing': 'Routing',
      'schema': 'Schema',
      'certification': 'Certification',
      'provenance': 'Provenance',
      'fastlane': 'Fastlane',
      'chaos': 'Chaos',
      'performance': 'Performance',
      'observability': 'Observability',
      'governance': 'Governance',
      'safety': 'Safety',
      'distributed_consistency': 'Distributed Consistency',
    };
    return nameMap[subsystemId] || subsystemId;
  }

  /**
   * Get icon for subsystem
   * @param {string} subsystemId - Subsystem identifier
   * @returns {string} Emoji/icon
   */
  getSubsystemIcon(subsystemId) {
    const iconMap = {
      'routing': '🛣️',
      'schema': '📋',
      'certification': '🔒',
      'provenance': '📜',
      'fastlane': '⚡',
      'chaos': '🌪️',
      'performance': '📈',
      'observability': '👁️',
      'governance': '⚖️',
      'safety': '🛡️',
      'distributed_consistency': '🔄',
    };
    return iconMap[subsystemId] || '•';
  }

  /**
   * Calculate compliance percentage from envelope evaluation
   * @param {Object} evaluation - Evaluation result
   * @returns {number} Compliance percentage (0-100)
   */
  calculateCompliance(evaluation) {
    const total = evaluation.metrics_evaluated || 1;
    const passing = evaluation.metrics_ok || 0;
    return (passing / total) * 100;
  }

  /**
   * Determine overall health based on breaches
   * @param {Object} evaluation - Evaluation result
   * @returns {string} Health status (OK, WARN, ERROR, CRITICAL)
   */
  determineHealth(evaluation) {
    if (evaluation.metrics_critical > 0) return 'CRITICAL';
    if (evaluation.metrics_error > 0) return 'ERROR';
    if (evaluation.metrics_warn > 0) return 'WARN';
    return 'OK';
  }
}

export default new StabilityEnvelopeAdapter();

export { StabilityEnvelopeAdapter };
