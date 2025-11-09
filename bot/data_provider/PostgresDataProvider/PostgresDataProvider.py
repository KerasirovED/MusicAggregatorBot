
from bot.data_provider.DataProvider import DataProvider
from sqlalchemy import insert, select, create_engine, update, delete
from sqlalchemy.orm import Session

from .models import *
from ..models import Status

class PostgresDataProvider(DataProvider):
    def __init__(self, url: str, debug = False):
        self.url = url
        self.engine = create_engine(url, echo=debug)

    def insert_user(self, user_id: int) -> None:
        with Session(bind=self.engine) as session:
            sql = select(User).where(User.user_id == user_id)
            user = session.scalar(sql)

            if user is not None:
                return

            sql = insert(User).values(user_id=user_id)
            session.execute(sql)
            session.commit()

    def insert_song(self, user_id: int, song_name: str, link):
        with Session(bind=self.engine) as session:
            stmt = insert(Song).values(user_id=user_id, song_name=song_name, link=link)
            session.execute(stmt)
            session.commit()

    def get_user_id_by_song_name(self, song_name: str) -> int | None:
        with Session(bind=self.engine) as session:
            stmt = select(Song.user_id).where(Song.song_name == song_name)
            return session.execute(stmt).scalar()


    def get_songs_by_song_id_status(self, user_id: int, status: Status) -> list[Song]:

        with Session(bind=self.engine) as session:
            stmt = select(Song) \
                .where(Song.song_id == SongStatus.song_id) \
                .where(SongStatus.user_id == user_id) \
                .where(SongStatus.status == status)

            rows = session.execute(stmt).all()

            return [row[0] for row in rows]

    def update_status_by_user_id_song_id(self, status: Status, user_id: int, song_id: int) -> None:
        with Session(bind=self.engine) as session:
            stmt = update(SongStatus) \
                .values(status=status) \
                .where(SongStatus.user_id == user_id) \
                .where(SongStatus.song_id == song_id)

            session.execute(stmt)
            session.commit()

    def get_song_by_song_id(self, song_id: int) -> Song:
        with Session(bind=self.engine) as session:
            stmt = select(Song).where(Song.song_id == song_id)
            song: Song = session.execute(stmt).first()[0]
            return song

    def get_user_songs(self, user_id: int) -> list[Song]:
        with Session(self.engine) as session:
            stmt = select(Song).where(Song.user_id == user_id)
            rows = session.execute(stmt).all()

            songs: list[Song] = list(map(lambda row: row[0], rows))

            return songs

    def delete_song_by_song_id(self, song_id: int) -> None:
        with Session(bind=self.engine) as session:
            stmt = delete(Song).where(Song.song_id == song_id)

            session.execute(stmt)
            session.commit()

    def get_song_song_status_by_user_id_song_id(self, user_id: int, song_id: int) -> (Song, SongStatus):
        with Session(bind=self.engine) as session:
            stmt = select(Song, SongStatus) \
                .where(Song.song_id == SongStatus.song_id) \
                .where(SongStatus.user_id == user_id) \
                .where(Song.song_id == song_id)

            rows = session.execute(stmt).first()

            song = rows[0]
            song_status = rows[1]

            return song, song_status
