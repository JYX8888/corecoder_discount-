"""数据模型定义"""

from dataclasses import dataclass, field
from typing import Optional
from datetime import datetime


@dataclass
class User:
    """用户"""
    username: str
    user_type: str = "regular"  # "regular" 或 "VIP"
    created_at: datetime = field(default_factory=datetime.now)


@dataclass
class Order:
    """订单"""
    order_id: str
    username: str
    amount: float
    discount: float = 0.0
    final_price: float = 0.0
    created_at: datetime = field(default_factory=datetime.now)
