import asyncio
import logging
import time
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config import config
from handlers.start import router as start_router

# Настройка логирования
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
)


async def main():
    # Проверка токена
    if not config.BOT_TOKEN:
        logging.error("❌ Токен не загружен! Проверьте файл .env")
        return

    logging.info(f"✅ Токен загружен: {config.BOT_TOKEN[:10]}...")

    # Инициализация бота с настройками
    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML)
    )

    # Используем MemoryStorage для FSM
    storage = MemoryStorage()
    dp = Dispatcher(storage=storage)

    # Регистрация роутеров
    dp.include_router(start_router)

    # Запуск бота с повторными попытками
    logging.info("🤖 Бот запускается...")

    max_retries = 5
    retry_delay = 10  # секунд

    for attempt in range(max_retries):
        try:
            logging.info(f"🔄 Попытка подключения {attempt + 1}/{max_retries}")
            await dp.start_polling(
                bot,
                timeout=60,
                allowed_updates=["message", "callback_query"],
                close_bot_session=False
            )
            break

        except Exception as e:
            logging.error(f"❌ Ошибка подключения (попытка {attempt + 1}): {e}")

            if attempt < max_retries - 1:
                logging.info(f"⏳ Повторная попытка через {retry_delay} секунд...")
                await asyncio.sleep(retry_delay)
                retry_delay *= 2  # Увеличиваем задержку для следующей попытки
            else:
                logging.error("🚫 Превышено максимальное количество попыток подключения")

    await bot.session.close()
    logging.info("👋 Бот завершил работу")


if __name__ == "__main__":
    asyncio.run(main())