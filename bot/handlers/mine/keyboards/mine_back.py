
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def mine_back_button(page):
    return InlineKeyboardButton('Назад', callback_data=f'mine_back:{page}')


def mine_back_markup(page):
    button = mine_back_button(page)
    keyboard = [[button]]
    return InlineKeyboardMarkup(1, keyboard)
