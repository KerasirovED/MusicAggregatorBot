from enum import Enum


class DataSource(Enum):
    Postgres = 0,
    DynamoDb = 1

    def __str__(self):
        return self.name
