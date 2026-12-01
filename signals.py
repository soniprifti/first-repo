from indicators import sma


def crossover_signal(prices, fast=3, slow=5):
    """Return 'buy', 'sell' or 'hold' based on a moving-average crossover."""
    fast_ma = sma(prices, fast)
    slow_ma = sma(prices, slow)
    if len(slow_ma) < 2:
        return "hold"

    fast_ma = fast_ma[-len(slow_ma):]
    prev_diff = fast_ma[-2] - slow_ma[-2]
    curr_diff = fast_ma[-1] - slow_ma[-1]

    if prev_diff <= 0 < curr_diff:
        return "buy"
    if prev_diff >= 0 > curr_diff:
        return "sell"
    return "hold"
