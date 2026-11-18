
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


main_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="📊 Market Overview",
                callback_data="market"
            )
        ],
        [
            InlineKeyboardButton(
                text="₿ Bitcoin",
                callback_data="coin_bitcoin"
            ),
            InlineKeyboardButton(
                text="Ξ Ethereum",
                callback_data="coin_ethereum"
            )
        ],
        [
            InlineKeyboardButton(
                text="◎ Solana",
                callback_data="coin_solana"
            ),
            InlineKeyboardButton(
                text="💎 Toncoin",
                callback_data="coin_the-open-network"
            )
        ],
        [
            InlineKeyboardButton(
                text="🐕 Dogecoin",
                callback_data="coin_dogecoin"
            )
        ],
        [
            InlineKeyboardButton(
                text="🚀 Top Gainers / Losers",
                callback_data="top_movers"
            )
        ],
        [
            InlineKeyboardButton(
                text="🧮 Crypto Calculator",
                callback_data="calculator"
            )
        ],
[
    InlineKeyboardButton(
        text="📊 Calculation History",
        callback_data="history"
    )
],
        [
            InlineKeyboardButton(
                text="🔄 Refresh Market",
                callback_data="refresh"
            )
        ]
    ]
)


back_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="⬅️ Back to Market",
                callback_data="market"
            )
        ]
    ]
)
def chart_period_keyboard(coin_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="24H",
                    callback_data=f"chart_{coin_id}_1"
                ),
                InlineKeyboardButton(
                    text="7D",
                    callback_data=f"chart_{coin_id}_7"
                ),
                InlineKeyboardButton(
                    text="30D",
                    callback_data=f"chart_{coin_id}_30"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅ Back",
                    callback_data=f"coin_{coin_id}"
                )
            ]
        ]
    )

def coin_details_keyboard(coin_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="📈 Price Chart",
                    callback_data=f"chart_{coin_id}_7"
                )
            ],
            [
                InlineKeyboardButton(
                    text="⬅️ Back to Market",
                    callback_data="market"
                )
            ]
        ]
    )
