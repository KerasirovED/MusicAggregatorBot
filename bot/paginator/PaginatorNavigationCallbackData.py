
from aiogram.types import CallbackQuery

from . import PaginatorClickType
from .constants import delimiter
from .PaginatorKeyboardCallbackData import PaginatorKeyboardCallbackData
from .MandatoryKeyMissedError import MandatoryKeyMissedError
from .PaginatorAction import PaginatorAction


class PaginatorNavigationCallbackData(PaginatorKeyboardCallbackData):
    def __init__(self, call: CallbackQuery):
        super().__init__(call)
        self._action = PaginatorAction.from_str(self._data[5])

    @property
    def action(self):
        return self._action

    @staticmethod
    def get_regex(paginator_id: str, click_type: PaginatorClickType):
        return delimiter.join([
            PaginatorKeyboardCallbackData.get_regexp(paginator_id, click_type),
            r'\d'  # action
        ])

    @staticmethod
    def get_callback_data_from_parts(**kwargs) -> str:
        if not kwargs['action']:
            raise MandatoryKeyMissedError('action')

        return delimiter.join([
            PaginatorKeyboardCallbackData.get_callback_data_from_parts(**kwargs),
            PaginatorAction.to_str(kwargs['action'])
        ])
