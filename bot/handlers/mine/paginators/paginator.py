
from sqlalchemy import Engine

from bot.data_provider import DataProvider
from bot.keyboards.songs_keyboard import songs_keyboard
from bot.paginator import Paginator


def paginator(data_provider: DataProvider, user_id: int):
    songs = data_provider.get_user_songs(user_id)
    keyboard = songs_keyboard(songs)
    return Paginator('mine', keyboard, rows_count=10)
