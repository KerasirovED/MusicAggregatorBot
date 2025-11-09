
from aiogram.dispatcher.middlewares import BaseMiddleware
from aiogram.types import Message

from bot.data_provider.PostgresDataProvider import PostgresDataProvider


class SaveUserToDatabaseMiddleware(BaseMiddleware):
    def __init__(self):
        super().__init__()

    async def on_process_message(self, message: Message, data: dict):
        data_provider = message.bot.data_provider

        if isinstance(data_provider, PostgresDataProvider):
            data_provider.insert_user(message.from_user.id)