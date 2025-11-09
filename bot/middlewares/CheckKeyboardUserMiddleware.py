from aiogram.dispatcher.handler import CancelHandler
from aiogram.dispatcher.middlewares import BaseMiddleware
from aiogram.types import CallbackQuery


class CheckKeyboardUserMiddleware(BaseMiddleware):
    def __init__(self):
        super().__init__()

    async def on_pre_process_callback_query(self, call: CallbackQuery, data: dict):
        if not call.message.reply_to_message:
            return

        if call.from_user.id == call.message.reply_to_message.from_user.id:
            return

        command = call.message.reply_to_message.text.split('@')[0]  # can be either /command or /command@BotName. Needs /command only

        await call.answer(f"Клава не твоя. Используй {command} чтобы получить свою!", show_alert=True)
        raise CancelHandler()


