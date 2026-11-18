
import asyncio
from database.db import init_db

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.client.default import DefaultBotProperties

from config import BOT_TOKEN
from database.db import DB_PATH
from handlers.start import router as start_router
from handlers.prices import router as prices_router
from handlers.coins import router as coins_router
from handlers.market import router as market_router
from handlers.calculator import router as calculator_router
from handlers.history import router as history_router

async def main():
    init_db()

    print("Database path:", DB_PATH)
    print("Database exists:", DB_PATH.exists())
    bot = Bot(
        token=BOT_TOKEN,
        default=DefaultBotProperties(parse_mode="HTML")
    )

    dp = Dispatcher(storage=MemoryStorage())

    # Подключение Router
    dp.include_router(start_router)
    dp.include_router(prices_router)
    dp.include_router(coins_router)
    dp.include_router(market_router)
    dp.include_router(calculator_router)
    dp.include_router(history_router)

    print("CRYPTONEX is running...")

    try:
        await dp.start_polling(bot)
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
