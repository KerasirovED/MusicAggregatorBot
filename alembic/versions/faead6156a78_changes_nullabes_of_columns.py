"""changes nullabes of columns

Revision ID: faead6156a78
Revises: b6410fc10f4a
Create Date: 2023-07-15 16:14:29.677610

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = 'faead6156a78'
down_revision = 'b6410fc10f4a'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.alter_column(schema='bot', table_name='song', column_name='link', nullable=True)
    op.alter_column(schema='bot', table_name='song_status', column_name='song_id', nullable=False)
    op.alter_column(schema='bot', table_name='song_status', column_name='status', nullable=False)


def downgrade() -> None:
    op.alter_column(schema='bot', table_name='song', column_name='link', nullable=False)
    op.alter_column(schema='bot', table_name='song_status', column_name='song_id', nullable=True)
    op.alter_column(schema='bot', table_name='song_status', column_name='status', nullable=True)
