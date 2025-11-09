
from aiogram.types import CallbackQuery
from ...keyboards import song_info_keyboard


async def mine_delete_no(call: CallbackQuery):
    prefix, song_id, page = call.data.split(':')
    song_id = int(song_id)
    page = int(page)

    song = call.bot.data_provider.get_song_by_song_id(song_id)

    await call.message.edit_reply_markup(song_info_keyboard(song, page))
