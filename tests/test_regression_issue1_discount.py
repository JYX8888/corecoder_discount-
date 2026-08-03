"""Issue #1 回归测试：VIP 大额订单折扣应为 9 折（*0.9），而非 9.5 折（*0.95）。

原始 bug：`src/discount_service.py` 中 VIP 大额订单折扣写成了 `amount * 0.95`，
导致：
- VIP 1200 元订单实际返回 1140（9.5 折），期望 1080（9 折）。
本文件中的回归测试在原始（未修复）代码上必须 FAIL，在修复后代码上必须 PASS，
完整覆盖 Issue #1 的验收标准（9 折、严格大于 1000、普通用户不享受）。
"""

import pytest

from src.discount_service import calculate_discount, create_order


class TestIssue1Regression:
    """针对 Issue #1 的回归测试"""

    def test_vip_1200_discount_is_nine_percent_off(self):
        """验收 1：VIP 1200 元订单应为 9 折 -> 1080（原始代码返回 1140，此测试将失败）"""
        assert calculate_discount("VIP", 1200) == 1080

    def test_vip_1001_discount_is_nine_percent_off(self):
        """验收 2：VIP 1001 元订单（刚好大于边界）应打 9 折 -> 900.9"""
        assert calculate_discount("VIP", 1001) == pytest.approx(900.9)

    def test_vip_1000_no_discount(self):
        """验收 3：VIP 金额等于 1000 元不应用折扣（需严格大于 1000）"""
        assert calculate_discount("VIP", 1000) == 1000

    def test_regular_user_no_vip_discount(self):
        """验收 4：普通用户一律不应用 VIP 折扣（即使大额订单）"""
        assert calculate_discount("regular", 1200) == 1200

    def test_create_order_vip_1200_final_price_1080(self):
        """create_order 中 VIP 1200 元订单最终价格应为 1080"""
        order = create_order("REG001", "bob", 1200, "VIP")
        assert order["final_price"] == 1080
        assert order["discount"] == 120
