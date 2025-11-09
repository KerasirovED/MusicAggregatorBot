
from bot.data_provider import DataProvider
from bot.data_provider.models import Status
from bot.paginator import Paginator
from bot.keyboards import songs_keyboard

from ..keyboards import back_to_get_keyboard_markup


def songs_paginator(data_provider: DataProvider, user_id: int, status: Status):
    songs = data_provider.get_songs_by_song_id_status(user_id, status)

    paginator = Paginator(
        paginator_id='get_song',
        keyboard=songs_keyboard(songs),
        paginator_data=Status.to_str(status),
        bottom_keyboard=back_to_get_keyboard_markup,
        rows_count=5
    )

    return paginator
