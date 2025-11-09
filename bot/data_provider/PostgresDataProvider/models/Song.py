from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from .Base import Base
from .User import User


class Song(Base):
    __tablename__ = "song"

    song_id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    user_id: Mapped[int] = mapped_column(ForeignKey(User.user_id, ondelete="CASCADE"), nullable=False)
    song_name: Mapped[str] = mapped_column(nullable=False)
    link: Mapped[str] = mapped_column(nullable=True)
