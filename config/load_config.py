
from os import environ

from .DataSource import DataSource
from .utils import get_mandatory, get_enum
from .DynamoDb import DynamoDb
from .Postgres import Postgres
from .Config import Config

def load_config():
    data_source = get_enum("DATA_SOURCE", DataSource, True)

    match data_source:
        case DataSource.Postgres:
            data_source = Postgres(
                host=get_mandatory("DB_HOST"),      # compose.yaml
                port=int(environ.get("DB_PORT")),   # compose.yaml
                user=get_mandatory("DB_USER"),      # .env file
                password=get_mandatory("DB_PASS"),  # .env file
                database=get_mandatory("DB_NAME")   # compose.yaml
            )
        case DataSource.DynamoDb:
            data_source = DynamoDb(table_name=get_mandatory("TABLE_NAME"))

    return Config(
        token=get_mandatory("TOKEN"),
        admin_ids=list(map(int, [admin.isdigit() for admin in environ.get("ADMINS", '').split(",")])),
        data_source=data_source,
        debug=bool(environ.get("DEBUG"))
    )