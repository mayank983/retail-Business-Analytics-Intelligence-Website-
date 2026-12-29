async function initSalesPage() {
  try {
    const filters = {};
    const response = await apiRequest('/api/sales', { method: 'GET' });
    const data = response.data;
    if (data.length) {
      const monthlyResponse = await apiRequest('/api/sales/monthly');
      renderChart('monthlyRevenueChart', monthlyResponse.data, 'line');
    }

    const categoryResponse = await apiRequest('/api/sales/category');
    renderChart('categoryChart', categoryResponse.data, 'bar');

    const regionResponse = await apiRequest('/api/sales/region');
    renderChart('regionChart', regionResponse.data, 'bar');

    const paymentResponse = await apiRequest('/api/sales?payment_method=UPI');
    renderChart('paymentChart', paymentResponse.data.slice(0, 5), 'doughnut');

    document.getElementById('applyFilters').addEventListener('click', async () => {
      const params = new URLSearchParams();
      const startDate = document.getElementById('startDate').value;
      const endDate = document.getElementById('endDate').value;
      const category = document.getElementById('categoryFilter').value;
      const region = document.getElementById('regionFilter').value;
      const state = document.getElementById('stateFilter').value;
      const paymentMethod = document.getElementById('paymentFilter').value;
      if (startDate) params.append('start_date', startDate);
      if (endDate) params.append('end_date', endDate);
      if (category) params.append('category', category);
      if (region) params.append('region', region);
      if (state) params.append('state', state);
      if (paymentMethod) params.append('payment_method', paymentMethod);
      const filtered = await apiRequest(`/api/sales?${params.toString()}`);
      console.log(filtered);
    });
  } catch (error) {
    console.error(error);
  }
}

function renderChart(canvasId, data, type) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const labels = data.map(item => item.label || 'N/A');
  const values = data.map(item => Number(item.value || item.sales || 0));
  const config = {
    type,
    data: {
      labels,
      datasets: [{
        label: 'Sales',
        data: values,
        backgroundColor: '#2563eb',
        borderColor: '#2563eb',
        fill: false,
        tension: 0.3,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  };
  if (type === 'doughnut') {
    config.data.datasets[0].backgroundColor = ['#2563eb', '#22c55e', '#f59e0b', '#ef4444'];
  }
  if (type === 'bar') {
    config.data.datasets[0].backgroundColor = '#22c55e';
  }
  new Chart(canvas, config);
}

window.addEventListener('DOMContentLoaded', initSalesPage);
