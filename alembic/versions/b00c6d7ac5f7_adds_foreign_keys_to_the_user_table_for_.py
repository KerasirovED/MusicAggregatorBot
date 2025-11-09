"""Adds foreign keys to the user table for referenced tables

Revision ID: b00c6d7ac5f7
Revises: 251bd17861e8
Create Date: 2023-07-19 21:40:14.380456

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b00c6d7ac5f7'
down_revision = '251bd17861e8'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.drop_constraint('song_status_song_id_fkey', 'song_status', schema='bot')
    op.create_foreign_key('song_status_song_id_fkey', 'song_status', 'song', ['song_id'], ['song_id'],
                          source_schema='bot', referent_schema='bot', ondelete='CASCADE')

    op.create_foreign_key('song_status_user_user_id_fkey', 'song_status', 'user', ['user_id'], ['user_id'],
                          source_schema='bot', referent_schema='bot', ondelete='CASCADE')

    op.create_foreign_key('song_user_user_id_fkey', 'song', 'user', ['user_id'], ['user_id'],
                          source_schema='bot', referent_schema='bot', ondelete='CASCADE')


def downgrade() -> None:
    op.drop_constraint('song_status_song_id_fkey', 'song_status', schema='bot')
    op.create_foreign_key('song_status_song_id_fkey', 'song_status', 'song', ['song_id'], ['song_id'],
                          source_schema='bot', referent_schema='bot')

    op.drop_constraint('song_status_user_user_id_fkey', 'song_status', schema='bot')
    op.drop_constraint('song_user_user_id_fkey', 'song', schema='bot')
