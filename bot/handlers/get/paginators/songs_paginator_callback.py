
from aiogram.types import CallbackQuery

from bot.handlers.get.paginators import songs_paginator
from bot.data_provider.models import Status
from bot.paginator import PaginatorCallbackData


def songs_paginator_callback(call: CallbackQuery, data: PaginatorCallbackData):
    data_provider = call.bot.data_provider
    user_id = call.from_user.id
    status = Status.from_str(data.paginator_data)

    return songs_paginator(data_provider, user_id, status)
