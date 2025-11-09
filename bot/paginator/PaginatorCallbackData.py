
from abc import ABC, abstractmethod
from aiogram.types import CallbackQuery

from bot.paginator import PaginatorClickType


class PaginatorCallbackData(ABC):
    @abstractmethod
    def __init__(self, call: CallbackQuery):
        pass

    @property
    @abstractmethod
    def paginator_id(self):
        pass

    @property
    @abstractmethod
    def click_type(self):
        pass

    @property
    @abstractmethod
    def page(self):
        pass

    @property
    @abstractmethod
    def paginator_data(self):
        pass

    @property
    @abstractmethod
    def button_data(self):
        pass

    @staticmethod
    @abstractmethod
    def get_regexp(paginator_id, click_type: PaginatorClickType):
        pass

    @staticmethod
    @abstractmethod
    def get_callback_data_from_parts(**kwargs) -> str:
        pass
