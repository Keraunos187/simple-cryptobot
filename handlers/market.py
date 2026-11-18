
from aiogram import Router, F
from aiogram.types import CallbackQuery

from services.crypto import get_prices, COINS, CryptoAPIError
from utils.dashboard import update_dashboard

router = Router()


@router.callback_query(F.data == "top_movers")
async def top_movers(callback: CallbackQuery):
    await callback.answer("Analyzing market...")

    try:
        data = await get_prices()

        coins = []

        for coin_id, coin_data in data.items():
            change = coin_data.get("usd_24h_change")
            price = coin_data.get("usd")

            if change is None or price is None:
                continue

            coins.append({
                "name": COINS.get(coin_id, coin_id),
                "price": price,
                "change": change
            })

        gainers = sorted(
            coins,
            key=lambda coin: coin["change"],
            reverse=True
        )[:5]

        losers = sorted(
            coins,
            key=lambda coin: coin["change"]
        )[:5]

        text = "<b>🚀 TOP MARKET MOVERS</b>\n\n"

        text += "<b>🟢 TOP GAINERS</b>\n"

        for coin in gainers:
            text += (
                f"🟢 <b>{coin['name']}</b>\n"
                f"Price: ${coin['price']:,.4f}\n"
                f"Change: +{coin['change']:.2f}%\n\n"
            )

        text += "<b>🔴 TOP LOSERS</b>\n"

        for coin in losers:
            text += (
                f"🔴 <b>{coin['name']}</b>\n"
                f"Price: ${coin['price']:,.4f}\n"
                f"Change: {coin['change']:.2f}%\n\n"
            )

        await update_dashboard(callback.message, text)

    except CryptoAPIError as error:
        print(f"[MARKET ERROR] {error}")

        await update_dashboard(
            callback.message,
            "⚠️ Unable to retrieve market data."
        )
