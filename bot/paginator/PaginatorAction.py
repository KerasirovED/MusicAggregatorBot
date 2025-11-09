
from enum import Enum


class PaginatorAction(Enum):
    Begin = 0
    End = 1
    Forward = 2
    Backward = 3
    ToPage = 4

    @staticmethod
    def to_str(action):
        return {
            PaginatorAction.Begin: '0',
            PaginatorAction.End: '1',
            PaginatorAction.Forward: '2',
            PaginatorAction.Backward: '3',
            PaginatorAction.ToPage: '4'
        }.get(action)

    @staticmethod
    def from_str(string):
        return {
            '0': PaginatorAction.Begin,
            '1': PaginatorAction.End,
            '2': PaginatorAction.Forward,
            '3': PaginatorAction.Backward,
            '4': PaginatorAction.ToPage
        }.get(string)
