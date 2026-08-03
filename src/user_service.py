"""用户服务"""

from .models import User
from .user_repository import UserRepository


class UserService:
    """用户管理服务"""

    def __init__(self, repository: UserRepository):
        self.repository = repository

    def register_user(self, username: str, user_type: str = "regular") -> User:
        """
        注册新用户。

        Args:
            username: 用户名
            user_type: 用户类型，默认 "regular"

        Returns:
            创建的 User 对象

        Raises:
            ValueError: 用户名已存在或为空
        """
        if not username or not username.strip():
            raise ValueError("用户名不能为空")

        if self.repository.exists(username):
            raise ValueError(f"用户 '{username}' 已存在")

        user = User(username=username, user_type=user_type)
        self.repository.insert(user)
        return user

    def get_user(self, username: str) -> User:
        """
        获取用户信息。

        Args:
            username: 用户名

        Returns:
            User 对象

        Raises:
            ValueError: 用户不存在
        """
        user = self.repository.find_by_username(username)
        if user is None:
            raise ValueError(f"用户 '{username}' 不存在")
        return user
