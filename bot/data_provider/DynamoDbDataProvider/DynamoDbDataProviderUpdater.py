import logging

from bot.data_provider.DataProviderUpdater import DataProviderUpdater, DataProvider
from .DynamoDbDataProvider import DynamoDbDataProvider

class DynamoDbDataProviderUpdater(DataProviderUpdater):
    LOG = logging.getLogger(__name__)

    def __init__(self, data_provider: DynamoDbDataProvider):
        self.data_provider = data_provider

    def upgrade(self) -> DataProvider:
        try:
            self.data_provider.table.table_status
        except Exception as e:
            try:
                error = e.response['Error']['Code']
            except:
                raise e

            if error != 'ResourceNotFoundException':
                raise e

            self.data_provider.table = self.data_provider.db.create_table(
                TableName=self.data_provider.table_name,
                AttributeDefinitions=[
                    {
                        'AttributeName': 'song_id',
                        'AttributeType': 'N'
                    }
                ],
                KeySchema=[
                    {
                        'AttributeName': 'song_id',
                        'KeyType': 'HASH'
                    }
                ],
                ProvisionedThroughput={
                    'ReadCapacityUnits': 10,
                    'WriteCapacityUnits': 1
                },
            )

            self.data_provider.table.wait_until_exists()

        return self.data_provider