
from aiogram.types import CallbackQuery

from ..keyboards import back_to_get_with_media_keyboard_markup
from bot.data_provider.models import Status


async def edit_nothing_to_show(call: CallbackQuery, status: Status):
    from bot.utils.replies import edit_nothing_to_show
    await edit_nothing_to_show(call, status, back_to_get_with_media_keyboard_markup)
