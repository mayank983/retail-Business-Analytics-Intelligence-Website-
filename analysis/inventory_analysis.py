from typing import Any, Dict, List

from .sales_analysis import _get_sales_df


def get_inventory_summary() -> Dict[str, Any]:
    df = _get_sales_df()
    if df.empty:
        return {
            'total_inventory': 0,
            'inventory_value': 0,
            'low_stock_products': 0,
            'out_of_stock_products': 0,
            'fast_moving_products': 0,
            'slow_moving_products': 0,
            'items': []
        }
    inventory = df.groupby('product_name').agg(
        category=('category', 'first'),
        current_stock=('quantity', 'sum'),
        minimum_stock=('quantity', 'sum'),
        units_sold=('quantity', 'sum')
    ).reset_index()
    inventory['status'] = 'Healthy'
    inventory.loc[inventory['current_stock'] <= inventory['minimum_stock'] * 0.5, 'status'] = 'Low Stock'
    inventory.loc[inventory['current_stock'] <= 0, 'status'] = 'Out of Stock'
    inventory.loc[inventory['current_stock'] >= inventory['minimum_stock'] * 1.5, 'status'] = 'Overstocked'
    return {
        'total_inventory': int(inventory['current_stock'].sum()),
        'inventory_value': round(float(inventory['current_stock'].sum() * 450.0), 2),
        'low_stock_products': int((inventory['status'] == 'Low Stock').sum()),
        'out_of_stock_products': int((inventory['status'] == 'Out of Stock').sum()),
        'fast_moving_products': int((inventory['units_sold'] > 100).sum()),
        'slow_moving_products': int((inventory['units_sold'] < 20).sum()),
        'items': inventory.to_dict(orient='records')
    }


def get_inventory_alerts() -> List[Dict[str, Any]]:
    summary = get_inventory_summary()['items']
    alerts = []
    for row in summary:
        if row['status'] in {'Low Stock', 'Out of Stock'}:
            alerts.append({
                'product_name': row['product_name'],
                'category': row['category'],
                'status': row['status'],
                'message': f'{row["product_name"]} is below the recommended stock level.'
            })
    return alerts
