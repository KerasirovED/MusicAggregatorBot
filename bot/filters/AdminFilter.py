
from aiogram.dispatcher.filters import BoundFilter
from aiogram.types import Message

from config import Config


class AdminFilter(BoundFilter):
    key = "is_admin"

    def __init__(self, is_admin: bool):
        self.is_admin = is_admin

    async def check(self, message: Message):
        if not self.is_admin:
            return False

        config: Config = message.bot.get("config")
        return message.from_user.id in config.admin_ids
