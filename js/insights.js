async function initInsightsPage() {
  try {
    const response = await apiRequest('/api/insights');
    const container = document.getElementById('insightsContainer');
    if (!container) return;
    if (!response.data || !response.data.length) {
      container.innerHTML = '<div class="alert alert-info">No insights available yet.</div>';
      return;
    }
    container.innerHTML = response.data.map(item => `
      <div class="panel-card p-4 mb-3">
        <div class="d-flex justify-content-between align-items-center mb-2">
          <h5 class="mb-0">${item.title}</h5>
          <span class="badge bg-primary">Insight</span>
        </div>
        <p><strong>Description:</strong> ${item.description}</p>
        <p><strong>Impact:</strong> ${item.impact}</p>
        <p><strong>Recommendation:</strong> ${item.recommendation}</p>
      </div>
    `).join('');
  } catch (error) {
    console.error(error);
  }
}

window.addEventListener('DOMContentLoaded', initInsightsPage);
