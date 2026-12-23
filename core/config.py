import os

from dotenv import load_dotenv

load_dotenv()

URL_DB = os.environ.get("URL_DB")

if not URL_DB:
    raise RuntimeError("URL_DB environment variable not set")

# try:
#    parsed = make_url(URL_DB)
# except ArgumentError as e:
#    raise ValueError(f"URL базы данных невалиден: {URL_DB!r}") from e
