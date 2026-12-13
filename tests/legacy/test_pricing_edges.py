from legacy.pricing import calculate_order_total


def test_empty_items_local_total_is_zero():
    assert calculate_order_total([], "regular", None, "local") == 0.0


def test_zero_quantity_item_is_ignored():
    items = [{"price": 100, "quantity": 0}]
    assert calculate_order_total(items, "regular", None, "local") == 0.0


def test_negative_quantity_item_is_ignored():
    items = [{"price": 100, "quantity": -2}, {"price": 100, "quantity": 3}]
    assert calculate_order_total(items, "regular", None, "local") == 300.0


def test_negative_price_item_is_ignored():
    items = [{"price": -50, "quantity": 2}, {"price": 100, "quantity": 2}]
    assert calculate_order_total(items, "regular", None, "local") == 200.0


def test_single_item_quantity_one_no_discount():
    items = [{"price": 100, "quantity": 1}]
    assert calculate_order_total(items, "regular", None, "local") == 100.0


def test_nine_items_get_no_bulk_discount():
    items = [{"price": 10, "quantity": 9}]
    assert calculate_order_total(items, "regular", None, "local") == 90.0


def test_ten_items_get_bulk_discount():
    items = [{"price": 10, "quantity": 10}]
    assert calculate_order_total(items, "regular", None, "local") == 95.0


def test_bulk_discount_applies_per_line():
    items = [{"price": 10, "quantity": 10}, {"price": 10, "quantity": 5}]
    assert calculate_order_total(items, "regular", None, "local") == 145.0


def test_regular_at_500_gets_no_discount():
    items = [{"price": 100, "quantity": 5}]
    assert calculate_order_total(items, "regular", None, "local") == 500.0


def test_regular_above_500_gets_five_percent():
    items = [{"price": 200, "quantity": 3}]
    assert calculate_order_total(items, "regular", None, "local") == 570.0


def test_regular_at_1000_gets_five_percent():
    items = [{"price": 200, "quantity": 5}]
    assert calculate_order_total(items, "regular", None, "local") == 950.0


def test_regular_above_1000_gets_ten_percent():
    items = [{"price": 300, "quantity": 4}]
    assert calculate_order_total(items, "regular", None, "local") == 1080.0


def test_vip_at_500_gets_no_discount():
    items = [{"price": 100, "quantity": 5}]
    assert calculate_order_total(items, "vip", None, "local") == 500.0


def test_vip_above_500_gets_ten_percent():
    items = [{"price": 200, "quantity": 3}]
    assert calculate_order_total(items, "vip", None, "local") == 540.0


def test_staff_above_500_gets_fifteen_percent():
    items = [{"price": 200, "quantity": 3}]
    assert calculate_order_total(items, "staff", None, "local") == 510.0


def test_staff_above_1000_gets_twenty_percent():
    items = [{"price": 300, "quantity": 4}]
    assert calculate_order_total(items, "staff", None, "local") == 960.0


def test_unknown_customer_gets_no_discount():
    items = [{"price": 300, "quantity": 4}]
    assert calculate_order_total(items, "guest", None, "local") == 1200.0


def test_welcome_promo_gives_five_percent():
    items = [{"price": 100, "quantity": 2}]
    assert calculate_order_total(items, "regular", "WELCOME", "local") == 190.0


def test_welcome_promo_applies_after_customer_discount():
    items = [{"price": 200, "quantity": 3}]
    assert calculate_order_total(items, "regular", "WELCOME", "local") == 541.5


def test_spring_promo_applies_above_300():
    items = [{"price": 100, "quantity": 4}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 350.0


def test_spring_promo_skips_at_300():
    items = [{"price": 100, "quantity": 3}]
    assert calculate_order_total(items, "regular", "SPRING", "local") == 300.0


def test_national_delivery_paid_at_800():
    items = [{"price": 200, "quantity": 4}]
    assert calculate_order_total(items, "guest", None, "national") == 860.0


def test_national_delivery_uses_discounted_total():
    items = [{"price": 100, "quantity": 9}]
    assert calculate_order_total(items, "staff", None, "national") == 825.0


def test_international_delivery_discounted_above_800():
    items = [{"price": 100, "quantity": 9}]
    assert calculate_order_total(items, "vip", None, "international") == 910.0


def test_international_delivery_standard_at_800():
    items = [{"price": 200, "quantity": 4}]
    assert calculate_order_total(items, "guest", None, "international") == 950.0


def test_total_rounds_to_two_decimals():
    items = [{"price": 33.33, "quantity": 1}]
    assert calculate_order_total(items, "regular", "WELCOME", "local") == 31.66
