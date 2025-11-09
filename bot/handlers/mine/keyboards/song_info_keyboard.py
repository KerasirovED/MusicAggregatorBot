from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.data_provider.PostgresDataProvider.models import Song
from .mine_back import mine_back_button


def song_info_keyboard(song: Song, page: int, are_you_sure=False):
    row_width = 2 if are_you_sure else 1
    markup = InlineKeyboardMarkup(row_width)

    if song.link:
        markup.row(InlineKeyboardButton('Ссыль', url=song.link))

    if are_you_sure:
        markup.add(
            InlineKeyboardButton('Да', callback_data=f'mine_delete_yes:{song.song_id}:{page}'),
            InlineKeyboardButton('Нет', callback_data=f'mine_delete_no:{song.song_id}:{page}')
        )
    else:
        markup.row(InlineKeyboardButton('Удалить', callback_data=f'mine_delete:{song.song_id}:{page}'))

    markup.row(mine_back_button(page))

    return markup
