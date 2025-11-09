from argparse import ArgumentParser

from sqlalchemy import text
from sqlalchemy.orm import Session

from config import Postgres
from bot.data_provider.DynamoDbDataProvider import DynamoDbDataProvider
from bot.data_provider.PostgresDataProvider import PostgresDataProvider
from bot.data_provider.models import Status

if __name__ == '__main__':
    parser = ArgumentParser()

    parser.add_argument("--pg-host", required=True, help="Postgres host")
    parser.add_argument("--pg-port", help="Postgres port")
    parser.add_argument("--pg-user", required=True, help="Postgres user")
    parser.add_argument("--pg-pass", required=True, help="Postgres pass")
    parser.add_argument("--pg-db-name", required=True, help="Postgres db name")
    parser.add_argument("--aws-table-name", required=True, help="DynamoDb db name")
    parser.add_argument("--limit", help="Limit of records")

    args = parser.parse_args()

    postgres = Postgres(
        host=args.pg_host,
        port=int(args.pg_port) if args.pg_port else 5432,
        user=args.pg_user,
        password=args.pg_pass,
        database=args.pg_db_name
    )

    pg_data_source = PostgresDataProvider(postgres.url)
    dynamo_data_source = DynamoDbDataProvider(args.aws_table_name)

    session = Session(bind=pg_data_source.engine)

    limit_str = '' if not args.limit else ' LIMIT ' + args.limit

    songs = session.execute(text("SELECT * FROM bot.song ORDER BY song_id" + limit_str))

    i = 0
    size = songs.rowcount

    for song in songs:
        song_id = song[0]
        user_id = song[1]
        song_name = song[2]
        link = song[3]

        i += 1
        print(f"{i} / {size}")

        dynamo_data_source.insert_song(user_id, song_name, link)

        statuses = session.execute(text(
            f"SELECT * "
            f"FROM bot.song_status "
            f"WHERE song_id = {song_id} "
            f"AND status != 'Unlistened'"))

        song_id = dynamo_data_source.count

        for status in statuses:
            user_id = status[1]
            status_name = status[3]

            dynamo_data_source.update_status_by_user_id_song_id(Status.from_str(status_name), user_id, song_id)
