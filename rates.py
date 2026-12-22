"""Exchange rates from ExchangeRate-API (https://www.exchangerate-api.com)."""

import requests

API_URL = "https://v6.exchangerate-api.com/v6/{key}/latest/{base}"


class RatesError(RuntimeError):
    """Raised when exchange rates cannot be fetched."""


def fetch_rates(api_key: str, base: str = "USD") -> dict[str, float]:
    """Return the value of one unit of `base` in every supported currency."""
    # Errors are re-raised without the original message, because it contains
    # the request URL and therefore the API key.
    try:
        response = requests.get(API_URL.format(key=api_key, base=base), timeout=10)
        data = response.json()
    except requests.RequestException:
        raise RatesError("Could not reach the exchange rate service.") from None
    if data.get("result") != "success":
        raise RatesError(f"Exchange rate service error: {data.get('error-type', 'unknown')}")
    return data["conversion_rates"]


def convert(amount: float, source: str, target: str, rates: dict[str, float]) -> float:
    return amount * rates[target] / rates[source]
