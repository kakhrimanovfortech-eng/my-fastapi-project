import os

from dotenv import load_dotenv
from sqlalchemy.engine.url import make_url
from sqlalchemy.exc import ArgumentError

load_dotenv()

URL_DB = os.environ.get("URL_DB")

if not URL_DB:
    raise RuntimeError("URL_DB environment variable not set")

try:
    parsed = make_url(URL_DB)
except ArgumentError as e:
    raise ValueError(f"URL базы данных невалиден") from e
