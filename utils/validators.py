import csv
import os


def validate_csv_columns(file_path: str):
    required_columns = [
        'Order_ID', 'Order_Date', 'Customer_ID', 'Customer_Name', 'Product_ID', 'Product_Name',
        'Category', 'Subcategory', 'Quantity', 'Sales', 'Cost', 'Profit', 'Discount', 'Region',
        'State', 'City', 'Payment_Method', 'Customer_Segment'
    ]
    try:
        with open(file_path, 'r', newline='', encoding='utf-8') as csv_file:
            reader = csv.reader(csv_file)
            header = next(reader, None)
            if header is None:
                return {'valid': False, 'message': 'CSV file is empty.'}
            missing = [col for col in required_columns if col not in header]
            if missing:
                return {'valid': False, 'message': f'Missing required columns: {missing}'}
            return {'valid': True, 'message': 'CSV validation passed.'}
    except Exception as exc:
        return {'valid': False, 'message': f'Invalid CSV format: {exc}'}


def validate_filters(filters):
    allowed = {'start_date', 'end_date', 'category', 'region', 'state', 'product', 'payment_method', 'customer_segment', 'city'}
    invalid = [key for key in filters.keys() if key not in allowed]
    if invalid:
        raise ValueError(f'Invalid filter parameters: {invalid}')
    return True
