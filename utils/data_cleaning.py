import os
from typing import Any

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {
    'Order_ID', 'Order_Date', 'Customer_ID', 'Customer_Name', 'Product_ID', 'Product_Name',
    'Category', 'Subcategory', 'Quantity', 'Sales', 'Cost', 'Profit', 'Discount', 'Region',
    'State', 'City', 'Payment_Method', 'Customer_Segment'
}


def clean_retail_dataframe(csv_path: str) -> pd.DataFrame:
    df = pd.read_csv(csv_path)
    required = REQUIRED_COLUMNS
    missing = required.difference(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing))}")

    df = df.copy()
    df.columns = [col.strip().replace(' ', '_') for col in df.columns]
    df = df.rename(columns={
        'Order_ID': 'order_id',
        'Order_Date': 'order_date',
        'Customer_ID': 'customer_id',
        'Customer_Name': 'customer_name',
        'Product_ID': 'product_id',
        'Product_Name': 'product_name',
        'Category': 'category',
        'Subcategory': 'subcategory',
        'Quantity': 'quantity',
        'Sales': 'sales',
        'Cost': 'cost',
        'Profit': 'profit',
        'Discount': 'discount',
        'Region': 'region',
        'State': 'state',
        'City': 'city',
        'Payment_Method': 'payment_method',
        'Customer_Segment': 'customer_segment',
    })

    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    df['quantity'] = pd.to_numeric(df['quantity'], errors='coerce').fillna(0).astype(int)
    df['sales'] = pd.to_numeric(df['sales'], errors='coerce').fillna(0.0)
    df['cost'] = pd.to_numeric(df['cost'], errors='coerce').fillna(0.0)
    df['profit'] = pd.to_numeric(df['profit'], errors='coerce').fillna(0.0)
    df['discount'] = pd.to_numeric(df['discount'], errors='coerce').fillna(0.0)

    df = df.dropna(subset=['order_id', 'customer_id', 'product_id', 'product_name', 'category', 'region', 'state', 'city', 'payment_method'])
    df = df.drop_duplicates(subset=['order_id'])
    df['order_date'] = df['order_date'].dt.strftime('%Y-%m-%d')
    return df.reset_index(drop=True)


def normalize_column_names(columns):
    return [str(col).strip().replace(' ', '_').lower() for col in columns]


def safe_numeric(series: pd.Series, default: float = 0.0) -> pd.Series:
    return pd.to_numeric(series, errors='coerce').fillna(default)
