
from aiogram.types import (
    Message,
    InlineKeyboardMarkup,
    BufferedInputFile,
)
from aiogram.exceptions import TelegramBadRequest

from keyboards.main import main_keyboard


async def update_dashboard(
    message: Message,
    text: str,
    reply_markup: InlineKeyboardMarkup = None
):
    keyboard = reply_markup or main_keyboard

    try:
        await message.edit_text(
            text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )

    except TelegramBadRequest as error:
        error_text = str(error).lower()

        if "message is not modified" in error_text:
            return

        if "there is no text in the message" in error_text:
            await message.delete()

        await message.answer(
            text,
            reply_markup=keyboard,
            parse_mode="HTML"
        )


async def update_photo_dashboard(
    message: Message,
    photo: BufferedInputFile,
    caption: str,
    reply_markup: InlineKeyboardMarkup = None
):
    keyboard = reply_markup or main_keyboard

    try:
        await message.edit_media(
            media={
                "type": "photo",
                "media": photo,
                "caption": caption,
                "parse_mode": "HTML"
            },
            reply_markup=keyboard
        )

    except TelegramBadRequest as error:
        if "message is not modified" in str(error).lower():
            return

        await message.answer_photo(
            photo=photo,
            caption=caption,
            reply_markup=keyboard
        )
