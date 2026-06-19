"""Pricing discount engine — core revenue logic."""
def apply_discount(price: float, pct: float) -> float:
    """Return price after applying a pct discount (0-100).
    e.g. apply_discount(100, 20) -> 80.0"""
    # BUG: should subtract the discount, but ADDS it.
    return price - (price * pct / 100.0)

def final_total(prices, pct):
    return sum(apply_discount(p, pct) for p in prices)
