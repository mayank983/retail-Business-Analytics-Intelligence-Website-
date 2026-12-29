async function initProductsPage() {
  try {
    const [{ data: revenue }, { data: profit }, { data: categoryRevenue }, { data: categoryProfit }] = await Promise.all([
      apiRequest('/api/products/top'),
      apiRequest('/api/products/top'),
      apiRequest('/api/products'),
      apiRequest('/api/products'),
    ]);

    renderChart('productRevenueChart', revenue.slice(0, 5), 'bar');
    renderChart('productProfitChart', profit.slice(0, 5), 'bar');
    renderChart('categoryRevenueChart', categoryRevenue.slice(0, 5), 'doughnut');
    renderChart('categoryProfitChart', categoryProfit.slice(0, 5), 'polarArea');
  } catch (error) {
    console.error(error);
  }
}

function renderChart(canvasId, data, type) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const labels = data.map(item => item.product_name || item.category || item.label || 'N/A');
  const values = data.map(item => Number(item.revenue || item.profit || item.sales || item.value || 0));
  new Chart(canvas, {
    type,
    data: {
      labels,
      datasets: [{
        data: values,
        backgroundColor: ['#2563eb', '#22c55e', '#f59e0b', '#ef4444', '#8b5cf6'],
        borderColor: '#ffffff',
        borderWidth: 1,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

window.addEventListener('DOMContentLoaded', initProductsPage);
