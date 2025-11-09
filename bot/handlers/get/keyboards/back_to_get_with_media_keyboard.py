
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

back_to_get_with_media_button = InlineKeyboardButton('Назад', callback_data='back_to_get_with_media')
back_to_get_with_media_keyboard = [[back_to_get_with_media_button]]
back_to_get_with_media_keyboard_markup = InlineKeyboardMarkup(inline_keyboard=back_to_get_with_media_keyboard)
