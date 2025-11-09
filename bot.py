import asyncio
import json
import logging

from aiogram import Bot, Dispatcher
from aiogram.types import Update

from config import load_config
from bot.data_provider import DataProviderManager
from bot.handlers import *
from bot.middlewares import *
from bot.filters import AdminFilter, ChatTypesFilter

LOG = logging.getLogger(__name__)


def register_middlewares(dp: Dispatcher):
    LOG.info("Configuring middlewares...")

    dp.setup_middleware(SaveUserToDatabaseMiddleware())
    dp.setup_middleware(CheckKeyboardUserMiddleware())


def register_filters(dp: Dispatcher):
    LOG.info("Configuring filters...")

    dp.bind_filter(AdminFilter)
    dp.bind_filter(ChatTypesFilter)


def register_handlers(dp: Dispatcher):
    LOG.info("Configuring handlers...")

    dp.register_message_handler(start, commands=["start", "help"])
    dp.register_message_handler(add, commands=["add", "a"])

    register_get_handlers(dp)
    register_mine_handlers(dp)

    dp.register_message_handler(set_yandex_music_token, commands=["token", "t"])

    LOG.info("Configuration of handlers has completed.")


def configure() -> Dispatcher:
    config = load_config()

    logging.basicConfig(
        level="DEBUG" if config.debug else "INFO",
        format=u'%(filename)s:%(lineno)d #%(levelname)-8s [%(asctime)s] - %(name)s - %(message)s',
    )

    LOG.info(f"Loaded config:\n{config}")

    LOG.info("Starting the bot...")

    bot = Bot(token=config.token)
    dp = Dispatcher(bot, no_throttle_error=True)

    bot.config = config
    bot.data_provider = DataProviderManager.update_and_get_provider(config)

    register_middlewares(dp)
    register_filters(dp)
    register_handlers(dp)

    return dp

async def start_polling():
    dp = None

    try:
        dp = configure()
        await dp.start_polling()
    finally:
        if dp:
            await dp.storage.close()
            await dp.storage.wait_closed()
            await dp.bot.session.close()

def lambda_handler(event, context):
    asyncio.run(process_aws_lambda_event(event))

async def process_aws_lambda_event(event):
    await process_update(json.loads(event["body"]))

async def process_update(update):
    dp = configure()
    Bot.set_current(dp.bot)
    await dp.process_update(Update.to_object(update))

if __name__ == '__main__':
    try:
        asyncio.run(start_polling())
    except (KeyboardInterrupt, SystemExit):
        LOG.error("The bot has stopped!")
