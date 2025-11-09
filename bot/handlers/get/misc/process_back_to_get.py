
from .what_to_show import what_to_show


async def process_back_to_get(call, data):
    if data == 'back_to_get':
        await what_to_show(call, edit_text=True)
    else:
        await what_to_show(call, edit_text=True, new_media=True)
