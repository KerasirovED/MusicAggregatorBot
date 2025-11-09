
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from bot.data_provider.PostgresDataProvider.models import Song


def songs_keyboard(songs: list[Song]):
    if not songs:
        return InlineKeyboardMarkup()

    keyboard = list(map(lambda song: [InlineKeyboardButton(song.song_name, callback_data=str(song.song_id))], songs))
    return InlineKeyboardMarkup(1, keyboard)
