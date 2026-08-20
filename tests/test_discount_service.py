# """折扣服务测试"""

# import pytest
# from src.discount_service import calculate_discount, create_order


# class TestCalculateDiscount:
#     """calculate_discount 函数测试"""

#     def test_regular_user_no_discount(self):
#         """普通用户不享受折扣"""
#         assert calculate_discount("regular", 500) == 500

#     def test_regular_user_large_order_no_discount(self):
#         """普通用户大额订单也不享受折扣"""
#         assert calculate_discount("regular", 2000) == 2000

#     def test_vip_user_small_order_no_discount(self):
#         """VIP 用户小额订单不享受折扣"""
#         assert calculate_discount("VIP", 500) == 500

#     def test_vip_user_boundary_1000_no_discount(self):
#         """VIP 用户金额等于 1000 不享受折扣（需严格大于）"""
#         assert calculate_discount("VIP", 1000) == 1000

#     def test_vip_user_large_order_gets_discount(self):
#         """VIP 用户大额订单应享受 9 折优惠"""
#         assert calculate_discount("VIP", 1200) == 1080

#     def test_vip_user_just_above_boundary(self):
#         """VIP 用户金额略高于 1000"""
#         assert calculate_discount("VIP", 1001) == 900.9

#     def test_negative_amount_raises_error(self):
#         """负数金额应抛出异常"""
#         with pytest.raises(ValueError):
#             calculate_discount("regular", -100)

#     def test_zero_amount(self):
#         """零金额不享受折扣"""
#         assert calculate_discount("VIP", 0) == 0


# class TestCreateOrder:
#     """create_order 函数测试"""

#     def test_create_order_regular_user(self):
#         """普通用户创建订单"""
#         order = create_order("ORD001", "alice", 500, "regular")
#         assert order["amount"] == 500
#         assert order["discount"] == 0
#         assert order["final_price"] == 500

#     def test_create_order_vip_user_large_order(self):
#         """VIP 用户大额订单创建"""
#         order = create_order("ORD002", "bob", 1200, "VIP")
#         assert order["amount"] == 1200
#         assert order["final_price"] == 1080
#         assert order["discount"] == 120

#     def test_create_order_default_user_type(self):
#         """默认用户类型为 regular"""
#         order = create_order("ORD003", "charlie", 800)
#         assert order["final_price"] == 800

"""折扣服务测试"""

import pytest

from src.discount_service import calculate_discount, create_order


class TestCalculateDiscount:
    """calculate_discount 函数测试"""

    def test_regular_user_no_discount(self):
        """普通用户不享受折扣"""
        assert calculate_discount("regular", 500) == 500

    def test_regular_user_large_order_no_discount(self):
        """普通用户大额订单也不享受折扣"""
        assert calculate_discount("regular", 2000) == 2000

    def test_vip_user_small_order_no_discount(self):
        """VIP 用户小额订单不享受折扣"""
        assert calculate_discount("VIP", 500) == 500

    def test_vip_user_boundary_1000_no_discount(self):
        """VIP 用户金额等于 1000 不享受折扣（需严格大于）"""
        assert calculate_discount("VIP", 1000) == 1000

    def test_vip_user_large_order_gets_discount(self):
        """[回归] VIP 用户大额订单(1200)应享受 9 折优惠 -> 1080（原始 bug 返回 95 折 1140）"""
        assert calculate_discount("VIP", 1200) == pytest.approx(1080)

    def test_vip_user_just_above_boundary(self):
        """[回归] VIP 用户金额 1001 应应用 9 折 -> 900.9"""
        assert calculate_discount("VIP", 1001) == pytest.approx(900.9)

    def test_negative_amount_raises_error(self):
        """负数金额应抛出异常"""
        with pytest.raises(ValueError):
            calculate_discount("regular", -100)

    def test_zero_amount(self):
        """零金额不享受折扣"""
        assert calculate_discount("VIP", 0) == 0


class TestCreateOrder:
    """create_order 函数测试"""

    def test_create_order_regular_user(self):
        """普通用户创建订单"""
        order = create_order("ORD001", "alice", 500, "regular")

        assert order["amount"] == 500
        assert order["discount"] == 0
        assert order["final_price"] == 500

    def test_create_order_vip_user_large_order(self):
        """[回归] VIP 用户大额订单创建：final_price 1080，discount 120"""
        order = create_order("ORD002", "bob", 1200, "VIP")

        assert order["amount"] == 1200
        assert order["final_price"] == pytest.approx(1080)
        assert order["discount"] == pytest.approx(120)

    def test_create_order_default_user_type(self):
        """默认用户类型为 regular"""
        order = create_order("ORD003", "charlie", 800)

        assert order["final_price"] == 800