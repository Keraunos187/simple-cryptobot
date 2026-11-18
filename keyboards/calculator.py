
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


# Cryptocurrency selection keyboard
calculator_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="₿ Bitcoin",
                callback_data="calc_bitcoin"
            ),
            InlineKeyboardButton(
                text="Ξ Ethereum",
                callback_data="calc_ethereum"
            )
        ],
        [
            InlineKeyboardButton(
                text="◎ Solana",
                callback_data="calc_solana"
            ),
            InlineKeyboardButton(
                text="💎 Toncoin",
                callback_data="calc_the-open-network"
            )
        ],
        [
            InlineKeyboardButton(
                text="🐕 Dogecoin",
                callback_data="calc_dogecoin"
            )
        ],
        [
            InlineKeyboardButton(
                text="⬅️ Back",
                callback_data="market"
            )
        ]
    ]
)


# Calculation result keyboard
calculator_result_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="🔄 Calculate Again",
                callback_data="calc_again"
            )
        ],
        [
            InlineKeyboardButton(
                text="🏠 Main Menu",
                callback_data="calc_main_menu"
            )
        ]
    ]
)
