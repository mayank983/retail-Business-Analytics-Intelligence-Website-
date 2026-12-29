async function initCustomersPage() {
  try {
    const [{ data: segments }, { data: topCustomers }] = await Promise.all([
      apiRequest('/api/customers/segments'),
      apiRequest('/api/customers/top'),
    ]);

    renderChart('customerSegmentChart', segments, 'doughnut');
    renderChart('customerSpendingChart', topCustomers.slice(0, 5), 'bar');
  } catch (error) {
    console.error(error);
  }
}

function renderChart(canvasId, data, type) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const labels = data.map(item => item.label || item.customer_name || 'N/A');
  const values = data.map(item => Number(item.value || item.total_spend || 0));
  new Chart(canvas, {
    type,
    data: {
      labels,
      datasets: [{
        label: 'Value',
        data: values,
        backgroundColor: ['#2563eb', '#22c55e', '#ec4899', '#f59e0b', '#8b5cf6'],
        borderRadius: 8,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

window.addEventListener('DOMContentLoaded', initCustomersPage);
