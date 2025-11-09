from dataclasses import dataclass


@dataclass
class Song:
    song_id: int
    user_id: int
    song_name: str
    link: str
