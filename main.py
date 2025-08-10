import asyncio
import nest_asyncio
import logging
from bot import TelegramBot
from config import Config

logging.basicConfig(level=logging.INFO)

async def main():
    config = Config()
    if not config.TELEGRAM_BOT_TOKEN or not config.DEEPSEEK_API_KEY:
        print("Ошибка: TELEGRAM_BOT_TOKEN и DEEPSEEK_API_KEY должны быть в переменных окружения.")
        return
    bot = TelegramBot(config)
    await bot.start()

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except RuntimeError as e:
        if "asyncio.run() cannot be called from a running event loop" in str(e):
            nest_asyncio.apply()
            loop = asyncio.get_event_loop()
            loop.create_task(main())
            loop.run_forever()
        else:
            raise