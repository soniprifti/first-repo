from indicators import sma
from signals import crossover_signal


def test_sma():
    assert sma([1, 2, 3, 4], 2) == [1.5, 2.5, 3.5]


def test_buy_signal():
    prices = [10, 9, 8, 7, 6, 7, 9, 12]
    assert crossover_signal(prices) == "buy"


def test_hold_on_flat_prices():
    assert crossover_signal([5] * 6) == "hold"
