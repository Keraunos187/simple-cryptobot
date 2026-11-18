
from aiogram import Router, F
from aiogram.types import CallbackQuery

from database.db import (
    get_history,
    get_calculation,
    clear_history
)

from keyboards.history import (
    history_keyboard,
    history_clear_keyboard,
    history_detail_keyboard
)

from services.crypto import COINS


router = Router()


# Show calculation history
@router.callback_query(F.data == "history")
async def show_history(callback: CallbackQuery):
    await callback.answer()

    records = get_history(callback.from_user.id)

    if not records:
        await callback.message.edit_text(
            "<b>📊 CALCULATION HISTORY</b>\n\n"
            "Your calculation history is empty.",
            reply_markup=history_keyboard([])
        )
        return

    text = (
        "<b>📊 CALCULATION HISTORY</b>\n\n"
        "Your last 10 calculations:\n\n"
    )

    for index, record in enumerate(records, start=1):
        coin_name = COINS.get(
            record["coin_id"],
            record["coin_id"]
        )

        text += (
            f"<b>{index}. {coin_name}</b>\n"
            f"Amount: {record['amount']:g}\n"
            f"Result: {record['result']:,.2f} "
            f"{record['currency'].upper()}\n\n"
        )

    await callback.message.edit_text(
        text,
        reply_markup=history_keyboard(records)
    )


# View calculation details
@router.callback_query(F.data.startswith("history_view_"))
async def view_calculation(callback: CallbackQuery):
    await callback.answer()

    try:
        calculation_id = int(
            callback.data.replace("history_view_", "", 1)
        )
    except ValueError:
        return

    record = get_calculation(
        callback.from_user.id,
        calculation_id
    )

    if not record:
        await callback.message.answer(
            "⚠️ Calculation not found."
        )
        return

    coin_name = COINS.get(
        record["coin_id"],
        record["coin_id"]
    )

    text = f"""
<b>📊 CALCULATION DETAILS</b>

Cryptocurrency: <b>{coin_name}</b>
Amount: <b>{record['amount']:g}</b>
Exchange rate: <b>{record['price']:,.8f} {record['currency'].upper()}</b>

💰 Result: <b>{record['result']:,.2f} {record['currency'].upper()}</b>

Date (UTC): <b>{record['created_at']}</b>
"""

    await callback.message.edit_text(
        text,
        reply_markup=history_detail_keyboard(calculation_id)
    )


# Ask before clearing history
@router.callback_query(F.data == "history_clear")
async def confirm_clear_history(callback: CallbackQuery):
    await callback.answer()

    await callback.message.edit_text(
        "<b>🗑 CLEAR HISTORY</b>\n\n"
        "Are you sure you want to delete all your calculations?",
        reply_markup=history_clear_keyboard
    )


# Clear history
@router.callback_query(F.data == "history_clear_confirm")
async def delete_history(callback: CallbackQuery):
    await callback.answer("History cleared.")

    clear_history(callback.from_user.id)

    await callback.message.edit_text(
        "<b>📊 CALCULATION HISTORY</b>\n\n"
        "Your calculation history is empty.",
        reply_markup=history_keyboard([])
    )


# Cancel clearing
@router.callback_query(F.data == "history_clear_cancel")
async def cancel_clear_history(callback: CallbackQuery):
    await callback.answer()

    records = get_history(callback.from_user.id)

    if not records:
        text = (
            "<b>📊 CALCULATION HISTORY</b>\n\n"
            "Your calculation history is empty."
        )
    else:
        text = (
            "<b>📊 CALCULATION HISTORY</b>\n\n"
            "Your last 10 calculations:\n\n"
        )

        for index, record in enumerate(records, start=1):
            coin_name = COINS.get(
                record["coin_id"],
                record["coin_id"]
            )

            text += (
                f"<b>{index}. {coin_name}</b>\n"
                f"Amount: {record['amount']:g}\n"
                f"Result: {record['result']:,.2f} "
                f"{record['currency'].upper()}\n\n"
            )

    await callback.message.edit_text(
        text,
        reply_markup=history_keyboard(records)
    )
