
from aiogram import Dispatcher
from bot.paginator import register_paginator_handler

from .handlers import *
from .paginators import songs_paginator_callback


def register_get_handlers(dp: Dispatcher):
    dp.register_message_handler(get_message_handler, commands=["get", "g"])
    dp.register_callback_query_handler(get_keyboard_callback_handler, text=["Unlistened", "FiftyFifty", "Listened"])
    dp.register_callback_query_handler(back_to_paginator_callback_handler, regexp=r'back_to_paginator.*')
    dp.register_callback_query_handler(song_info_keyboard_callback_handler, regexp=r'change_status:*')
    dp.register_callback_query_handler(back_to_get_callback_handler, text=['back_to_get', 'back_to_get_with_media'])

    register_paginator_handler(
        dispatcher=dp,
        paginator_id='get_song',
        paginator_callback=songs_paginator_callback,
        on_keyboard_click=songs_keyboard_paginator_handler,
        on_bottom_keyboard_click=back_to_get_paginator_handler,
        on_empty_callback=nothing_to_show_paginator_handler
    )
