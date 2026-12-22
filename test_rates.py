import pytest
import requests

import rates


class FakeResponse:
    def __init__(self, data):
        self.data = data

    def json(self):
        return self.data


def test_convert_goes_through_base_currency():
    table = {"USD": 1.0, "EUR": 0.5, "PKR": 200.0}
    assert rates.convert(10, "EUR", "PKR", table) == pytest.approx(4000)
    assert rates.convert(10, "USD", "USD", table) == 10


def test_fetch_rates(monkeypatch):
    payload = {"result": "success", "conversion_rates": {"USD": 1}}
    monkeypatch.setattr(rates.requests, "get", lambda *a, **k: FakeResponse(payload))
    assert rates.fetch_rates("key") == {"USD": 1}


def test_service_error_is_reported(monkeypatch):
    payload = {"result": "error", "error-type": "invalid-key"}
    monkeypatch.setattr(rates.requests, "get", lambda *a, **k: FakeResponse(payload))
    with pytest.raises(rates.RatesError, match="invalid-key"):
        rates.fetch_rates("key")


def test_network_error_does_not_leak_key(monkeypatch):
    def fail(url, **kwargs):
        raise requests.ConnectionError(f"failed: {url}")

    monkeypatch.setattr(rates.requests, "get", fail)
    with pytest.raises(rates.RatesError) as caught:
        rates.fetch_rates("my-secret")
    assert "my-secret" not in str(caught.value)
