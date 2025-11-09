
from aiogram.types import CallbackQuery
from .PaginatorClickType import PaginatorClickType
from .PaginatorCallbackData import PaginatorCallbackData
from .constants import delimiter
from .MandatoryKeyMissedError import MandatoryKeyMissedError


class PaginatorKeyboardCallbackData(PaginatorCallbackData):
    def __init__(self, call: CallbackQuery):
        self._data = call.data.split(delimiter)

        self._paginator_id = self._data[0]
        self._click_type = PaginatorClickType.from_str(self._data[1])
        self._page = int(self._data[2])
        self._paginator_data = self._data[3]
        self._button_data = self._data[4]

    @property
    def paginator_id(self):
        return self._paginator_id

    @property
    def click_type(self):
        return self._click_type

    @property
    def page(self):
        return self._page

    @property
    def paginator_data(self):
        return self._paginator_data

    @property
    def button_data(self):
        return self._button_data

    @staticmethod
    def get_regexp(paginator_id: str, click_type: PaginatorClickType):
        return delimiter.join([
            paginator_id,
            PaginatorClickType.to_str(click_type),
            r'\d+', # page
            r'.*',  # paginator_data
            r'.*'   # button_data
        ])

    @staticmethod
    def get_callback_data_from_parts(**kwargs) -> str:
        mandatory_kwargs = [
            'paginator_id',
            'click_type',
            'page'
        ]

        for kwarg in mandatory_kwargs:
            if kwarg not in kwargs.keys():
                raise MandatoryKeyMissedError(kwarg)

        params = [
            kwargs['paginator_id'],
            PaginatorClickType.to_str(kwargs['click_type']),
            str(kwargs['page']),
            kwargs['paginator_data'] if 'paginator_data' in kwargs.keys() and kwargs['paginator_data'] else '',
            kwargs['button_data'] if 'button_data' in kwargs.keys() and kwargs['button_data'] else ''
        ]

        return delimiter.join(params)
