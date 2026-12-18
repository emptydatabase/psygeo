import logging
import sys
from os import getenv, environ

from aiohttp import web
from dotenv import load_dotenv

from psygeo import create_app

load_dotenv()

TOKEN = environ["TELEGRAM_TOKEN"]
HOST = getenv("SERVER_HOST", "127.0.0.1")
PORT = int(environ["SERVER_PORT"])
WEBHOOK_BASE_URL = environ["WEBHOOK_BASE_URL"]
WEBHOOK_PATH = environ["WEBHOOK_PATH"]
WEBHOOK_SECRET = environ["WEBHOOK_SECRET"]


def main():
    app = create_app(
        telegram_token=TOKEN,
        webhook_base_url=WEBHOOK_BASE_URL,
        webhook_path=WEBHOOK_PATH,
        webhook_secret=WEBHOOK_SECRET,
    )
    web.run_app(
        app,
        host=HOST,
        port=PORT
    )


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    main()
