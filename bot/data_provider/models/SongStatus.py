from dataclasses import dataclass

from .Status import Status


@dataclass
class SongStatus:
    song_status_id: int
    user_id: int
    song_id: int
    status: Status
