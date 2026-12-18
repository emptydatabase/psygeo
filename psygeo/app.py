from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.webhook.aiohttp_server import SimpleRequestHandler, setup_application
from aiohttp import web

from .routes import router


def create_app(
        telegram_token: str,
        webhook_base_url: str,
        webhook_path: str,
        webhook_secret: str | None = None,
):
    async def on_startup(bot: Bot):
        await bot.set_webhook(f"{webhook_base_url}{webhook_path}", secret_token=webhook_secret)

    dp = Dispatcher()
    dp.include_router(router)
    dp.startup.register(on_startup)

    tg_bot = Bot(
        token=telegram_token,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    app = web.Application()

    webhook_requests_handler = SimpleRequestHandler(
        dispatcher=dp,
        bot=tg_bot,
        secret_token=webhook_secret,
    )
    webhook_requests_handler.register(app, path=webhook_path)

    setup_application(app, dp, bot=tg_bot)
    return app
