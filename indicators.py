def sma(prices, period):
    """Simple moving average."""
    if period <= 0 or len(prices) < period:
        return []
    return [
        sum(prices[i - period:i]) / period
        for i in range(period, len(prices) + 1)
    ]


def ema(prices, period):
    """Exponential moving average."""
    if period <= 0 or len(prices) < period:
        return []
    k = 2 / (period + 1)
    values = [sum(prices[:period]) / period]
    for price in prices[period:]:
        values.append(price * k + values[-1] * (1 - k))
    return values
