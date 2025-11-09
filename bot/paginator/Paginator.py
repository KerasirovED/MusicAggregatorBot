import copy
import math
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, CallbackQuery
from .PaginatorNavigationCallbackData import PaginatorNavigationCallbackData
from .PaginatorKeyboardCallbackData import PaginatorKeyboardCallbackData
from .PaginatorAction import PaginatorAction
from .PaginatorClickType import PaginatorClickType
from .constants import delimiter, empty_callback_data


class Paginator:
    def __init__(
            self,
            paginator_id: str,
            keyboard: InlineKeyboardMarkup,
            rows_count: int = 5,
            bottom_keyboard: InlineKeyboardMarkup = None,
            paginator_data: str = None
    ):
        if paginator_data and delimiter in paginator_data:
            raise ValueError(f'{delimiter} is reserved in the Paginator as a delimiter for system data!')

        self.paginator_id = paginator_id
        self.keyboard = copy.deepcopy(keyboard)
        self.rows_count = rows_count
        self.bottom_keyboard = copy.deepcopy(bottom_keyboard)
        self.paginator_data = paginator_data

    def get_page(self, *args):
        if len(args) == 1:
            arg = args[0]

            if isinstance(arg, int):
                return self._get_page_by_number(arg)

            if isinstance(arg, PaginatorNavigationCallbackData):
                return self._get_page_by_paginator_callback_data(arg)

            if isinstance(arg, CallbackQuery):
                return self._get_page_by_callback_query(arg)

        if len(args) == 2:
            arg1 = args[0]
            arg2 = args[1]

            if isinstance(arg1, PaginatorAction) and isinstance(arg2, int):
                return self._get_page_by_paginator_action(arg1, arg2)

        raise ValueError('Invalid arguments!')

    def is_empty(self) -> bool:
        if len(self.keyboard.inline_keyboard) == 0:
            return True

        if len(self.keyboard.inline_keyboard) == 1 & len(self.keyboard.inline_keyboard[0]) == 0:
            return True

        return False

    def _get_page_by_number(self, page: int):
        if self.is_empty():
            keyboard = [[self._get_page_button(0)]]
            return InlineKeyboardMarkup(1, keyboard)

        if page < 1:
            page = 1

        if page > self.last_page_number():
            page = self.last_page_number()

        begin = (page - 1) * self.rows_count
        end = begin + self.rows_count

        user_buttons = self.keyboard.inline_keyboard[slice(begin, end)]

        self._append_system_data_to_user_buttons(user_buttons, page, PaginatorClickType.Keyboard)
        self._init_navigation_buttons(page)

        navigation_buttons = []

        if page != 1:
            navigation_buttons.append(self._begin)
            navigation_buttons.append(self._backward)

        navigation_buttons.append(self._get_page_button(page))

        if page < self.last_page_number():
            navigation_buttons.append(self._forward)
            navigation_buttons.append(self._end)

        navigation_buttons = [navigation_buttons]

        buttons = user_buttons + navigation_buttons

        if self.bottom_keyboard:
            self._append_system_data_to_user_buttons(
                self.bottom_keyboard.inline_keyboard, page, PaginatorClickType.BottomKeyboard
            )

            buttons = buttons + self.bottom_keyboard.inline_keyboard

        return InlineKeyboardMarkup(self.keyboard.row_width, buttons)

    def _get_page_by_paginator_action(self, action: PaginatorAction, current_page_number: int):
        match action:
            case PaginatorAction.Begin: return self._get_page_by_number(1)
            case PaginatorAction.End: return self._get_page_by_number(self.last_page_number())
            case PaginatorAction.Forward: return self._get_page_by_number(current_page_number + 1)
            case PaginatorAction.Backward: return self._get_page_by_number(current_page_number - 1)

    def _get_page_by_paginator_callback_data(self, data: PaginatorNavigationCallbackData):
        return self._get_page_by_paginator_action(data.action, data.page)

    def _get_page_by_callback_query(self, call: CallbackQuery):
        return self._get_page_by_paginator_callback_data(PaginatorNavigationCallbackData(call))

    def get_first_page(self):
        return self._get_page_by_number(1)

    def last_page_number(self):
        return math.ceil(len(self.keyboard.inline_keyboard) / self.rows_count)

    def _get_page_button(self, page_number):
        return InlineKeyboardButton(f'{page_number} / {self.last_page_number()}', callback_data=empty_callback_data)

    def _append_system_data_to_user_buttons(
            self,
            user_buttons: list[list[InlineKeyboardButton]],
            page: int,
            click_type: PaginatorClickType
    ):
        for row in user_buttons:
            for button in row:
                button.callback_data = PaginatorKeyboardCallbackData.get_callback_data_from_parts(
                    paginator_id=self.paginator_id,
                    click_type=click_type,
                    page=page,
                    paginator_data=self.paginator_data,
                    button_data=button.callback_data
                )

    def _init_navigation_buttons(self, page: int):
        self._begin = InlineKeyboardButton(
            '⏮',
            callback_data=PaginatorNavigationCallbackData.get_callback_data_from_parts(
                paginator_id=self.paginator_id,
                click_type=PaginatorClickType.Navigation,
                action=PaginatorAction.Begin,
                page=page,
                paginator_data=self.paginator_data
            )
        )

        self._end = InlineKeyboardButton(
            '⏭',
            callback_data=PaginatorNavigationCallbackData.get_callback_data_from_parts(
                paginator_id=self.paginator_id,
                click_type=PaginatorClickType.Navigation,
                action=PaginatorAction.End,
                page=page,
                paginator_data=self.paginator_data
            )
        )
        self._forward = InlineKeyboardButton(
            '➡',
            callback_data=PaginatorNavigationCallbackData.get_callback_data_from_parts(
                paginator_id=self.paginator_id,
                click_type=PaginatorClickType.Navigation,
                action=PaginatorAction.Forward,
                page=page,
                paginator_data=self.paginator_data
            )
        )

        self._backward = InlineKeyboardButton(
            '⬅',
            callback_data=PaginatorNavigationCallbackData.get_callback_data_from_parts(
                paginator_id=self.paginator_id,
                click_type=PaginatorClickType.Navigation,
                action=PaginatorAction.Backward,
                page=page,
                paginator_data=self.paginator_data
            )
        )

        self._navigation_buttons = [self._begin, self._end, self._forward, self._backward]