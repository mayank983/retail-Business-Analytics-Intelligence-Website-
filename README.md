# RetailPulse – Retail Business Analytics & Intelligence Website

RetailPulse is a full-stack retail analytics project designed for final-year college demonstration. It combines a Flask backend, MySQL persistence, Pandas/NumPy-based analytics, and a professional dashboard built with HTML, CSS, Bootstrap, JavaScript, and Chart.js.

## Project Overview

This project simulates a real retail intelligence platform where the business can:

- Store retail sales records in MySQL
- Upload CSV datasets
- Validate and clean data
- Analyze sales, customers, products, regions, inventory, and profit
- View KPI cards and charts
- Forecast sales using simple historical models
- Generate business insights
- Export and review data

## Features

- Modern BI dashboard UI
- Responsive navigation and dark mode
- REST API layer using Flask
- Pandas and NumPy analytics
- MySQL database structure
- CSV upload and validation flow
- Sales, product, customer, regional, inventory, and profit analytics
- Forecasting and insight generation
- Data explorer and reporting sections

## Architecture

User -> HTML/CSS/JS -> Flask API -> Pandas + NumPy -> MySQL -> Analytics Results -> Charts/KPIs

## Technology Stack

- Frontend: HTML5, CSS3, JavaScript, Bootstrap 5, Chart.js, Font Awesome
- Backend: Python 3, Flask
- Analytics: Pandas, NumPy
- Database: MySQL
- Other: python-dotenv, mysql-connector-python, reportlab

## Folder Structure

retailpulse/
├── backend/
│   ├── app.py
│   ├── config.py
│   ├── database.py
│   ├── models.py
│   ├── requirements.txt
│   ├── analysis/
│   │   ├── sales_analysis.py
│   │   ├── product_analysis.py
│   │   ├── customer_analysis.py
│   │   ├── profit_analysis.py
│   │   ├── inventory_analysis.py
│   │   └── forecasting.py
│   ├── routes/
│   ├── uploads/
│   └── utils/
│       ├── data_cleaning.py
│       └── validators.py
├── frontend/
│   ├── index.html
│   ├── dashboard.html
│   ├── sales.html
│   ├── products.html
│   ├── customers.html
│   ├── regions.html
│   ├── inventory.html
│   ├── profit.html
│   ├── forecasting.html
│   ├── insights.html
│   ├── explorer.html
│   ├── reports.html
│   ├── about.html
│   ├── css/
│   ├── js/
│   └── assets/
├── database/
│   ├── schema.sql
│   └── sample_data.sql
├── dataset/
│   └── retail_sales.csv
├── .env.example
├── .gitignore
├── README.md
└── .

## Database Setup

1. Install MySQL Server.
2. Create a database named retailpulse.
3. Run the schema script:

mysql -u root -p < database/schema.sql

4. Optionally load sample data:

mysql -u root -p < database/sample_data.sql

## MySQL Setup

Create a .env file in the project root using the template in .env.example.

Example:

DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=retailpulse
DB_PORT=3306
SECRET_KEY=your_secret_key

## Python Setup

From the project root:

cd retailpulse/backend
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

## How to Run Backend

1. Activate the virtual environment.
2. Configure your .env file.
3. Ensure MySQL is running.
4. Start the Flask app:

python app.py

The API will run at http://127.0.0.1:5000.

## How to Run Frontend

Open the frontend folder in VS Code and launch the static HTML pages using Live Server or open them directly in the browser.

Recommended for demonstration:

- Open [frontend/dashboard.html](frontend/dashboard.html) via Live Server.

## API Documentation

Common endpoints:

- GET /api/dashboard
- GET /api/sales
- GET /api/sales/monthly
- GET /api/sales/category
- GET /api/sales/region
- GET /api/products
- GET /api/customers
- GET /api/customers/top
- GET /api/customers/segments
- GET /api/regions
- GET /api/inventory
- GET /api/profit
- GET /api/forecast
- GET /api/insights
- GET /api/data
- POST /api/upload
- GET /api/export
- POST /api/generate-report

## Dataset Format

The expected CSV columns are:

Order_ID, Order_Date, Customer_ID, Customer_Name, Product_ID, Product_Name, Category, Subcategory, Quantity, Sales, Cost, Profit, Discount, Region, State, City, Payment_Method, Customer_Segment

## Screenshots

Add screenshots of the dashboard, sales analytics, inventory, and reports pages in a screenshots folder for a demonstration presentation.

## Future Enhancements

- Add authentication and role-based access
- Support production-scale forecasting models
- Add cron-based scheduled jobs
- Extend reporting with PDF export
- Build multi-user analytics workflows

## Troubleshooting

- If the backend fails to connect to MySQL, verify the .env settings and whether the MySQL service is running.
- If CSV upload fails, ensure the file includes the required column names exactly.
- If Chart.js does not render, confirm the backend returns valid JSON and the browser console shows no API errors.
- If Live Server cannot open pages, ensure the project is served from a folder with the .html files available.

## Final Note

This project is intended to run locally in VS Code and can be used as a final-year demonstration of a full-stack retail analytics website built around real data analysis and BI dashboards.
