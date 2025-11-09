
from aiogram.types import Message, ParseMode
from aiogram.utils.markdown import text, bold, escape_md


async def start(message: Message):
    commands_separator = "\n" + " " * 4

    await message.reply(
        text(
            text(
                bold("Общее"),
                text(
                    "",
                    escape_md("/start|/help - Показывает это сообщение"),
                    sep=commands_separator
                )
            ),
            text(
                bold("Музыка"),
                text(
                    "",
                    escape_md(
                        "/add|/a <Yandex Music Link>|<Artist Name>,<Song Name>[,<Link>] - Добавляет музыку к "
                        "прослушиванию"
                    ),
                    escape_md("/get|/g - Получить список музыки"),
                    escape_md("/mine|/m - Показывает список песен, добавленных тобой"),
                    escape_md("/token|/t <Token> - Установить токен для /add <Yandex Music Link>"),
                    sep=commands_separator
                )
            ),
            sep="\n\n"
        ),
        reply=False,
        parse_mode=ParseMode.MARKDOWN_V2
    )
