const API_BASE = 'http://127.0.0.1:5000';

function formatCurrency(value) {
  const numeric = Number(value || 0);
  return new Intl.NumberFormat('en-IN', {
    style: 'currency',
    currency: 'INR',
    maximumFractionDigits: 2,
  }).format(numeric);
}

function formatNumber(value) {
  return new Intl.NumberFormat('en-IN').format(Number(value || 0));
}

function setDarkMode() {
  const isDark = localStorage.getItem('retailpulse-theme') === 'dark';
  document.body.classList.toggle('dark-mode', isDark);
  const toggle = document.getElementById('themeToggle');
  if (toggle) {
    toggle.innerHTML = isDark ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
  }
}

function toggleTheme() {
  const isDark = document.body.classList.toggle('dark-mode');
  localStorage.setItem('retailpulse-theme', isDark ? 'dark' : 'light');
  const toggle = document.getElementById('themeToggle');
  if (toggle) {
    toggle.innerHTML = isDark ? '<i class="fa-solid fa-sun"></i>' : '<i class="fa-solid fa-moon"></i>';
  }
}

if (document.getElementById('themeToggle')) {
  document.getElementById('themeToggle').addEventListener('click', toggleTheme);
}

setDarkMode();

async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_BASE}${endpoint}`, {
    headers: { 'Content-Type': 'application/json', ...(options.headers || {}) },
    ...options,
  });

  if (!response.ok) {
    const payload = await response.json().catch(() => ({}));
    throw new Error(payload.error || 'API request failed');
  }

  return response.json();
}

window.addEventListener('DOMContentLoaded', () => {
  const landingRevenue = document.getElementById('landingRevenue');
  const landingOrders = document.getElementById('landingOrders');
  const landingProfit = document.getElementById('landingProfit');
  const landingCustomers = document.getElementById('landingCustomers');

  if (landingRevenue) {
    apiRequest('/api/dashboard')
      .then(({ data }) => {
        landingRevenue.textContent = formatCurrency(data.total_revenue);
        landingOrders.textContent = formatNumber(data.total_orders);
        landingProfit.textContent = formatCurrency(data.total_profit);
        landingCustomers.textContent = formatNumber(data.total_customers);
      })
      .catch((error) => console.error(error));
  }
});
