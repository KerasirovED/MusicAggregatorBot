from sqlalchemy import Enum, Column, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .Base import Base
from .Song import Song
from ...models import Status
from .User import User


class SongStatus(Base):
    __tablename__ = "song_status"

    song_status_id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey(User.user_id, ondelete="CASCADE"), nullable=False)
    song_id: Mapped[int] = mapped_column(ForeignKey(Song.song_id, ondelete="CASCADE"), nullable=False)
    status = Column(Enum(Status, inherit_schema=True), nullable=False)
