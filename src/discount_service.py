"""折扣计算服务"""


def calculate_discount(user_type: str, amount: float) -> float:
    """
    根据用户类型和订单金额计算折扣后价格。

    折扣规则：
    - VIP 用户订单金额严格大于 1000 元时，享受 9 折优惠（即打 10% 折扣）
    - 其他情况不应用折扣

    Args:
        user_type: 用户类型，"VIP" 或 "regular"
        amount: 订单原始金额

    Returns:
        折扣后的价格
    """
    if amount < 0:
        raise ValueError("订单金额不能为负数")

    if user_type == "VIP" and amount > 1000:
        # VIP 用户大额订单折扣（9 折，即打 10% 折扣）
        return amount * 0.9

    return amount


def create_order(order_id: str, username: str, amount: float,
                 user_type: str = "regular") -> dict:
    """
    创建订单，自动计算折扣。

    Args:
        order_id: 订单 ID
        username: 用户名
        amount: 订单原始金额
        user_type: 用户类型

    Returns:
        订单信息字典
    """
    final_price = calculate_discount(user_type, amount)
    discount = amount - final_price

    return {
        "order_id": order_id,
        "username": username,
        "amount": amount,
        "discount": discount,
        "final_price": final_price,
    }
