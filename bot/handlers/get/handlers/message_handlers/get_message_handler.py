
from aiogram.types import Message, ChatType
from ...misc import what_to_show


async def get_message_handler(message: Message):
    if message.chat.type != ChatType.GROUP:
        await message.reply("/get доступна только в группах.", reply=False)
        return

    await what_to_show(message, reply=True)
