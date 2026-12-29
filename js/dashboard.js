async function loadDashboard() {
  try {
    const response = await apiRequest('/api/dashboard');
    const data = response.data;

    document.getElementById('kpiRevenue').textContent = formatCurrency(data.total_revenue);
    document.getElementById('kpiOrders').textContent = formatNumber(data.total_orders);
    document.getElementById('kpiProfit').textContent = formatCurrency(data.total_profit);
    document.getElementById('kpiCustomers').textContent = formatNumber(data.total_customers);
    document.getElementById('kpiAOV').textContent = formatCurrency(data.average_order_value);
    document.getElementById('kpiMargin').textContent = `${data.profit_margin}%`;
    document.getElementById('kpiProducts').textContent = formatNumber(data.total_products);
    document.getElementById('kpiQuantity').textContent = formatNumber(data.total_quantity_sold);

    const monthlyData = await apiRequest('/api/sales/monthly');
    const categoryData = await apiRequest('/api/sales/category');
    const regionData = await apiRequest('/api/sales/region');
    const paymentData = await apiRequest('/api/sales?limit=10');

    renderBarChart('monthlyRevenueChart', monthlyData.data, 'Revenue', '#2563eb');
    renderBarChart('categoryChart', categoryData.data, 'Sales', '#22c55e');
    renderBarChart('regionChart', regionData.data, 'Sales', '#8b5cf6');
    renderDoughnutChart('paymentChart', paymentData.data.slice(0, 4), 'Payment');
  } catch (error) {
    console.error(error);
  }
}

function renderBarChart(canvasId, data, label, color) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;

  const labels = data.map(item => item.label || item.month || item.region || item.category || 'N/A');
  const values = data.map(item => Number(item.value || item.sales || 0));

  new Chart(canvas, {
    type: 'bar',
    data: {
      labels,
      datasets: [{
        label,
        data: values,
        backgroundColor: color,
        borderRadius: 8,
      }]
    },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } } }
  });
}

function renderDoughnutChart(canvasId, data, label) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;

  const labels = data.map(item => item.payment_method || item.label || 'Unknown');
  const values = data.map(item => Number(item.sales || item.value || 0));

  new Chart(canvas, {
    type: 'doughnut',
    data: {
      labels,
      datasets: [{
        label,
        data: values,
        backgroundColor: ['#3b82f6', '#22c55e', '#f59e0b', '#ef4444']
      }]
    },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

window.addEventListener('DOMContentLoaded', loadDashboard);
