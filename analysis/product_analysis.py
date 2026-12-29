from typing import Any, Dict, List

import pandas as pd

from .sales_analysis import _get_sales_df


def get_products_summary() -> List[Dict[str, Any]]:
    df = _get_sales_df()
    if df.empty:
        return []
    summary = df.groupby('product_name').agg(
        category=('category', 'first'),
        units_sold=('quantity', 'sum'),
        revenue=('sales', 'sum'),
        cost=('cost', 'sum'),
        profit=('profit', 'sum'),
        stock=('quantity', 'sum')
    ).reset_index()
    summary['profit_margin'] = ((summary['profit'] / summary['revenue'].replace(0, 1)) * 100).fillna(0)
    return summary.sort_values('revenue', ascending=False).head(200).to_dict(orient='records')


def get_top_products() -> List[Dict[str, Any]]:
    summary = get_products_summary()
    return sorted(summary, key=lambda row: row.get('revenue', 0), reverse=True)[:10]


def get_product_charts() -> Dict[str, Any]:
    df = _get_sales_df()
    if df.empty:
        return {'revenue': [], 'profit': [], 'category_revenue': [], 'category_profit': []}
    revenue = df.groupby('product_name')['sales'].sum().sort_values(ascending=False).head(10).reset_index()
    profit = df.groupby('product_name')['profit'].sum().sort_values(ascending=False).head(10).reset_index()
    category_revenue = df.groupby('category')['sales'].sum().sort_values(ascending=False).reset_index()
    category_profit = df.groupby('category')['profit'].sum().sort_values(ascending=False).reset_index()
    return {
        'revenue': [{'label': row['product_name'], 'value': round(float(row['sales']), 2)} for _, row in revenue.iterrows()],
        'profit': [{'label': row['product_name'], 'value': round(float(row['profit']), 2)} for _, row in profit.iterrows()],
        'category_revenue': [{'label': row['category'], 'value': round(float(row['sales']), 2)} for _, row in category_revenue.iterrows()],
        'category_profit': [{'label': row['category'], 'value': round(float(row['profit']), 2)} for _, row in category_profit.iterrows()],
    }
