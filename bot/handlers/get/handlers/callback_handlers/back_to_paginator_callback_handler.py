
from aiogram.types import CallbackQuery
from bot.data_provider.models import Status
from ...misc import get_title, edit_nothing_to_show
from ...paginators import songs_paginator


async def back_to_paginator_callback_handler(call: CallbackQuery):
    prefix, page, status = call.data.split(':')
    status = Status.from_str(status)

    paginator = songs_paginator(call.bot.data_provider, call.from_user.id, status)

    if paginator.is_empty():
        await edit_nothing_to_show(call, status)
        return

    await call.message.edit_caption(
        get_title(status, call.from_user.full_name), reply_markup=paginator.get_page(int(page)))
