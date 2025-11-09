from dataclasses import dataclass

from config.DynamoDb import DynamoDb
from config.Postgres import Postgres
from config.utils import format_for_str


@dataclass
class Config:
    token: str
    admin_ids: list[int]
    data_source: Postgres | DynamoDb
    debug: bool

    def __str__(self):
        return format_for_str({
            "token": self.token,
            "admin_ids": self.admin_ids,
            "data_source": self.data_source,
            "debug": self.debug,
        }, True)
