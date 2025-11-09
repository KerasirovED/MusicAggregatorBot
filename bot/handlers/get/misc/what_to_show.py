
import imghdr

from aiogram.types import CallbackQuery, Message, InputMediaAnimation, InputMedia, InputMediaPhoto

from ..misc.get_random_get_media import get_random_get_media
from ..keyboards import get_keyboard_markup


async def what_to_show(obj: CallbackQuery | Message, new_media=False, reply=False, edit_text=False):
    first_name = obj.from_user.first_name

    if isinstance(obj, CallbackQuery):
        obj = obj.message

    message = obj
    text = f"{first_name}, что тебе показать?"
    reply_markup = get_keyboard_markup
    media = get_random_get_media()

    if reply:
        if imghdr.what(media) == 'gif':
            await message.reply_animation(animation=media, caption=text, reply_markup=reply_markup)
        else:
            await message.reply_photo(photo=media, caption=text, reply_markup=reply_markup)
        return

    if edit_text:
        if new_media:
            input_media: InputMedia
            if imghdr.what(media) == 'gif':
                input_media = InputMediaAnimation(media)
            else:
                input_media = InputMediaPhoto(media)

            await message.edit_media(input_media)
        await message.edit_caption(text, reply_markup=reply_markup)
        return

    ValueError('Either reply, or edit_text must be True')
