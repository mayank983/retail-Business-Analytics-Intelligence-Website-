async function initInventoryPage() {
  try {
    const response = await apiRequest('/api/inventory');
    const data = response.data;
    document.getElementById('invTotal').textContent = formatNumber(data.total_inventory || 0);
    document.getElementById('invValue').textContent = formatCurrency(data.inventory_value || 0);
    document.getElementById('invLow').textContent = formatNumber(data.low_stock_products || 0);
    document.getElementById('invOut').textContent = formatNumber(data.out_of_stock_products || 0);
  } catch (error) {
    console.error(error);
  }
}

window.addEventListener('DOMContentLoaded', initInventoryPage);
