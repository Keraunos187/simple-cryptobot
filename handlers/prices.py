
from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.crypto import (
    get_prices,
    COINS,
    CryptoAPIError
)

from utils.dashboard import update_dashboard


router = Router()


def format_price(price):
    if price is None:
        return "N/A"

    if price >= 1:
        return f"${price:,.2f}"

    return f"${price:.8f}".rstrip("0").rstrip(".")


def build_price_message(data, coin_ids):
    text = "<b>📊 CRYPTO MARKET</b>\n\n"

    for coin_id in coin_ids:
        coin = data.get(coin_id)

        if not coin:
            continue

        name = COINS[coin_id]
        price = coin.get("usd")
        change = coin.get("usd_24h_change")

        if change is None:
            change_text = "N/A"
        else:
            emoji = "🟢" if change >= 0 else "🔴"
            change_text = f"{emoji} {change:+.2f}%"

        text += (
            f"<b>{name}</b>\n"
            f"Price: {format_price(price)}\n"
            f"24h Change: {change_text}\n\n"
        )

    return text + "<i>Data provided by CoinGecko</i>"


@router.callback_query(F.data == "market")
async def market_overview(callback: CallbackQuery):
    await callback.answer()

    try:
        data = await get_prices()
        text = build_price_message(data, list(COINS.keys()))

    except CryptoAPIError:
        text = "⚠️ Unable to retrieve market data."

    await update_dashboard(callback.message, text)


@router.callback_query(F.data == "refresh")
async def refresh_prices(callback: CallbackQuery):
    await callback.answer("Updating prices...")

    try:
        data = await get_prices()
        text = build_price_message(data, list(COINS.keys()))

    except CryptoAPIError:
        text = "⚠️ Unable to refresh prices."

    await update_dashboard(callback.message, text)
