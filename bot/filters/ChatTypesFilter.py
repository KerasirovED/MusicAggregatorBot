
from aiogram.dispatcher.filters import BoundFilter
from aiogram.types import Message, ChatType


class ChatTypesFilter(BoundFilter):
    key = "chat_types"

    def __init__(self, chat_types: list[ChatType]):
        self.chat_types = chat_types

    async def check(self, message: Message):
        return message.chat.type in self.chat_types
