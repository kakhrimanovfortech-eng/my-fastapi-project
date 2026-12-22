import os

from dotenv import load_dotenv
from sqlalchemy.engine import make_url
from sqlalchemy.exc import ArgumentError

load_dotenv()

URL_DB = os.environ.get("URL_DB")

if URL_DB is None:
    raise RuntimeError("URL_DB environment variable not set")

try:
    parsed = make_url(URL_DB)
except ArgumentError as e:
    raise ValueError(f"URL базы данных невалиден: {URL_DB!r}") from e
