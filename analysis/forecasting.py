from typing import Any, Dict, List

import numpy as np
import pandas as pd

from .sales_analysis import _get_sales_df


def get_forecast_summary() -> Dict[str, Any]:
    df = _get_sales_df()
    if df.empty:
        return {'historical_sales': [], 'forecasted_sales': [], 'next_month_sales': 0, 'next_3_month_sales': 0}

    monthly = df.groupby(df['order_date'].dt.to_period('M'))['sales'].sum().reset_index()
    monthly['month'] = monthly['order_date'].astype(str)
    values = monthly['sales'].astype(float).to_numpy()
    if len(values) < 2:
        forecast = values.tolist()
        return {'historical_sales': [{'label': str(row['month']), 'value': float(row['sales'])} for _, row in monthly.iterrows()], 'forecasted_sales': [{'label': 'Next Month', 'value': float(np.mean(values))} if len(values) else {'label': 'Next Month', 'value': 0}], 'next_month_sales': float(np.mean(values)) if len(values) else 0, 'next_3_month_sales': float(np.mean(values) * 3) if len(values) else 0}

    x = np.arange(len(values))
    slope, intercept = np.polyfit(x, values, 1)
    forecast_values = [values[-1] + slope * i for i in range(1, 4)]
    hist = [{'label': str(row['month']), 'value': float(row['sales'])} for _, row in monthly.iterrows()]
    forecast = [{'label': f'Forecast {i}', 'value': round(float(val), 2)} for i, val in enumerate(forecast_values, start=1)]
    return {
        'historical_sales': hist,
        'forecasted_sales': forecast,
        'next_month_sales': round(float(forecast_values[0]), 2),
        'next_3_month_sales': round(float(sum(forecast_values[:3])), 2),
    }
