
from abc import ABC
from abc import abstractmethod

from bot.data_provider.models import Song, Status, SongStatus


class DataProvider(ABC):
    @abstractmethod
    def insert_song(self, user_id: int, song_name: str, link) -> None:
        pass

    @abstractmethod
    def get_user_id_by_song_name(self, song_name: str) -> int | None:
        pass

    @abstractmethod
    def get_songs_by_song_id_status(self, user_id: int, status: Status) -> list[Song]:
        pass

    @abstractmethod
    def update_status_by_user_id_song_id(self, status: Status, user_id: int, song_id: int) -> None:
        pass

    @abstractmethod
    def get_song_by_song_id(self, song_id: int) -> Song:
        pass

    @abstractmethod
    def get_user_songs(self, user_id: int) -> list[Song]:
        pass

    @abstractmethod
    def delete_song_by_song_id(self, song_id: int) -> None:
        pass

    @abstractmethod
    def get_song_song_status_by_user_id_song_id(self, user_id: int, song_id: int) -> (Song, SongStatus):
        pass