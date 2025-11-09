
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

back_to_get_button = InlineKeyboardButton('Назад', callback_data='back_to_get')
back_to_get_keyboard = [[back_to_get_button]]
back_to_get_keyboard_markup = InlineKeyboardMarkup(inline_keyboard=back_to_get_keyboard)
