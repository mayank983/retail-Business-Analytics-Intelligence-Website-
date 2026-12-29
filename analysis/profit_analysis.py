from typing import Any, Dict, List

from .sales_analysis import _get_sales_df


def get_profit_summary() -> Dict[str, Any]:
    df = _get_sales_df()
    if df.empty:
        return {
            'revenue': 0,
            'total_cost': 0,
            'gross_profit': 0,
            'profit_margin': 0,
            'avg_profit_per_order': 0,
        }
    revenue = float(df['sales'].sum())
    total_cost = float(df['cost'].sum())
    gross_profit = float(df['profit'].sum())
    margin = (gross_profit / revenue * 100) if revenue else 0
    avg_profit_per_order = gross_profit / df['order_id'].nunique() if df['order_id'].nunique() else 0
    return {
        'revenue': round(revenue, 2),
        'total_cost': round(total_cost, 2),
        'gross_profit': round(gross_profit, 2),
        'profit_margin': round(margin, 2),
        'avg_profit_per_order': round(avg_profit_per_order, 2),
    }


def get_profit_charts() -> Dict[str, Any]:
    df = _get_sales_df()
    if df.empty:
        return {'monthly_profit': [], 'profit_by_category': [], 'profit_by_region': [], 'profit_by_product': []}
    monthly_profit = df.groupby(df['order_date'].dt.to_period('M'))['profit'].sum().reset_index()
    category_profit = df.groupby('category')['profit'].sum().sort_values(ascending=False).reset_index()
    region_profit = df.groupby('region')['profit'].sum().sort_values(ascending=False).reset_index()
    product_profit = df.groupby('product_name')['profit'].sum().sort_values(ascending=False).head(10).reset_index()
    return {
        'monthly_profit': [{'label': str(row[0]), 'value': round(float(row[1]), 2)} for _, row in monthly_profit.iterrows()],
        'profit_by_category': [{'label': row['category'], 'value': round(float(row['profit']), 2)} for _, row in category_profit.iterrows()],
        'profit_by_region': [{'label': row['region'], 'value': round(float(row['profit']), 2)} for _, row in region_profit.iterrows()],
        'profit_by_product': [{'label': row['product_name'], 'value': round(float(row['profit']), 2)} for _, row in product_profit.iterrows()],
    }
