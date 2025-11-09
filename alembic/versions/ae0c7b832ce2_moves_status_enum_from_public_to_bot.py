"""Moves status enum from public to bot

Revision ID: ae0c7b832ce2
Revises: 395f263fa04d
Create Date: 2023-07-19 20:37:02.449525

"""
from alembic import op
import sqlalchemy as sa

from bot.data_provider.models import Status

# revision identifiers, used by Alembic.
revision = 'ae0c7b832ce2'
down_revision = '395f263fa04d'
branch_labels = None
depends_on = None


def upgrade() -> None:
    new_enum = sa.Enum(Status, schema="bot")
    new_enum.create(op.get_bind())

    op.alter_column('song_status', 'status', type_=new_enum, schema='bot',
                    postgresql_using='song_status.status::text::bot.status')

    old_enum = sa.Enum(Status)
    old_enum.drop(op.get_bind())


def downgrade() -> None:
    old_enum = sa.Enum(Status)
    old_enum.create(op.get_bind())

    op.alter_column('song_status', 'status', type_=old_enum, schema='bot',
                    postgresql_using='song_status.status::text::status')

    new_enum = sa.Enum(Status, schema="bot")
    new_enum.drop(op.get_bind())
