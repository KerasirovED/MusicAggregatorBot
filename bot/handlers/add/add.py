import logging
import re

from aiogram.types import Message, ParseMode
from aiogram.utils.markdown import text, escape_md, link as link_md
from yandex_music.exceptions import NetworkError

from bot.utils.yandex_music import get_song_name

LOG = logging.getLogger(__name__)


async def add(message: Message):
    possible_command_one_param = "/add|/a <Yandex Music Link> (обязательно содержит /album/123/track/456)"
    possible_command_two_three_params = "/add|/a <Artist Name>,<Song Name>[,<Link>] (через запятую!)"
    possible_commands = f"{possible_command_one_param}\n{possible_command_two_three_params}"

    args = message.get_args()

    LOG.debug(f"Args: {args}")

    if len(args) == 0:
        await message.reply(f"Без параметров эту комманду вызывать нельзя. Возможные варианты комманды:\n"
                            f"{possible_commands}")
        return

    user_id = message.from_user.id
    user_name = message.from_user.full_name

    song_name: str
    link: str = None

    yandex_link_match = re.fullmatch(r"https://music\.yandex\.\w*/album/\d+/track/\d+.*", args)

    LOG.debug(f"Is Yandex link: {yandex_link_match}")

    if yandex_link_match is not None:
        link = re.findall(r"https://music\.yandex\.\w*/album/\d+/track/\d+", args).pop()

        album = re.findall(r"(?<=album/)\d+", link).pop()
        track = re.findall(r"(?<=track/)\d+", link).pop()

        try:
            song_name = await get_song_name(album, track)
        except NetworkError:
            await message.reply("Ууупс, я словил какую-то ошибку при коннекте к серверам Яндекса."
                                " Скорее всего протух токен. "
                                " Будь зайкой и добавь токен боту: /token.\n\n"
                                f" Или попробуй добавить песню вручную.\n{possible_command_two_three_params}")
            return

        if song_name is None:
            await message.reply(f"Почему-то не нашел песню. Ссылка точно верная?\n{link}")
            return
    else:
        args = args.split(",")
        args = [x.strip(" ") for x in args]

        if len(args) == 1:
            arg = args[0]

            reply = "Я вижу, что ты вызвал комманду с одним аргументом."

            is_yandex_link = re.match(r".*music\.yandex\..*", arg)

            if is_yandex_link:
                reply += " Я вижу, что это ссылка на Яндекс Музыку."

                has_albums = re.match(r"^http.*music\.yandex\.\w*/album/\d+.*", arg)

                if has_albums:
                    reply += " Вижу, есть альбом. Но вот трек я не нашел. Ссылки на треки только хаваю."
                else:
                    reply += " Но не альбюома, не трека в ссылке нету."
            else:
                reply += " Но с одним аргументом я хаваю только Яндекс Музыку."

            await message.reply(f"{reply}\n{possible_commands}")
            return

        artist = args[0]
        song = args[1]

        if len(args) >= 3:
            link = args[2]

        song_name = f"{artist} — {song}"

        user_id_who_added_the_song = message.bot.data_provider.get_user_id_by_song_name(song_name)

        if user_id_who_added_the_song:
            try:
                chat_member_who_added_the_song = await message.chat.get_member(user_id_who_added_the_song)
                await message.reply(
                    f"Песня {song_name} уже была добавлена {chat_member_who_added_the_song.user.full_name}")
            except:
                await message.reply(f"Песня {song_name} уже была добавлена кем-то другим")
            finally:
                return

        message.bot.data_provider.insert_song(user_id, song_name, link)

    reply = text(
        escape_md(f"{user_name}, запись"),
        link_md(song_name, link),
        "добавлена"
    )

    await message.reply(reply, parse_mode=ParseMode.MARKDOWN_V2, disable_web_page_preview=True)
