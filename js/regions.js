async function initRegionsPage() {
  try {
    const [salesRes, profitRes] = await Promise.all([
      apiRequest('/api/sales/region'),
      apiRequest('/api/profit')
    ]);
    renderChart('regionalSalesChart', salesRes.data, 'bar');
    renderChart('regionalProfitChart', profitRes.data ? [{ label: 'Gross Profit', value: profitRes.data.gross_profit }] : [], 'doughnut');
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
        data: values,
        backgroundColor: ['#2563eb', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6'],
        borderWidth: 1,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

window.addEventListener('DOMContentLoaded', initRegionsPage);
