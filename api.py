"""API handling + ASYNC programming: fetch live currency rates."""
import asyncio

import httpx

from .decorators import timer

API_URL = "https://open.er-api.com/v6/latest/{base}"   # free, no API key needed


async def fetch_rates(base: str = "USD", timeout: float = 10.0) -> dict[str, float]:
    """Call the API and return {currency: rate}. Returns {} if anything fails."""
    try:
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.get(API_URL.format(base=base.upper()))
            response.raise_for_status()
            data = response.json()
            if data.get("result") != "success":
                return {}
            return data.get("rates", {})
    except (httpx.HTTPError, ValueError) as error:
        print(f"API error: {error}")
        return {}


@timer
async def convert_totals(totals: dict[str, float], target: str = "PKR") -> dict:
    """Convert totals in many currencies to one target currency.

    All API calls run AT THE SAME TIME using asyncio.gather.
    """
    target = target.upper()
    currencies = list(totals.keys())
    results = await asyncio.gather(*(fetch_rates(c) for c in currencies))

    converted = {}
    for currency, rates in zip(currencies, results):
        if currency == target:
            converted[currency] = totals[currency]
        elif target in rates:
            converted[currency] = round(totals[currency] * rates[target], 2)
        else:
            converted[currency] = None        # rate not available
    return converted
