
from aiogram import Router, F
from aiogram.types import (
    CallbackQuery,
    Message,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.context import FSMContext
from database.db import save_calculation
from services.crypto import get_prices, COINS, CryptoAPIError
from keyboards.calculator import (
    calculator_keyboard,
    calculator_result_keyboard
)
from utils.dashboard import update_dashboard


router = Router()


class CalculatorState(StatesGroup):
    waiting_coin = State()
    waiting_amount = State()
    waiting_currency = State()


# Main menu text
MAIN_MENU_TEXT = (
    "<b>⚡ ELCRYPTOTRACK</b>\n\n"
    "Your personal gateway to the crypto market.\n\n"
    "Track live cryptocurrency prices, explore market trends "
    "and stay informed about the latest price movements.\n\n"
    "<i>Select an option to get started.</i>"
)


# Open calculator
@router.callback_query(F.data == "calculator")
async def open_calculator(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer()

    await state.clear()
    await state.set_state(CalculatorState.waiting_coin)

    await callback.message.answer(
        "<b>🧮 CRYPTO CALCULATOR</b>\n\n"
        "Select a cryptocurrency:",
        reply_markup=calculator_keyboard
    )


# Select cryptocurrency
@router.callback_query(
    CalculatorState.waiting_coin,
    F.data.startswith("calc_"),
    ~F.data.in_({
        "calc_main_menu",
        "calc_again"
    })
)
async def select_coin(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer()

    coin_id = callback.data.replace("calc_", "", 1)

    if coin_id not in COINS:
        await callback.message.answer(
            "⚠️ Cryptocurrency not found."
        )
        return

    await state.update_data(coin_id=coin_id)
    await state.set_state(CalculatorState.waiting_amount)

    await callback.message.answer(
        f"<b>{COINS[coin_id]}</b>\n\n"
        "Enter the amount of cryptocurrency:"
    )


# Enter amount
@router.message(CalculatorState.waiting_amount)
async def enter_amount(
    message: Message,
    state: FSMContext
):
    try:
        amount = float(message.text.replace(",", "."))

        if not 0 < amount < 1_000_000_000:
            raise ValueError

    except (ValueError, AttributeError):
        await message.answer(
            "⚠️ Enter a valid positive number."
        )
        return

    await state.update_data(amount=amount)
    await state.set_state(CalculatorState.waiting_currency)

    currency_keyboard = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🇺🇸 USD",
                    callback_data="calc_currency_usd"
                ),
                InlineKeyboardButton(
                    text="🇪🇺 EUR",
                    callback_data="calc_currency_eur"
                )
            ]
        ]
    )

    await message.answer(
        "<b>Select currency:</b>",
        reply_markup=currency_keyboard
    )


# Calculate result
@router.callback_query(
    CalculatorState.waiting_currency,
    F.data.in_({
        "calc_currency_usd",
        "calc_currency_eur"
    })
)
async def calculate(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer("Calculating...")

    currency = callback.data.split("_")[-1]
    data = await state.get_data()

    coin_id = data.get("coin_id")
    amount = data.get("amount")

    if not coin_id or amount is None:
        await state.clear()
        await callback.message.answer(
            "⚠️ Session expired. Start again."
        )
        return

    try:
        prices = await get_prices([coin_id])
        coin_data = prices.get(coin_id)

        if not coin_data or coin_data.get(currency) is None:
            raise CryptoAPIError("Price unavailable.")

        price = coin_data[currency]
        result = amount * price
        save_calculation(
            user_id=callback.from_user.id,
            coin_id=coin_id,
            amount=amount,
            currency=currency,
            price=price,
            result=result
        )

        text = f"""
<b>🧮 CALCULATION RESULT</b>

Cryptocurrency: <b>{COINS[coin_id]}</b>
Amount: <b>{amount:g}</b>
Exchange rate: <b>{price:,.8f} {currency.upper()}</b>

💰 Result: <b>{result:,.2f} {currency.upper()}</b>

<i>Data provided by CoinGecko</i>
"""

        await callback.message.answer(
            text,
            reply_markup=calculator_result_keyboard
        )

    except CryptoAPIError as error:
        print(f"[CALCULATOR ERROR] {error}")

        await callback.message.answer(
            "⚠️ Unable to retrieve exchange rate."
        )

    except Exception as error:
        print(f"[CALCULATOR ERROR] {error}")

        await callback.message.answer(
            "⚠️ An unexpected error occurred."
        )

    finally:
        await state.clear()


# Calculate again
@router.callback_query(F.data == "calc_again")
async def calculate_again(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer()

    await state.clear()
    await state.set_state(CalculatorState.waiting_coin)

    await callback.message.edit_text(
        "<b>🧮 CRYPTO CALCULATOR</b>\n\n"
        "Select a cryptocurrency:",
        reply_markup=calculator_keyboard
    )


# Return to main menu
@router.callback_query(F.data == "calc_main_menu")
async def calculator_main_menu(
    callback: CallbackQuery,
    state: FSMContext
):
    await callback.answer()

    await state.clear()

    await update_dashboard(
        callback.message,
        MAIN_MENU_TEXT
    )
