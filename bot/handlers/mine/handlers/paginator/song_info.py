
from aiogram.types import CallbackQuery

from bot.paginator import Paginator, PaginatorKeyboardCallbackData
from ...keyboards import song_info_keyboard


async def song_info(call: CallbackQuery, paginator: Paginator, data: PaginatorKeyboardCallbackData):
    song_id = int(data.button_data)
    song = call.bot.data_provider.get_song_by_song_id(song_id)
    keyboard = song_info_keyboard(song, data.page)
    await call.message.edit_text(song.song_name, reply_markup=keyboard)
