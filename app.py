import os
from datetime import datetime

from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
from werkzeug.utils import secure_filename

from config import config
from database import create_mysql_connection, error_response, safe_json, table_exists
from utils.data_cleaning import clean_retail_dataframe
from utils.validators import validate_csv_columns
from analysis.sales_analysis import (
    calculate_dashboard_metrics,
    get_monthly_sales,
    get_sales_by_category,
    get_sales_by_region,
    get_sales_by_state,
    get_sales_by_payment_method,
    get_sales_by_customer_segment,
    get_sales_detail,
    get_filtered_sales,
)
from analysis.product_analysis import get_products_summary, get_top_products, get_product_charts
from analysis.customer_analysis import get_customer_summary, get_customer_segments, get_top_customers
from analysis.inventory_analysis import get_inventory_summary, get_inventory_alerts
from analysis.profit_analysis import get_profit_summary, get_profit_charts
from analysis.forecasting import get_forecast_summary
from analysis.sales_analysis import generate_business_insights


app = Flask(__name__)
app.config['SECRET_KEY'] = config.SECRET_KEY
CORS(app)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_FOLDER = os.path.join(BASE_DIR, 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER


@app.route('/')
def index():
    return jsonify({"success": True, "message": "RetailPulse API is running."})


@app.route('/api/dashboard', methods=['GET'])
def dashboard():
    try:
        data = calculate_dashboard_metrics()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/sales', methods=['GET'])
def sales_api():
    try:
        filters = request.args.to_dict(flat=True)
        results = get_filtered_sales(filters)
        return jsonify(safe_json(results))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/sales/monthly', methods=['GET'])
def monthly_sales_api():
    try:
        filters = request.args.to_dict(flat=True)
        data = get_monthly_sales(filters)
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/sales/category', methods=['GET'])
def sales_category_api():
    try:
        filters = request.args.to_dict(flat=True)
        data = get_sales_by_category(filters)
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/sales/region', methods=['GET'])
def sales_region_api():
    try:
        filters = request.args.to_dict(flat=True)
        data = get_sales_by_region(filters)
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/products', methods=['GET'])
def products_api():
    try:
        data = get_products_summary()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/products/top', methods=['GET'])
def products_top_api():
    try:
        data = get_top_products()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/customers', methods=['GET'])
def customers_api():
    try:
        data = get_customer_summary()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/customers/top', methods=['GET'])
def customers_top_api():
    try:
        data = get_top_customers()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/customers/segments', methods=['GET'])
def customers_segments_api():
    try:
        data = get_customer_segments()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/regions', methods=['GET'])
def regions_api():
    try:
        conn = create_mysql_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM regions ORDER BY region_name")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/inventory', methods=['GET'])
def inventory_api():
    try:
        data = get_inventory_summary()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/profit', methods=['GET'])
def profit_api():
    try:
        data = get_profit_summary()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/forecast', methods=['GET'])
def forecast_api():
    try:
        data = get_forecast_summary()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/insights', methods=['GET'])
def insights_api():
    try:
        data = generate_business_insights()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/data', methods=['GET'])
def data_api():
    try:
        conn = create_mysql_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM sales ORDER BY order_date DESC LIMIT 100")
        data = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify(safe_json(data))
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/upload', methods=['POST'])
def upload_csv():
    try:
        if 'file' not in request.files:
            return jsonify(error_response('CSV file is required.', 400))
        file = request.files['file']
        if file.filename == '':
            return jsonify(error_response('No file selected.', 400))
        if not file.filename.lower().endswith('.csv'):
            return jsonify(error_response('Only CSV files are allowed.', 400))

        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        validation = validate_csv_columns(filepath)
        if not validation['valid']:
            os.remove(filepath)
            return jsonify(error_response(validation['message'], 400))

        cleaned_df = clean_retail_dataframe(filepath)
        if cleaned_df.empty:
            os.remove(filepath)
            return jsonify(error_response('Uploaded dataset is empty after cleaning.', 400))

        conn = create_mysql_connection()
        cursor = conn.cursor()
        for _, row in cleaned_df.iterrows():
            cursor.execute(
                "INSERT INTO sales (order_id, order_date, customer_id, customer_name, product_id, product_name, "
                "category, subcategory, quantity, sales, cost, profit, discount, region, state, city, "
                "payment_method, customer_segment) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)",
                (
                    row['order_id'],
                    row['order_date'],
                    row['customer_id'],
                    row['customer_name'],
                    row['product_id'],
                    row['product_name'],
                    row['category'],
                    row['subcategory'],
                    int(row['quantity']),
                    float(row['sales']),
                    float(row['cost']),
                    float(row['profit']),
                    float(row['discount']),
                    row['region'],
                    row['state'],
                    row['city'],
                    row['payment_method'],
                    row['customer_segment'],
                ),
            )
        conn.commit()
        cursor.close()
        conn.close()

        result = {
            'filename': filename,
            'total_records': int(len(cleaned_df)),
            'valid_records': int(len(cleaned_df)),
            'invalid_records': 0,
            'duplicate_records': 0,
            'missing_values': 0,
        }
        return jsonify({"success": True, "data": result})
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/export', methods=['GET'])
def export_data():
    try:
        conn = create_mysql_connection()
        df = __import__('pandas').read_sql('SELECT * FROM sales ORDER BY order_date DESC', conn)
        conn.close()
        filepath = os.path.join(BASE_DIR, 'uploads', 'retailpulse_export.csv')
        df.to_csv(filepath, index=False)
        return send_file(filepath, as_attachment=True, download_name='retailpulse_export.csv')
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


@app.route('/api/generate-report', methods=['POST'])
def generate_report():
    try:
        payload = request.get_json(silent=True) or {}
        if 'report_type' not in payload:
            payload['report_type'] = 'summary'
        return jsonify({
            "success": True,
            "data": {
                "report_type": payload['report_type'],
                "generated_at": datetime.utcnow().isoformat(),
                "status": "ready",
                "message": "Report generation requested successfully."
            }
        })
    except Exception as exc:
        return jsonify(error_response(str(exc), 500))


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
