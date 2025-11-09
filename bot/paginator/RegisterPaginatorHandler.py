
from typing import Callable, Awaitable, Optional
from aiogram import Dispatcher
from aiogram.types import CallbackQuery, InlineKeyboardMarkup

from .constants import empty_callback_data
from .Paginator import Paginator
from .PaginatorClickType import PaginatorClickType
from .PaginatorCallbackData import PaginatorCallbackData
from .PaginatorKeyboardCallbackData import PaginatorKeyboardCallbackData
from .PaginatorNavigationCallbackData import PaginatorNavigationCallbackData

KeyboardMarkup = Optional[Callable[[], InlineKeyboardMarkup]]
OnClickCallback = Optional[Callable[[CallbackQuery, Paginator, PaginatorKeyboardCallbackData], Awaitable]]
OnEmptyCallback = Optional[Callable[[CallbackQuery, Paginator, PaginatorNavigationCallbackData], Awaitable]]
PaginatorCallback = Callable[[CallbackQuery, PaginatorCallbackData], Paginator]


def register_paginator_handler(
        dispatcher: Dispatcher,
        paginator_id,
        paginator_callback: PaginatorCallback = None,
        on_keyboard_click: OnClickCallback = None,
        on_bottom_keyboard_click: OnClickCallback = None,
        on_empty_callback: OnEmptyCallback = None
):
    keyboard_handler = wrap_on_click_callback(on_keyboard_click, paginator_callback)
    bottom_keyboard_handler = wrap_on_click_callback(on_bottom_keyboard_click, paginator_callback)
    navigation_handler = get_navigation_handler(paginator_callback, on_empty_callback)

    dispatcher.register_callback_query_handler(
        callback=keyboard_handler,
        regexp=PaginatorKeyboardCallbackData.get_regexp(paginator_id, PaginatorClickType.Keyboard))

    dispatcher.register_callback_query_handler(
        callback=bottom_keyboard_handler,
        regexp=PaginatorKeyboardCallbackData.get_regexp(paginator_id, PaginatorClickType.BottomKeyboard))

    dispatcher.register_callback_query_handler(
        callback=navigation_handler,
        regexp=PaginatorNavigationCallbackData.get_regex(paginator_id, PaginatorClickType.Navigation))

    dispatcher.register_callback_query_handler(handle_empty_callback, text=empty_callback_data)


def wrap_on_click_callback(callback: OnClickCallback, paginator_callback: PaginatorCallback):
    async def wrapped(call: CallbackQuery):
        if not callback:
            return None

        paginator_data = PaginatorKeyboardCallbackData(call)
        paginator = paginator_callback(call, paginator_data)

        await callback(call, paginator, paginator_data)

    return wrapped


def get_navigation_handler(paginator_callback: PaginatorCallback, on_empty_callback: OnEmptyCallback):
    async def wrapped(call: CallbackQuery):
        data = PaginatorNavigationCallbackData(call)
        paginator = paginator_callback(call, data)

        if paginator.is_empty() and on_empty_callback:
            await on_empty_callback(call, paginator, data)
        else:
            await call.message.edit_reply_markup(paginator.get_page(data))

    return wrapped


async def handle_empty_callback(call: CallbackQuery):
    await call.answer()
