from sqlalchemy.ext.asyncio import create_async_engine

URL_DB = "postgresql+psycopg2://postgres:user@localhost:5432/DB"

engine = create_async_engine(URL_DB)


class ProcessingRequest:
    """Класс-запрос"""

    pass
