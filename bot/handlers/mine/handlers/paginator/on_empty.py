from aiogram.types import CallbackQuery

from bot.paginator import Paginator, PaginatorNavigationCallbackData
from ...misc import no_your_songs_message


async def on_empty(call: CallbackQuery, paginator: Paginator, data: PaginatorNavigationCallbackData):
    await call.message.edit_text(no_your_songs_message)
