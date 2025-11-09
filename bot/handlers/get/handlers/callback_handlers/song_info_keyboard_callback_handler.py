
from aiogram.types import CallbackQuery

from ...misc import edit_text_with_song_info
from bot.data_provider.models import Status


async def song_info_keyboard_callback_handler(call: CallbackQuery):
    prefix, song_id, status, page, paginator_data = call.data.split(':')
    status = Status.from_str(status)
    user_id = call.from_user.id

    call.bot.data_provider.update_status_by_user_id_song_id(status, user_id, song_id)

    await edit_text_with_song_info(call, song_id, page, paginator_data)
