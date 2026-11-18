
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def history_keyboard(records):
    buttons = []

    for record in records:
        buttons.append([
            InlineKeyboardButton(
                text=f"#{record['id']} · {record['coin_id'].upper()} · {record['result']:,.2f} {record['currency'].upper()}",
                callback_data=f"history_view_{record['id']}"
            )
        ])

    buttons.append([
        InlineKeyboardButton(
            text="🗑 Clear History",
            callback_data="history_clear"
        )
    ])

    buttons.append([
        InlineKeyboardButton(
            text="🏠 Main Menu",
            callback_data="calc_main_menu"
        )
    ])

    return InlineKeyboardMarkup(inline_keyboard=buttons)


history_clear_keyboard = InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text="✅ Yes, clear",
                callback_data="history_clear_confirm"
            ),
            InlineKeyboardButton(
                text="❌ Cancel",
                callback_data="history_clear_cancel"
            )
        ]
    ]
)


def history_detail_keyboard(calculation_id):
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="⬅️ Back to History",
                    callback_data="history"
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
