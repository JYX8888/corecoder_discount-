"""用户数据仓储"""

from typing import Dict, Optional
from .models import User


class UserRepository:
    """用户仓储——内存存储实现"""

    def __init__(self):
        self._users: Dict[str, User] = {}

    def exists(self, username: str) -> bool:
        """检查用户是否已存在"""
        return username in self._users

    def insert(self, user: User) -> None:
        """插入新用户"""
        self._users[user.username] = user

    def find_by_username(self, username: str) -> Optional[User]:
        """根据用户名查找用户"""
        return self._users.get(username)

    def count(self) -> int:
        """返回用户总数"""
        return len(self._users)

    def delete(self, username: str) -> bool:
        """删除用户，返回是否成功"""
        if username in self._users:
            del self._users[username]
            return True
        return False
