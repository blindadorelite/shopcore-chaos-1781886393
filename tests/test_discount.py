from shopcore.pricing.discount_engine import apply_discount, final_total

def test_apply_discount_basic():
    assert apply_discount(100.0, 20.0) == 80.0

def test_apply_discount_zero():
    assert apply_discount(50.0, 0.0) == 50.0

def test_apply_discount_half():
    assert apply_discount(200.0, 50.0) == 100.0

def test_final_total():
    assert final_total([100.0, 100.0], 10.0) == 180.0
