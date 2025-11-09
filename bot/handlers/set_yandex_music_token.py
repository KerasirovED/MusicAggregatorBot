import random

from aiogram.types import Message, ParseMode
from aiogram.utils.markdown import text, escape_md, link

from ..utils.yandex_music import get_client


async def set_yandex_music_token(message: Message):
    token = message.get_args()

    if not token:
        await message.reply(
            text(
                escape_md(
                    "Короче, чтобы Яндекс Музыка автоматом получала имя исполнителя и трека по ссылке,"
                    " переданной в /add нужен прокси, так как без регистрации можно только использовать"
                    " Яндекс Музыку только в старанах СНГ."
                ),
                escape_md(
                    "Мне в падлу платить за какие-то проверенные прокси,"
                    " бесплатные прокси использовать не хочу, пока я не проверил, что я туда буду слать,"
                    " поэтому пока костыль."
                ),
                text(
                    escape_md("Токен экспайрится через какое-то время, так что его нужно периодически устанавливать."),
                    link("Как его получить читай тут.", "https://t.me/yandex_music_api/32448"),
                ),
                escape_md("Просто передай его параметром."),
                sep="\n\n"
            ),
            parse_mode=ParseMode.MARKDOWN_V2
        )
        return

    client = await get_client(token)

    if client.me is None:
        await message.reply("Не, токен не сработал, сорян.")
        await message.reply_sticker("CAACAgIAAxkBAAEj8iZkuaKSsW_jQE7WrEPqjxjUHyrrOwACmAUAAiMFDQABoc8KAXKxsyIvBA")
    else:
        await message.reply(f"Ура, теперь я умею генерить музыку только по ссылке из яндекс музыки!"
                            f" {message.from_user.full_name}, добрый ты человек, спасибо тебе!")

        stickers_to_thank = [
            ["CAACAgIAAxkBAAEj8jhkuaOFCxEAAcdr3Pi2_M6b5Q-5vaMAAqEFAAIjBQ0AAU6w_aDax0YeLwQ"],
            ["CAACAgIAAxkBAAEj8jpkuaOt6VxQGnF0mOfg5sN1_dqz4QACSwUAAiMFDQAB0sN_IQ2UJq4vBA"],
            ["CAACAgIAAxkBAAEj8l5kuaduibZ_vN9r3c99Ss641OpzlgACuxIAAkciyEuZfOib-BzJ1C8E"],
            ["CAACAgIAAxkBAAEj8l9kuaduYpKVgQ-qW86YUpL_GZr1wAACSwUAAiMFDQAB0sN_IQ2UJq4vBA"],
            ["CAACAgIAAxkBAAEj8mBkuaduC7G3NuqsR5qmPEt9hvYUBwAC_hoAAsFCIUjRJtxEUDNyfS8E"],
            ["CAACAgIAAxkBAAEj8mFkuaduSKPM1QbvEsIaugmYtf6_wgACGjYAAvFVAAFJK9vKkMiosAovBA"],
            ["CAACAgIAAxkBAAEj8mJkuadu6n7iKS8n2fpUaHI1z1VXawACjxkAApaN8Es8Ma9A8nJjUi8E-Ug"],
            ["CAACAgIAAxkBAAEj8mNkuadukphfz7tcwyg1dqdcR15ddgACwxsAAoM-YUhGUaso-8vnMC8E"],
            ["CAACAgIAAxkBAAEj8mRkuadu4hIWoEjzjkT18qJz2OldlAAC9RQAAvA6-UgpYiz-I0hBSS8E"],
            [
                "CAACAgIAAxkBAAEj8mVkuadu0VtI7czWambVseSKPb3J_gACNgEAAlwMcht-ZJylPsmgiC8E",
                "CAACAgIAAxkBAAEj8mZkuadubxQtZ7zOG5Bw6om4XNepHQACNwEAAlwMchvOR8Zr_m8WyS8E",
                "CAACAgIAAxkBAAEj8mdkuadukzlCnY_qXdlEhf-ZoIY2ogACOAEAAlwMchvzsLmAE8V6Oy8E",
            ]
        ]

        stickers_to_send = random.choice(stickers_to_thank)

        for sticker in stickers_to_send:
            await message.reply_sticker(sticker)
