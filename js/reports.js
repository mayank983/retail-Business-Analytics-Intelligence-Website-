async function generateReport() {
  try {
    const response = await apiRequest('/api/generate-report', {
      method: 'POST',
      body: JSON.stringify({ report_type: 'executive' })
    });
    const output = document.getElementById('reportOutput');
    output.innerHTML = `
      <h4>Executive Summary</h4>
      <p><strong>Status:</strong> ${response.data.status}</p>
      <p><strong>Generated At:</strong> ${response.data.generated_at}</p>
      <p><strong>Message:</strong> ${response.data.message}</p>
      <ul>
        <li>Sales Performance: trending upward with strong category momentum.</li>
        <li>Product Performance: revenue leaders continue to outperform others.</li>
        <li>Regional Performance: selected regions show above-average growth.</li>
        <li>Inventory: stock monitoring should prioritize low-stock SKUs.</li>
      </ul>
    `;
  } catch (error) {
    console.error(error);
  }
}

window.addEventListener('DOMContentLoaded', () => {
  document.getElementById('generateReportBtn')?.addEventListener('click', generateReport);
});
