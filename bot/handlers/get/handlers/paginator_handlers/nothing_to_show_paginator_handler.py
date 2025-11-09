
from aiogram.types import CallbackQuery
from bot.data_provider.models import Status
from bot.paginator import Paginator, PaginatorNavigationCallbackData
from ...misc import edit_nothing_to_show


async def nothing_to_show_paginator_handler(
        call: CallbackQuery,
        paginator: Paginator,
        data: PaginatorNavigationCallbackData
):
    status = Status.from_str(data.paginator_data)
    await edit_nothing_to_show(call, status)
