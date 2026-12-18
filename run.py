import logging
import sys
from os import getenv, environ

from aiogram import Bot, Dispatcher, Router
from aiogram.client.default import DefaultBotProperties
from aiogram.filters import CommandStart
from aiogram.types import Message
from aiogram.utils.markdown import hbold
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web
from dotenv import load_dotenv

load_dotenv()

TOKEN = environ["TELEGRAM_TOKEN"]
HOST = getenv("SERVER_HOST", "127.0.0.1")
PORT = int(environ["SERVER_PORT"])
WEBHOOK_URL = environ["WEBHOOK_URL"]
WEBHOOK_SECRET = environ["WEBHOOK_SECRET"]
WEBHOOK_PATH = getenv("WEBHOOK_PATH", "/telegram")

router = Router()


@router.message(CommandStart())
async def command_start_handler(message: Message):
    user = message.from_user
    if user:
        await message.answer(f"Hello, {hbold(user.full_name)}!")
    else:
        await message.answer("Hello!")


@router.message()
async def echo_handler(message: Message):
    try:
        await message.send_copy(chat_id=message.chat.id)
    except TypeError:
        await message.answer("Nice try!")


async def on_startup(bot: Bot):
    await bot.set_webhook(f"{WEBHOOK_URL}{WEBHOOK_PATH}", secret_token=WEBHOOK_SECRET)


def main():
    dp = Dispatcher()
    dp.include_router(router)
    dp.startup.register(on_startup)

    bot = Bot(
        token=TOKEN,
        default=DefaultBotProperties()
    )

    app = web.Application()

    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=bot,
        secret_token=WEBHOOK_SECRET,
    )
    webhook_requests_handler.register(app, path=WEBHOOK_PATH)

    setup_application(app, dp, bot=bot)
    web.run_app(app, host=HOST, port=PORT)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, stream=sys.stdout)
    main()
