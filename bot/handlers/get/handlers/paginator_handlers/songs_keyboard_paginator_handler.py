
from aiogram.types import CallbackQuery
from bot.handlers.get.misc import edit_text_with_song_info
from bot.paginator import PaginatorKeyboardCallbackData, Paginator


async def songs_keyboard_paginator_handler(
        call: CallbackQuery,
        paginator: Paginator,
        data: PaginatorKeyboardCallbackData
):
    song_id = int(data.button_data)
    await edit_text_with_song_info(call, song_id, data.page, data.paginator_data)
