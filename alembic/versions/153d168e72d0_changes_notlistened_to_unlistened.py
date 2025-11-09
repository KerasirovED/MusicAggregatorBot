"""changes NotListened to Unlistened

Revision ID: 153d168e72d0
Revises: faead6156a78
Create Date: 2023-07-15 19:02:25.084584

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '153d168e72d0'
down_revision = 'faead6156a78'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("ALTER TYPE status RENAME VALUE 'NotListened' TO 'Unlistened'")


def downgrade() -> None:
    op.execute("ALTER TYPE status RENAME VALUE 'Unlistened' TO 'NotListened'")
