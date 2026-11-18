
from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message

from utils.dashboard import update_dashboard

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    text = (
        "<b>⚡ ELCRYPTOTRACK</b>\n\n"
        "Your personal gateway to the crypto market.\n\n"
        "Track live cryptocurrency prices, explore market trends "
        "and stay informed about the latest price movements.\n\n"
        "<i>Select an option to get started.</i>"
    )

    await update_dashboard(message, text)
