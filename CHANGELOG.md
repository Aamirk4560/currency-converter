# Changelog

## First GitHub version

Changes from the original [Hugging Face Space](https://huggingface.co/spaces/aamirk4560/Currency_Converter):

- Removed the API key from the code. It is now read from `EXCHANGE_RATE_API_KEY`.
- Rates are cached. Before, every click used an API request.
- Added a request timeout and error messages that never show the key.
- Added tests.
