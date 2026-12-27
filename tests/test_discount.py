import pytest

from app.discount import final_price


def test_price_without_discount():
    assert final_price(1000) == 1000


def test_price_below_discount_threshold():
    assert final_price(4999) == 4999


def test_price_at_discount_threshold():
    assert final_price(5000) == 4750


def test_zero_amount():
    with pytest.raises(ValueError):
        final_price(0)


def test_negative_amount():
    with pytest.raises(ValueError):
        final_price(-1)
