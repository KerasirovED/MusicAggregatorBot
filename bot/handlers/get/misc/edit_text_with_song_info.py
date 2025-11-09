
from aiogram.types import CallbackQuery
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..keyboards import song_info_keyboard
from bot.data_provider.models import Song, SongStatus, Status


async def edit_text_with_song_info(call: CallbackQuery, song_id: int, page: int, paginator_data: str):
        song, song_status = call.bot.data_provider.get_song_song_status_by_user_id_song_id(call.from_user.id, song_id)
        artist, song_name = song.song_name.split(' — ')

        try:
            song_added_user = (await call.message.chat.get_member(song.user_id)).user.full_name
        except:
            song_added_user = 'Неизвестный чел, ливнувший из чата'

        message = '\n'.join([
                '👤 Добавил: ' + song_added_user,
                '🎙 Артист: ' + artist,
                '🎵 Песня: ' + song_name,
                '📝 Текущий статус: ' + Status.as_str(song_status)
        ])

        keyboard = song_info_keyboard(song, song_status, page, paginator_data)

        await call.message.edit_caption(message, reply_markup=keyboard)
