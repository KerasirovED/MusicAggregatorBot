"""Adds a trigger which fills song_status after a user addition

Revision ID: 251bd17861e8
Revises: ae0c7b832ce2
Create Date: 2023-07-19 21:17:30.904329

"""
from alembic import op
import sqlalchemy as sa


# revision identifiers, used by Alembic.
revision = '251bd17861e8'
down_revision = 'ae0c7b832ce2'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE FUNCTION bot.ufn_user_insert()
        RETURNS TRIGGER
        AS $$
        BEGIN
            INSERT INTO bot.song_status (user_id, song_id, "status")
            SELECT i.user_id, s.song_id, 'Unlistened'
            FROM bot.song s, inserted i;
            
            RETURN NULL;
        END;
        $$ LANGUAGE plpgsql;
    """)

    op.execute("""        
        CREATE TRIGGER tr_user_insert
        AFTER INSERT ON bot."user"
        REFERENCING NEW TABLE AS inserted
        FOR EACH STATEMENT
        EXECUTE FUNCTION bot.ufn_user_insert();
    """)


def downgrade() -> None:
    op.execute("DROP FUNCTION bot.ufn_user_insert CASCADE;")
