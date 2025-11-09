
from enum import Enum


class Status(Enum):
    Unlistened = 1,
    FiftyFifty = 2
    Listened = 3

    @staticmethod
    def as_str(status):
        return {
            Status.Listened: "прослушанное",
            Status.Unlistened: "непрослушанное",
            Status.FiftyFifty: "50\\50"
        }.get(status)

    @staticmethod
    def from_str(string):
        return {
            'Unlistened': Status.Unlistened,
            'FiftyFifty': Status.FiftyFifty,
            'Listened': Status.Listened
        }.get(string)

    @staticmethod
    def to_str(status):
        return {
            Status.Unlistened: 'Unlistened',
            Status.FiftyFifty: 'FiftyFifty',
            Status.Listened: 'Listened'
        }.get(status)
