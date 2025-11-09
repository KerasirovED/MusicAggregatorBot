
from aiogram.types import CallbackQuery, Message, InputMedia, InputMediaAnimation, InputMediaPhoto, InlineKeyboardMarkup
from bot.data_provider.models import Status


async def reply_nothing_to_show(status: Status, message: CallbackQuery | Message):
    username = message.from_user.full_name
    text = get_text_by_status(username, status)
    media = get_media_link_by_status(status)

    if type(message) == CallbackQuery:
        message = message.message

    match status:
        case Status.Unlistened | Status.Listened:
            await message.reply_animation(caption=text, animation=media, reply=False)
        case Status.FiftyFifty:
            await message.reply_photo(caption=text, photo=media, reply=False)


async def edit_nothing_to_show(
        message: CallbackQuery | Message,
        status: Status,
        reply_markup: InlineKeyboardMarkup | None
):
    input_media: InputMedia
    link = get_media_link_by_status(status)
    user_name = message.from_user.first_name

    if type(message) == CallbackQuery:
        message = message.message

    match status:
        case Status.Unlistened | Status.Listened:
            input_media = InputMediaAnimation(link)
        case Status.FiftyFifty:
            input_media = InputMediaPhoto(link)

    await message.edit_media(input_media)
    await message.edit_caption(get_text_by_status(user_name, status), reply_markup=reply_markup)


def get_text_by_status(username: str, status: Status) -> str:
    match status:
        case Status.Unlistened: return f"{username}, ты уже все послушал. Молодец!"
        case Status.FiftyFifty: return f"{username}, ты сначала усомнись в какой-то песне, и затем жми на эту кнопку"
        case Status.Listened: return f"{username}, ты сначала что-то послушай, потом поговорим"


def get_media_link_by_status(status: Status) -> str:
    match status:
        case Status.Unlistened: return "https://media4.giphy.com/media/26hkhPJ5hmdD87HYA/giphy.gif"
        case Status.FiftyFifty: return "https://i.kym-cdn.com/photos/images/original/001/354/591/17c.png"
        case Status.Listened: return "https://i.gifer.com/7TOm.gif"
