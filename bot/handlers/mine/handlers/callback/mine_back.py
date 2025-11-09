
from aiogram.types import CallbackQuery

from ...replies import your_music


async def mine_back(call: CallbackQuery):
    prefix, page = call.data.split(':')
    page = int(page)

    await your_music(call, page, is_edit=True)
