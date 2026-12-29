from typing import Any, Dict, List

from .sales_analysis import _get_sales_df


def get_customer_summary():
    df = _get_sales_df()
    if df.empty:
        return {}
    customer_summary = df.groupby('customer_id').agg(
        customer_name=('customer_name', 'first'),
        orders=('order_id', 'nunique'),
        total_spend=('sales', 'sum'),
        avg_order=('sales', 'mean'),
        last_purchase=('order_date', 'max'),
    ).reset_index()
    customer_summary['segment'] = 'Medium Value'
    customer_summary.loc[customer_summary['total_spend'] >= customer_summary['total_spend'].quantile(0.75), 'segment'] = 'High Value'
    customer_summary.loc[customer_summary['total_spend'] <= customer_summary['total_spend'].quantile(0.25), 'segment'] = 'Low Value'
    return customer_summary.to_dict(orient='records')


def get_top_customers() -> List[Dict[str, Any]]:
    summary = get_customer_summary()
    return sorted(summary, key=lambda item: item.get('total_spend', 0), reverse=True)[:10]


def get_customer_segments() -> List[Dict[str, Any]]:
    summary = get_customer_summary()
    segments = {'High Value': 0, 'Medium Value': 0, 'Low Value': 0}
    for row in summary:
        segments[row.get('segment', 'Medium Value')] += 1
    return [{'label': key, 'value': value} for key, value in segments.items()]
