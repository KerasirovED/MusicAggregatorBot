from config import Config, Postgres, DynamoDb
from .DataProvider import DataProvider
from .DataProviderUpdater import DataProviderUpdater
from .PostgresDataProvider import PostgresDataProvider, PostgresDataProviderUpdater
from .DynamoDbDataProvider import DynamoDbDataProvider, DynamoDbDataProviderUpdater


class DataProviderManager:
    @classmethod
    def get_provider(cls, config: Config) -> DataProvider:
        if isinstance(config.data_source, Postgres):
            return PostgresDataProvider(config.data_source.url, config.debug)
        elif isinstance(config.data_source, DynamoDb):
            return DynamoDbDataProvider(config.data_source.table_name)

    @classmethod
    def get_updater(cls, config: Config) -> DataProviderUpdater:
        provider = DataProviderManager.get_provider(config)

        if isinstance(provider, PostgresDataProvider):
            return PostgresDataProviderUpdater(provider)
        elif isinstance(provider, DynamoDbDataProvider):
            return DynamoDbDataProviderUpdater(provider)

    @classmethod
    def update_and_get_provider(cls, config: Config) -> DataProvider:
        return DataProviderManager.get_updater(config).upgrade()