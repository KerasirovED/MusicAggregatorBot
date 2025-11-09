
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from bot.data_provider.models import Status, Song


def song_info_keyboard(song: Song, current_status: Status, page: int, paginator_data: str):
    keyboard = []

    if song.link:
        keyboard.append([InlineKeyboardButton('Ссыль', url=song.link)])

    listened = InlineKeyboardButton('Прослушал', callback_data=f"change_status:{song.song_id}:{Status.to_str(Status.Listened)}")
    fifty_fifty = InlineKeyboardButton('50/50', callback_data=f"change_status:{song.song_id}:{Status.to_str(Status.FiftyFifty)}")
    unlistened = InlineKeyboardButton('Непрослушал', callback_data=f"change_status:{song.song_id}:{Status.to_str(Status.Unlistened)}")

    for button in [listened, fifty_fifty, unlistened]:
        button.callback_data += f':{page}:{paginator_data}'

    match current_status:
        case Status.Unlistened:
            keyboard.append([listened, fifty_fifty])
        case Status.FiftyFifty:
            keyboard.append([listened, unlistened])
        case Status.Listened:
            keyboard.append([fifty_fifty, unlistened])

    keyboard.append([InlineKeyboardButton('Назад', callback_data=f'back_to_paginator:{page}:{paginator_data}')])

    return InlineKeyboardMarkup(1, keyboard)
