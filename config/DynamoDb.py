from dataclasses import dataclass

from config.utils import format_for_str


@dataclass
class DynamoDb:
    table_name: str

    def __str__(self):
        return format_for_str({
            "table_name": self.table_name
        })