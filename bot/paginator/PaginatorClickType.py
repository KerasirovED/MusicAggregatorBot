
from enum import Enum


class PaginatorClickType(Enum):
    Keyboard = 0
    Navigation = 1
    BottomKeyboard = 2

    @staticmethod
    def to_str(paginator_click_type):
        return {
            PaginatorClickType.Keyboard: '0',
            PaginatorClickType.Navigation: '1',
            PaginatorClickType.BottomKeyboard: '2'
        }.get(paginator_click_type)

    @staticmethod
    def from_str(string):
        return {
            '0': PaginatorClickType.Keyboard,
            '1': PaginatorClickType.Navigation,
            '2': PaginatorClickType.BottomKeyboard
        }.get(string)
