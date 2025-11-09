
from bot.data_provider.DataProviderUpdater import DataProviderUpdater, DataProvider
from bot.data_provider.PostgresDataProvider import PostgresDataProvider

class PostgresDataProviderUpdater(DataProviderUpdater):
    def __init__(self, data_provider: PostgresDataProvider):
        self.data_provider = data_provider

    def upgrade(self) -> DataProvider:
        import alembic.config

        alembic_args = [
            '--raiseerr',
            'upgrade', 'head',
        ]

        alembic.config.main(argv=alembic_args)

        return self.data_provider
