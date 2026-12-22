# 💱 Currency Converter

A Streamlit app that converts between currencies with current rates from [ExchangeRate-API](https://www.exchangerate-api.com).

## Features

- Supports every currency that the exchange rate service offers
- Shows the unit rate next to the result
- Caches rates for one hour to save API requests

## How it works

The app downloads one table of rates against the US dollar and converts through it, so a single request covers every pair.

## Getting started

You need Python 3.11 or newer.

```bash
git clone https://github.com/Aamirk4560/currency-converter.git
cd currency-converter
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env      # then add your API key to .env
streamlit run app.py
```

The app opens at http://localhost:8501.

## API key

The key is read from an environment variable and is never stored in the code.

| Variable | Required | Description |
|---|---|---|
| `EXCHANGE_RATE_API_KEY` | Yes | Create one at https://www.exchangerate-api.com |

- **On your computer:** put the key in `.env`. Git ignores this file, so it is not uploaded.
- **On Hugging Face Spaces:** open the Space's **Settings**, then **Variables and secrets**, and add a **secret** named `EXCHANGE_RATE_API_KEY`.
- **On Streamlit Community Cloud:** open the app's **Settings**, then **Secrets**, and add `EXCHANGE_RATE_API_KEY = "your-key"`.

## Project structure

| File | Purpose |
|---|---|
| `app.py` | Streamlit interface |
| `rates.py` | Rate download and conversion |
| `test_rates.py` | Tests |
| `.env.example` | Template for the API key |

## Tests

```bash
pip install pytest
python -m pytest
```

The tests need no API key and make no paid requests.

## License

MIT. See [LICENSE](LICENSE).

## Author

Aamir Ali ([@Aamirk4560](https://github.com/Aamirk4560))
