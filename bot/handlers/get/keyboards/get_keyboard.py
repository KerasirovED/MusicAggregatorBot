
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

unlistened_button = InlineKeyboardButton("Непрослушанное", callback_data="Unlistened")
fifty_fifty_button = InlineKeyboardButton("50/50", callback_data="FiftyFifty")
listened_button = InlineKeyboardButton("Прослушанное", callback_data="Listened")

get_keyboard = [
    [unlistened_button],
    [fifty_fifty_button],
    [listened_button]
]

get_keyboard_markup = InlineKeyboardMarkup(inline_keyboard=get_keyboard)
