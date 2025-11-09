
from sqlalchemy import Engine
from sqlalchemy.schema import CreateSchema

from bot.data_provider.PostgresDataProvider.models import Base


def create_database_structure(engine: Engine):
    create_schema(engine, "bot")
    Base.metadata.create_all(engine)


def create_schema(engine: Engine, schema: str):
    with engine.connect() as connection:
        connection.execute(CreateSchema(name=schema, if_not_exists=True))
        connection.commit()


def upgrade_database():
    import alembic.config

    alembic_args = [
        '--raiseerr',
        'upgrade', 'head',
    ]

    alembic.config.main(argv=alembic_args)
