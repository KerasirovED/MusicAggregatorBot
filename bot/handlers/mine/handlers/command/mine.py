
from aiogram.types import Message

from ...replies import your_music


async def mine(message: Message):
    await your_music(message)
