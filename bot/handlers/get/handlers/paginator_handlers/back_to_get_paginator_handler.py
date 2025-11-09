
from aiogram.types import CallbackQuery
from bot.handlers.get.misc import process_back_to_get
from bot.paginator import PaginatorKeyboardCallbackData


async def back_to_get_paginator_handler(call: CallbackQuery, paginator, data: PaginatorKeyboardCallbackData):
    await process_back_to_get(call, data.button_data)
