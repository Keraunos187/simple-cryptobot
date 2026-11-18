
from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.types import BufferedInputFile
from utils.dashboard import update_photo_dashboard
from services.crypto import get_coin_history
from keyboards.main import chart_period_keyboard
from utils.charts import create_price_chart
from services.crypto import get_prices, COINS, CryptoAPIError
from keyboards.main import back_keyboard
from utils.dashboard import update_dashboard
from keyboards.main import coin_details_keyboard

router = Router()


COIN_ICONS = {
    "bitcoin": "₿",
    "ethereum": "Ξ",
    "solana": "◎",
    "the-open-network": "💎",
    "dogecoin": "🐕"
}


def format_price(price):
    if price is None:
        return "N/A"

    if price >= 1:
        return f"${price:,.2f}"

    return f"${price:.8f}".rstrip("0").rstrip(".")


def create_coin_page(coin_id, data):
    coin = data.get(coin_id)

    if not coin:
        return "⚠️ Cryptocurrency data is unavailable."

    name = COINS[coin_id]
    icon = COIN_ICONS.get(coin_id, "🪙")

    price = coin.get("usd")
    change = coin.get("usd_24h_change")
    updated = coin.get("last_updated_at")

    if change is None:
        change_text = "N/A"
    else:
        emoji = "🟢" if change >= 0 else "🔴"
        change_text = f"{emoji} {change:+.2f}%"

    if updated:
        from datetime import datetime, timezone

        updated_text = datetime.fromtimestamp(
            updated,
            timezone.utc
        ).strftime("%H:%M:%S UTC")
    else:
        updated_text = "Unavailable"

    return (
        f"<b>{icon} {name.upper()}</b>\n\n"
        f"<b>Current Price</b>\n"
        f"{format_price(price)}\n\n"
        f"<b>24 Hour Change</b>\n"
        f"{change_text}\n\n"
        f"<b>Last Updated</b>\n"
        f"{updated_text}\n\n"
        "<i>Market data provided by CoinGecko.</i>"
    )




@router.callback_query(F.data.startswith("coin_"))
async def coin_details(callback: CallbackQuery):
    await callback.answer()

    coin_id = callback.data.replace("coin_", "", 1)

    if coin_id not in COINS:
        return

    try:
        data = await get_prices([coin_id])
        text = create_coin_page(coin_id, data)

    except CryptoAPIError:
        text = "⚠️ Unable to retrieve cryptocurrency data."

    if callback.message.photo:
        await callback.message.delete()

        await callback.message.answer(
            text,
            reply_markup=coin_details_keyboard(coin_id),
            parse_mode="HTML"
        )
    else:
        await update_dashboard(
            callback.message,
            text,
            reply_markup=coin_details_keyboard(coin_id)
        )

@router.callback_query(F.data.startswith("chart_"))
async def show_coin_chart(callback: CallbackQuery):
    await callback.answer()

    try:
        _, coin_id, days = callback.data.split("_")
        days = int(days)

        if coin_id not in COINS or days not in (1, 7, 30):
            return

        prices = await get_coin_history(coin_id, days)

        chart = create_price_chart(
            prices,
            COINS[coin_id],
            days
        )

        photo = BufferedInputFile(
            chart.getvalue(),
            filename=f"{coin_id}_{days}d.png"
        )

        await update_photo_dashboard(
            message=callback.message,
            photo=photo,
            caption=(
                f"<b>{COINS[coin_id].upper()} PRICE CHART</b>\n"
                f"Period: {days} day(s)"
            ),
            reply_markup=chart_period_keyboard(coin_id)
        )

    except (CryptoAPIError, ValueError):
        await callback.message.answer(
            "⚠️ Unable to generate price chart."
        )

