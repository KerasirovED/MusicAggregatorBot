from aiogram.types import CallbackQuery

from ...keyboards import mine_back_markup


async def mine_delete_yes(call: CallbackQuery):
    prefix, song_id, page = call.data.split(':')
    song_id = int(song_id)
    page = int(page)

    song = call.bot.data_provider.get_song_by_song_id(song_id)
    call.bot.data_provider.delete_song_by_song_id(song_id)

    await call.message.edit_text(f'Запись {song.song_name} успешно удалена.', reply_markup=mine_back_markup(page))
