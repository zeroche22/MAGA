import pytest
from maga_data_collector import get_crypto_price

def test_get_crypto_price():
    price = get_crypto_price()
    assert price is None or isinstance(price, float)