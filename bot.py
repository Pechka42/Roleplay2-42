import logging
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes, MessageHandler, filters
import aiohttp
from config import Config

logger = logging.getLogger(__name__)

class TelegramBot:
    def __init__(self, config: Config):
        self.config = config
        self.application = ApplicationBuilder().token(config.TELEGRAM_BOT_TOKEN).build()
        self.application.add_handler(CommandHandler("start", self.start_command))
        self.application.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), self.handle_message))

    async def start_command(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        await update.message.reply_text("Привет! Я бот с DeepSeek. Пиши свои сообщения.")

    async def handle_message(self, update: Update, context: ContextTypes.DEFAULT_TYPE):
        user_text = update.message.text
        response_text = await self.call_deepseek_api(user_text)
        await update.message.reply_text(response_text)

    async def call_deepseek_api(self, text: str) -> str:
        url = "https://api.deepseek.ai/endpoint"  # поменяй на настоящий URL
        headers = {
            "Authorization": f"Bearer {self.config.DEEPSEEK_API_KEY}",
            "Content-Type": "application/json"
        }
        data = {"prompt": text}
        async with aiohttp.ClientSession() as session:
            async with session.post(url, json=data, headers=headers) as resp:
                if resp.status == 200:
                    json_response = await resp.json()
                    return json_response.get("response", "Нет ответа от DeepSeek")
                else:
                    logger.error(f"DeepSeek API error: {resp.status}")
                    return "Ошибка сервера DeepSeek"

    async def start(self):
        logger.info("Бот запускается...")
        await self.application.initialize()
        await self.application.start()
        await self.application.updater.start_polling()
        await self.application.updater.idle()