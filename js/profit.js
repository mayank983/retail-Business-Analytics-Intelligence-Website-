async function initProfitPage() {
  try {
    const response = await apiRequest('/api/profit');
    const data = response.data;
    const monthly = await apiRequest('/api/sales/monthly');
    renderChart('profitChart', monthly.data, 'line');
    renderChart('profitCategoryChart', [{label: 'Gross Profit', value: data.gross_profit}], 'doughnut');
  } catch (error) {
    console.error(error);
  }
}

function renderChart(canvasId, data, type) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const labels = data.map(item => item.label || 'N/A');
  const values = data.map(item => Number(item.value || 0));
  new Chart(canvas, {
    type,
    data: {
      labels,
      datasets: [{
        label: 'Value',
        data: values,
        backgroundColor: ['#2563eb', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6'],
        borderColor: '#2563eb',
        fill: false,
        tension: 0.3,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

window.addEventListener('DOMContentLoaded', initProfitPage);
