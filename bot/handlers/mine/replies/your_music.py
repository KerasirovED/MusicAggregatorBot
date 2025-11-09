
from aiogram.types import Message, CallbackQuery

from ..misc import no_your_songs_message
from ..paginators import paginator


async def your_music(message: Message | CallbackQuery, page: int = 1, is_edit: bool = False):
    user_id = message.from_user.id

    if isinstance(message, CallbackQuery):
        message = message.message

    pg = paginator(message.bot.data_provider, user_id)

    if pg.is_empty():
        if is_edit:
            await message.edit_text(no_your_songs_message)
        else:
            await message.reply(no_your_songs_message)
        return

    text = 'Твоя музыка:'

    if is_edit:
        await message.edit_text(text, reply_markup=pg.get_page(page))
    else:
        await message.reply(text, reply_markup=pg.get_page(page))
