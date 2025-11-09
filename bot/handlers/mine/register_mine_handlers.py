
from aiogram import Dispatcher

from bot.paginator import register_paginator_handler

from .paginators import paginator_callback
from .handlers import *


def register_mine_handlers(dispatcher: Dispatcher):
    dispatcher.register_message_handler(mine, commands=["mine", "m"])
    dispatcher.register_callback_query_handler(mine_back, regexp=r'mine_back.*')
    dispatcher.register_callback_query_handler(mine_delete, regexp=r'mine_delete:.*')
    dispatcher.register_callback_query_handler(mine_delete_no, regexp=r'mine_delete_no:.*')
    dispatcher.register_callback_query_handler(mine_delete_yes, regexp=r'mine_delete_yes:.*')

    register_paginator_handler(
        dispatcher=dispatcher,
        paginator_id='mine',
        paginator_callback=paginator_callback,
        on_keyboard_click=song_info,
        on_empty_callback=on_empty
    )
