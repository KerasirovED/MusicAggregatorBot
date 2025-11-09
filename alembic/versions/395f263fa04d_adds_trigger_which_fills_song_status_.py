"""Adds trigger which fills song_status after a song addition

Revision ID: 395f263fa04d
Revises: 153d168e72d0
Create Date: 2023-07-19 18:29:38.396348

"""
from alembic import op
import sqlalchemy as sa

# revision identifiers, used by Alembic.
revision = '395f263fa04d'
down_revision = '153d168e72d0'
branch_labels = None
depends_on = None


def upgrade() -> None:
    op.execute("""
        CREATE FUNCTION bot.ufn_song_insert()
        RETURNS TRIGGER
        AS $$
        BEGIN
            INSERT INTO bot.song_status (user_id, song_id, "status")
            SELECT u.user_id, i.song_id, 'Unlistened'
            FROM bot."user" u, inserted i
            WHERE i.user_id <> u.user_id;
            
            RETURN NULL;
        END;
        $$ LANGUAGE plpgsql;
    """)

    op.execute("""
        CREATE TRIGGER tr_song_insert
        AFTER INSERT ON bot.song
        REFERENCING NEW TABLE AS inserted
        FOR EACH STATEMENT
        EXECUTE FUNCTION bot.ufn_song_insert();
    """)


def downgrade() -> None:
    op.execute("DROP FUNCTION bot.ufn_song_insert CASCADE;")
