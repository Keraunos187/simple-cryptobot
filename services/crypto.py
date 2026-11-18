
import aiohttp

from config import COINGECKO_API_KEY


BASE_URL = "https://api.coingecko.com/api/v3"

COINS = {
    "bitcoin": "Bitcoin",
    "ethereum": "Ethereum",
    "solana": "Solana",
    "the-open-network": "Toncoin",
    "dogecoin": "Dogecoin",
    "ripple": "XRP",
    "cardano": "Cardano",
    "avalanche-2": "Avalanche",
    "chainlink": "Chainlink",
    "polkadot": "Polkadot",
    "litecoin": "Litecoin",
    "stellar": "Stellar",
    "shiba-inu": "Shiba Inu",
    "tron": "TRON",
    "bitcoin-cash": "Bitcoin Cash",
}


class CryptoAPIError(Exception):
    pass


async def get_prices(coin_ids=None):

    if coin_ids is None:
        coin_ids = list(COINS.keys())

    params = {
        "ids": ",".join(coin_ids),
        "vs_currencies": "usd,eur",
        "include_24hr_change": "true",
        "include_last_updated_at": "true",
    }

    headers = {}

    if COINGECKO_API_KEY:
        headers["x-cg-demo-api-key"] = COINGECKO_API_KEY

    timeout = aiohttp.ClientTimeout(total=20)

    try:
        async with aiohttp.ClientSession(
            timeout=timeout
        ) as session:

            async with session.get(
                f"{BASE_URL}/simple/price",
                params=params,
                headers=headers
            ) as response:

                if response.status != 200:
                    error_text = await response.text()

                    raise CryptoAPIError(
                        f"CoinGecko HTTP {response.status}: "
                        f"{error_text[:300]}"
                    )

                data = await response.json()

                if not isinstance(data, dict):
                    raise CryptoAPIError(
                        "Invalid API response format."
                    )

                return data

    except CryptoAPIError:
        raise

    except (aiohttp.ClientError, TimeoutError, ValueError) as error:
        raise CryptoAPIError(
            f"Request failed: {error}"
        ) from error

async def get_coin_history(coin_id: str, days: int = 7):
    if coin_id not in COINS:
        raise CryptoAPIError("Unsupported cryptocurrency.")

    if days not in (1, 7, 30):
        raise CryptoAPIError("Unsupported history period.")

    params = {
        "vs_currency": "usd",
        "days": days,
    }

    headers = {}

    if COINGECKO_API_KEY:
        headers["x-cg-demo-api-key"] = COINGECKO_API_KEY

    timeout = aiohttp.ClientTimeout(total=30)

    try:
        async with aiohttp.ClientSession(
            timeout=timeout
        ) as session:

            async with session.get(
                f"{BASE_URL}/coins/{coin_id}/market_chart",
                params=params,
                headers=headers
            ) as response:

                if response.status != 200:
                    error_text = await response.text()

                    raise CryptoAPIError(
                        f"CoinGecko HTTP {response.status}: "
                        f"{error_text[:300]}"
                    )

                data = await response.json()

                if not isinstance(data, dict):
                    raise CryptoAPIError(
                        "Invalid history response."
                    )

                prices = data.get("prices")

                if not isinstance(prices, list) or not prices:
                    raise CryptoAPIError(
                        "Historical prices unavailable."
                    )

                return prices

    except CryptoAPIError:
        raise

    except (aiohttp.ClientError, TimeoutError, ValueError) as error:
        raise CryptoAPIError(
            f"History request failed: {error}"
        ) from error
