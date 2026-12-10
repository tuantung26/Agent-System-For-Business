from src.assistant.db.models import SCHEMA


def upgrade(connection):
    for statement in SCHEMA.strip().rstrip(";").split(";"):
        connection.execute(statement)
