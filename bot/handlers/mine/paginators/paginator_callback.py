
from aiogram.types import CallbackQuery

from .paginator import paginator
from bot.paginator import PaginatorCallbackData


def paginator_callback(call: CallbackQuery, data: PaginatorCallbackData):
    return paginator(call.bot.data_provider, call.from_user.id)
