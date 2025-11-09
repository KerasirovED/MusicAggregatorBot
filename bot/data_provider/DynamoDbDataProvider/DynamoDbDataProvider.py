
import boto3
import botocore
from boto3.dynamodb.conditions import Key, Attr

from ..DataProvider import DataProvider
from ..models import Status, Song, SongStatus


class DynamoDbDataProvider(DataProvider):
    def __init__(self, table_name: str):
        self.table_name = table_name
        self.db = boto3.resource("dynamodb")
        self.table = self.db.Table(self.table_name)
        self._count = None

    @property
    def count(self):
        if not self._count:
            response = self.table.scan(AttributesToGet=['song_id'])
            items = response['Items']
            self._count = 0 if len(items) == 0 else max([x['song_id'] for x in items])

        return self._count

    def insert_song(self, user_id: int, song_name: str, link) -> None:
        self.table.put_item(
            Item={
                'song_id': self.count + 1,
                'user_id': user_id,
                'song_name': song_name,
                'link': link,
            }
        )

        self._count += 1

    def get_user_id_by_song_name(self, song_name: str) -> int | None:
        response = self.table.scan(
            Select='SPECIFIC_ATTRIBUTES',
            ProjectionExpression='user_id',
            FilterExpression=Attr('song_name').eq(song_name)
        )

        items = self.get_items(response)

        if len(items) == 0:
            return

        return items[0]['user_id']

    def get_songs_by_song_id_status(self, user_id: int, status: Status) -> list[Song] | None:
        user_status = Attr(f'status.{user_id}')
        status_condition = user_status.not_exists() | user_status.eq(Status.to_str(status)) \
            if status == Status.Unlistened \
            else user_status.eq(Status.to_str(status))

        response = self.table.scan(
            Select='SPECIFIC_ATTRIBUTES',
            ProjectionExpression='song_id,user_id,song_name,link',
            FilterExpression=Attr('user_id').ne(user_id) & status_condition
        )

        return self.response_to_songs(response)

    def update_status_by_user_id_song_id(self, status: Status, user_id: int, song_id: int) -> None:
        song_id = int(song_id)

        try:
            self.table.update_item(
                Key={
                    'song_id': song_id,
                },
                UpdateExpression='set #status = :status',
                ConditionExpression='attribute_not_exists(#status)',
                ExpressionAttributeNames={
                    "#status": "status"
                },
                ExpressionAttributeValues={
                    ':status': {}
                }
            )
        except Exception as e:
            if e.response['Error']['Code'] == 'ConditionalCheckFailedException':
                pass
            else:
                raise

        self.table.update_item(
            Key={
                'song_id': song_id,
            },
            UpdateExpression='SET #status.#user_id = :status',
            ExpressionAttributeNames={
                "#status": "status",
                "#user_id": str(user_id)
            },
            ExpressionAttributeValues={
                ':status': Status.to_str(status)
            }
        )

    def get_song_by_song_id(self, song_id: int) -> Song | None:
        response = self.table.get_item(
            Key={
                'song_id': song_id,
            }
        )

        return self.response_to_song(response)

    def get_user_songs(self, user_id: int) -> list[Song] | None:
        response = self.table.scan(
            FilterExpression=Attr('user_id').eq(user_id)
        )

        return self.response_to_songs(response)

    def delete_song_by_song_id(self, song_id: int) -> None:
        response = self.table.delete_item(
            Key={
                'song_id': song_id,
            }
        )

    def get_song_song_status_by_user_id_song_id(self, user_id: int, song_id: int) -> (Song, SongStatus):
        response = self.table.get_item(
            Key={
                'song_id': int(song_id),
            }
        )

        song = self.response_to_song(response)
        status = self.response_to_status(response, user_id)

        return song, status

    def get_item(self, response) -> dict:
        return response['Item']

    def get_items(self, response) -> list[dict]:
        return response['Items']

    def item_to_song(self, item) -> Song:
        return Song(item['song_id'], item['user_id'], item['song_name'], item['link'])

    def items_to_songs(self, items) -> list[Song] | None:
        if len(items) == 0:
            return

        return list(map(self.item_to_song, items))

    def response_to_song(self, response) -> Song | None:
        item = self.get_item(response)
        return self.item_to_song(item)

    def response_to_songs(self, response) -> list[Song] | None:
        items = self.get_items(response)
        return self.items_to_songs(items)

    def item_to_status(self, item, user_id) -> Status | None:
        status = item.get('status')

        if not status:
            return Status.Unlistened

        status_name = status.get(str(user_id))

        if not status_name:
            return Status.Unlistened

        return Status.from_str(status_name)

    def response_to_status(self, response, user_id) -> Status | None:
        item = self.get_item(response)
        return self.item_to_status(item, user_id)