"""Entry point for the WoodsPT University Group AI Telegram Bot."""

from __future__ import annotations

import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage

from bot.ai_service import AIService
from bot.config import load_settings
from bot.db import Database
from bot.handlers.dm import router as dm_router
from bot.handlers.setup import router as setup_router
from bot.middlewares import AccessMiddleware, AlbumMiddleware


async def run() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    )
    settings = load_settings()
    db = Database(settings.db_path)
    await db.init()

    bot = Bot(token=settings.bot_token)
    dp = Dispatcher(storage=MemoryStorage())

    # Inject shared services into handler kwargs
    dp["settings"] = settings
    dp["db"] = db
    dp["ai_service"] = AIService(settings)

    # Access control runs before any routing/buffering
    access_mw = AccessMiddleware(db=db, settings=settings)
    dp.message.outer_middleware(access_mw)
    dp.callback_query.outer_middleware(access_mw)

    # Aggregate DM photo albums before calling DM handlers
    dm_router.message.middleware(AlbumMiddleware(latency=0.85))

    dp.include_router(setup_router)
    dp.include_router(dm_router)

    logging.info(
        "Bot started (provider=%s, model=%s, ai_configured=%s)",
        settings.ai_provider,
        settings.ai_model,
        settings.ai_configured,
    )
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(run())
