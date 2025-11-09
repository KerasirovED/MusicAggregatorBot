
from aiogram.types import CallbackQuery

from ...keyboards import song_info_keyboard


async def mine_delete(call: CallbackQuery):
    prefix, song_id, page = call.data.split(':')
    song_id = int(song_id)
    page = int(page)

    song = call.bot.data_provider.get_song_by_song_id(song_id)

    keyboard = song_info_keyboard(song, page, True)

    await call.message.edit_text(f'Ты уверен, что хочешь удалить {song.song_name}?', reply_markup=keyboard)
