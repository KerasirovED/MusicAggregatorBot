
from aiogram.types import CallbackQuery
from bot.handlers.get.misc import process_back_to_get


async def back_to_get_callback_handler(call: CallbackQuery):
    await process_back_to_get(call, call.data)
