"""adds unique constraint for the song table

Revision ID: f3691b3746eb
Revises: b00c6d7ac5f7
Create Date: 2023-07-21 23:12:24.842899

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'f3691b3746eb'
down_revision = 'b00c6d7ac5f7'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.create_unique_constraint('song_song_name_unique', 'song', ['song_name'], schema='bot')


def downgrade() -> None:
    op.drop_constraint('song_song_name_unique', 'song', schema='bot')
