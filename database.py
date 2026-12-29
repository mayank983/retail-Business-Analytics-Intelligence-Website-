import os
import json
from typing import Any, Dict, List, Optional, Tuple

import mysql.connector
from mysql.connector import Error
from mysql.connector import pooling
import pandas as pd

from config import config


pool = pooling.MySQLConnectionPool(
    pool_name='retailpulse_pool',
    pool_size=5,
    host=config.DB_HOST,
    port=config.DB_PORT,
    user=config.DB_USER,
    password=config.DB_PASSWORD,
    database=config.DB_NAME,
    autocommit=True,
)


def get_connection():
    try:
        conn = pool.get_connection()
        return conn
    except Error as exc:
        raise RuntimeError(f"Database connection failed: {exc}") from exc


def execute_query(query: str, params: Tuple[Any, ...] = ()) -> List[Dict[str, Any]]:
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute(query, params)
        rows = cursor.fetchall()
        return rows
    finally:
        cursor.close()
        conn.close()


def fetch_one(query: str, params: Tuple[Any, ...] = ()) -> Optional[Dict[str, Any]]:
    rows = execute_query(query, params)
    return rows[0] if rows else None


def fetch_dataframe(query: str, params: Tuple[Any, ...] = ()) -> pd.DataFrame:
    conn = get_connection()
    try:
        return pd.read_sql(query, conn, params=params)
    finally:
        conn.close()


def insert_records(table_name: str, columns: List[str], rows: List[Tuple[Any, ...]]) -> int:
    if not rows:
        return 0
    placeholders = ', '.join(['%s'] * len(columns))
    column_list = ', '.join(columns)
    query = f"INSERT INTO {table_name} ({column_list}) VALUES ({placeholders})"
    conn = get_connection()
    cursor = conn.cursor()
    try:
        cursor.executemany(query, rows)
        return cursor.rowcount
    finally:
        cursor.close()
        conn.close()


def table_exists(table_name: str) -> bool:
    query = "SHOW TABLES LIKE %s"
    result = execute_query(query, (table_name,))
    return bool(result)


def create_mysql_connection():
    return mysql.connector.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
        database=config.DB_NAME,
        autocommit=True,
    )


def build_where_clause(filters: Dict[str, Any]) -> Tuple[str, List[Any]]:
    clauses = []
    params: List[Any] = []
    if filters.get('start_date'):
        clauses.append("order_date >= %s")
        params.append(filters['start_date'])
    if filters.get('end_date'):
        clauses.append("order_date <= %s")
        params.append(filters['end_date'])
    if filters.get('category'):
        clauses.append("category = %s")
        params.append(filters['category'])
    if filters.get('region'):
        clauses.append("region = %s")
        params.append(filters['region'])
    if filters.get('state'):
        clauses.append("state = %s")
        params.append(filters['state'])
    if filters.get('product'):
        clauses.append("product_name = %s")
        params.append(filters['product'])
    if filters.get('payment_method'):
        clauses.append("payment_method = %s")
        params.append(filters['payment_method'])
    if filters.get('customer_segment'):
        clauses.append("customer_segment = %s")
        params.append(filters['customer_segment'])
    if filters.get('city'):
        clauses.append("city = %s")
        params.append(filters['city'])
    query = ""
    if clauses:
        query = " WHERE " + " AND ".join(clauses)
    return query, params


def generic_sales_query(filters: Dict[str, Any]) -> Tuple[str, List[Any]]:
    where_clause, params = build_where_clause(filters)
    query = (
        "SELECT order_id, order_date, customer_id, customer_name, product_id, product_name, category, "
        "subcategory, quantity, sales, cost, profit, discount, region, state, city, payment_method, "
        "customer_segment "
        "FROM sales " + where_clause + " ORDER BY order_date DESC"
    )
    return query, params


def safe_json(data: Any) -> Dict[str, Any]:
    return {'success': True, 'data': data}


def error_response(message: str, status_code: int = 400):
    return {'success': False, 'error': message}, status_code
