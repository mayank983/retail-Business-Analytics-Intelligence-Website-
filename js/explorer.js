async function initExplorerPage() {
  try {
    const response = await apiRequest('/api/data');
    const rows = response.data || [];
    const table = document.getElementById('explorerTable');
    if (!table) return;
    if (!rows.length) {
      table.innerHTML = '<div class="alert alert-info">No data available.</div>';
      return;
    }
    const headers = ['Order ID', 'Order Date', 'Customer', 'Product', 'Category', 'Quantity', 'Sales', 'Cost', 'Profit', 'Discount', 'Region', 'State', 'City', 'Payment Method'];
    const rowsHtml = rows.slice(0, 20).map(row => `
      <tr>
        <td>${row.order_id || ''}</td>
        <td>${row.order_date || ''}</td>
        <td>${row.customer_name || row.customer_id || ''}</td>
        <td>${row.product_name || ''}</td>
        <td>${row.category || ''}</td>
        <td>${row.quantity || 0}</td>
        <td>${formatCurrency(row.sales || 0)}</td>
        <td>${formatCurrency(row.cost || 0)}</td>
        <td>${formatCurrency(row.profit || 0)}</td>
        <td>${formatCurrency(row.discount || 0)}</td>
        <td>${row.region || ''}</td>
        <td>${row.state || ''}</td>
        <td>${row.city || ''}</td>
        <td>${row.payment_method || ''}</td>
      </tr>
    `).join('');

    table.innerHTML = `
      <thead><tr>${headers.map(h => `<th>${h}</th>`).join('')}</tr></thead>
      <tbody>${rowsHtml}</tbody>
    `;
  } catch (error) {
    console.error(error);
  }
}

window.addEventListener('DOMContentLoaded', initExplorerPage);
