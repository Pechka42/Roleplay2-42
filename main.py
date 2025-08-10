import logging
import asyncio
from bot import TelegramBot
from config import Config
from aiohttp import web
import nest_asyncio

# Настраиваем логирование
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

async def handle(request):
    return web.Response(text="Bot is running")

async def start_web_server():
    app = web.Application()
    app.add_routes([web.get('/', handle)])
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, '0.0.0.0', 8080)  # Порт 8080, можно менять
    await site.start()
    logger.info("Web server started on port 8080")

async def main():
    try:
        config = Config()

        if not config.TELEGRAM_BOT_TOKEN:
            logger.error("TELEGRAM_BOT_TOKEN environment variable is required")
            return

        if not config.DEEPSEEK_API_KEY:
            logger.error("DEEPSEEK_API_KEY environment variable is required")
            return

        bot = TelegramBot(config)
        logger.info("Starting Telegram bot...")

        # Запускаем бот и веб-сервер одновременно
        await asyncio.gather(
            bot.start(),
            start_web_server()
        )

    except KeyboardInterrupt:
        logger.info("Bot stopped by user")
    except Exception as e:
        logger.error(f"Fatal error: {e}")
        raise

if __name__ == "__main__":
    nest_asyncio.apply()
    asyncio.run(main())
