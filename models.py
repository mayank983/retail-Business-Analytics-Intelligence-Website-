from dataclasses import dataclass
from typing import Optional


@dataclass
class RetailSaleRecord:
    order_id: str
    order_date: str
    customer_id: str
    customer_name: str
    product_id: str
    product_name: str
    category: str
    subcategory: str
    quantity: int
    sales: float
    cost: float
    profit: float
    discount: float
    region: str
    state: str
    city: str
    payment_method: str
    customer_segment: str


@dataclass
class InventoryStatus:
    product_name: str
    category: str
    current_stock: int
    minimum_stock: int
    units_sold: int
    status: str
