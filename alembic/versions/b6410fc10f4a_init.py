"""init

Revision ID: b6410fc10f4a
Revises: 
Create Date: 2023-07-15 15:05:39.779658

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'b6410fc10f4a'
down_revision = None
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("CREATE SCHEMA bot")

    op.create_table('song',
        sa.Column('song_id', sa.Integer(), autoincrement=True, nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('song_name', sa.String(), nullable=False),
        sa.Column('link', sa.String(), nullable=False),
        sa.PrimaryKeyConstraint('song_id'),
        schema='bot'
    )

    op.create_table('user',
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.PrimaryKeyConstraint('user_id'),
        schema='bot'
    )

    op.create_table('song_status',
        sa.Column('song_status_id', sa.Integer(), nullable=False),
        sa.Column('user_id', sa.Integer(), nullable=False),
        sa.Column('song_id', sa.Integer(), nullable=False),
        sa.Column('status', sa.Enum('NotListened', 'FiftyFifty', 'Listened', name='status'), nullable=True),
        sa.ForeignKeyConstraint(['song_id'], ['bot.song.song_id'], ),
        sa.PrimaryKeyConstraint('song_status_id'),
        schema='bot'
    )


def downgrade() -> None:
    op.execute("DROP SCHEMA bot CASCADE")
