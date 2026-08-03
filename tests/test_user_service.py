"""用户服务测试"""

import pytest
from src.user_repository import UserRepository
from src.user_service import UserService


class TestUserRepository:
    """UserRepository 测试"""

    def test_insert_and_exists(self):
        """插入用户后可以查到"""
        repo = UserRepository()
        from src.models import User
        repo.insert(User(username="alice"))
        assert repo.exists("alice") is True

    def test_not_exists(self):
        """未插入的用户查不到"""
        repo = UserRepository()
        assert repo.exists("nobody") is False

    def test_count(self):
        """用户计数"""
        repo = UserRepository()
        from src.models import User
        repo.insert(User(username="alice"))
        repo.insert(User(username="bob"))
        assert repo.count() == 2

    def test_delete(self):
        """删除用户"""
        repo = UserRepository()
        from src.models import User
        repo.insert(User(username="alice"))
        assert repo.delete("alice") is True
        assert repo.exists("alice") is False

    def test_delete_nonexistent(self):
        """删除不存在的用户返回 False"""
        repo = UserRepository()
        assert repo.delete("nobody") is False

    def test_find_by_username(self):
        """根据用户名查找"""
        repo = UserRepository()
        from src.models import User
        repo.insert(User(username="alice", user_type="VIP"))
        user = repo.find_by_username("alice")
        assert user is not None
        assert user.user_type == "VIP"

    def test_find_nonexistent(self):
        """查找不存在的用户返回 None"""
        repo = UserRepository()
        assert repo.find_by_username("nobody") is None


class TestUserService:
    """UserService 测试"""

    def test_register_user(self):
        """注册用户"""
        repo = UserRepository()
        service = UserService(repo)
        user = service.register_user("alice")
        assert user.username == "alice"
        assert user.user_type == "regular"

    def test_register_vip_user(self):
        """注册 VIP 用户"""
        repo = UserRepository()
        service = UserService(repo)
        user = service.register_user("bob", user_type="VIP")
        assert user.user_type == "VIP"

    def test_register_duplicate_raises_error(self):
        """重复注册抛出异常"""
        repo = UserRepository()
        service = UserService(repo)
        service.register_user("alice")
        with pytest.raises(ValueError, match="已存在"):
            service.register_user("alice")

    def test_register_empty_username_raises_error(self):
        """空用户名抛出异常"""
        repo = UserRepository()
        service = UserService(repo)
        with pytest.raises(ValueError, match="不能为空"):
            service.register_user("")

    def test_get_user(self):
        """获取用户"""
        repo = UserRepository()
        service = UserService(repo)
        service.register_user("alice", user_type="VIP")
        user = service.get_user("alice")
        assert user.username == "alice"
        assert user.user_type == "VIP"

    def test_get_nonexistent_user_raises_error(self):
        """获取不存在的用户抛出异常"""
        repo = UserRepository()
        service = UserService(repo)
        with pytest.raises(ValueError, match="不存在"):
            service.get_user("nobody")
