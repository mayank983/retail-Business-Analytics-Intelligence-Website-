async function initForecastingPage() {
  try {
    const response = await apiRequest('/api/forecast');
    const data = response.data;
    const labels = data.historical_sales.map(item => item.label || 'N/A');
    const historicalValues = data.historical_sales.map(item => Number(item.value || 0));
    const forecastValues = data.forecasted_sales.map(item => Number(item.value || 0));
    const fullLabels = [...labels, ...data.forecasted_sales.map(item => item.label || 'Forecast')];
    const fullValues = [...historicalValues, ...forecastValues];
    new Chart(document.getElementById('forecastChart'), {
      type: 'line',
      data: {
        labels: fullLabels,
        datasets: [{
          label: 'Sales',
          data: fullValues,
          borderColor: '#2563eb',
          backgroundColor: 'rgba(37,99,235,0.15)',
          tension: 0.3,
          fill: true,
        }]
      },
      options: { responsive: true, maintainAspectRatio: false }
    });
  } catch (error) {
    console.error(error);
  }
}

window.addEventListener('DOMContentLoaded', initForecastingPage);
